"""PRN parser and per-day cache (spec section 3.1).

Layout of a PRN (tab-separated, one row = one processed FTIR spectrum): first field
``<prefix>_<NNNN>.LAB``, then Date ``MM/DD/YYYY``, Time ``HH:MM:SS.000``, then for every channel three
columns ``<name>``, ``<name> average``, ``<name> stdev``. Only the "value" column is kept.
The full day is parsed and cached, never just the windows (spec section 8, hook for D17).
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pandas as pd

# (regex on the lower-cased header, canonical name); first match wins, first occurrence of a canonical
# name wins (the "(2of2)" range of a doubled channel gets a "_2of2" suffix and is not used downstream).
_RULES: list[tuple[str, str]] = [
    (r"^co2", "co2_pct"),
    (r"^co ppm", "co_ppm"),
    (r"^co %", "co_pct"),
    (r"^h2o", "h2o_pct"),
    (r"^o2\b", "o2_pct"),
    (r"^no2 low", "no2_ppm"),
    (r"^no2 high", "no2_high_ppm"),
    (r"^no2", "no2_ppm"),
    (r"^no\b", "no_ppm"),
    (r"^ch4", "ch4_ppm"),
    (r"^ethane", "c2h6_ppm"),
    (r"^ethylene", "c2h4_ppm"),
    (r"^acetylene", "c2h2_ppm"),
    (r"^propylene", "c3h6_ppm"),
    (r"^propane", "c3h8_ppm"),
    (r"^diesel", "diesel_ppm"),
    (r"^formaldehyde", "ch2o_ppm"),
    (r"^n2o", "n2o_ppm"),
    (r"^nh3", "nh3_ppm"),
    (r"^hnco", "hnco_ppm"),
    (r"^fid", "fid_thc_ppm"),
    (r"^nmhc", "nmhc_ppm"),
    (r"^temp \(c\)", "cell_t_c"),
    (r"^pressure \(atm\)", "cell_p_atm"),
    (r"^snr", "snr_2500"),
    (r"^bad scan", "bad_scans"),
]
_NNNN = re.compile(r"_(\d+)\.LAB\s*$", re.IGNORECASE)


def canonical_channel(header: str) -> str | None:
    """Map a PRN column header to its canonical channel name; None for average/stdev/unknown columns."""
    h = header.strip().lower()
    if h.endswith(" average") or h.endswith(" stdev"):
        return None
    for pat, name in _RULES:
        if re.search(pat, h):
            return name + "_2of2" if "2of2" in h else name
    return None


def parse_prn(path: Path) -> pd.DataFrame:
    """Parse one PRN into a table with columns label, nnnn (int), timestamp, and the canonical channels.

    Rows with NNNN = 0 are discarded and, for a repeated NNNN, only the first occurrence is kept (legacy
    convention). Row order is preserved. File names can carry the wrong year; the Date column is authoritative.
    """
    raw = pd.read_csv(path, sep="\t", header=0, dtype=str, index_col=False)
    cols = list(raw.columns)
    out = pd.DataFrame({"label": raw.iloc[:, 0].astype(str)})
    out["nnnn"] = out["label"].map(lambda s: int(m.group(1)) if (m := _NNNN.search(s)) else -1)
    out["timestamp"] = pd.to_datetime(
        raw.iloc[:, 1].str.strip() + " " + raw.iloc[:, 2].str.strip(),
        format="%m/%d/%Y %H:%M:%S.%f",
        errors="coerce",
    )
    seen: set[str] = set()
    for c in cols[3:]:
        name = canonical_channel(c)
        if name is None or name in seen:
            continue
        seen.add(name)
        out[name] = pd.to_numeric(raw[c], errors="coerce")
    out = out[out["nnnn"] > 0].drop_duplicates(subset="nnnn", keep="first")
    return out.reset_index(drop=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_prn(path: Path, cache_dir: Path | None = None) -> pd.DataFrame:
    """Parse with a cache keyed by file size and mtime (pickle; no pyarrow in the system python)."""
    if cache_dir is None:
        return parse_prn(path)
    cache_dir.mkdir(parents=True, exist_ok=True)
    st = path.stat()
    key = {"size": st.st_size, "mtime_ns": st.st_mtime_ns}
    meta = cache_dir / f"{path.stem}.json"
    data = cache_dir / f"{path.stem}.pkl"
    if meta.exists() and data.exists() and json.loads(meta.read_text()) == key:
        return pd.read_pickle(data)
    df = parse_prn(path)
    df.to_pickle(data)
    meta.write_text(json.dumps(key))
    return df


def find_prn(prn_dir: Path, stem: str) -> Path | None:
    """Locate the PRN of a case: the file whose stem starts with the case's ftir_prn_file (e.g. 20201113)."""
    if not prn_dir.exists():
        return None
    for p in sorted(prn_dir.iterdir()):
        if p.suffix.lower() == ".prn" and p.stem.startswith(str(stem)):
            return p
    return None
