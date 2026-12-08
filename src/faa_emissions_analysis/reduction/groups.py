"""Line-test groups (spec section 3.10, decision D11): same-condition cases with different sample-venturi pressure."""
from __future__ import annotations

import numpy as np
import pandas as pd


def assign_line_test_groups(
    df: pd.DataFrame,
    keys: tuple[str, ...] = ("fuel", "config"),
    phi_tol: float = 0.01,
    t_fuel_tol_k: float = 10.0,
    p4_tol_pa: float = 30000.0,
    p_venturi_rel: float = 0.05,
) -> pd.DataFrame:
    """Add ``line_test_group`` (int id, -1 = none) and ``line_test_candidate`` (bool).

    Two cases are linked when they agree on *keys* and |phi_total diff| <= phi_tol, |t_fuel_avg_k diff| <=
    t_fuel_tol_k, |p4_pa diff| <= p4_tol_pa (0.3 bar). Groups are connected components of the links (union-find);
    an id is assigned when >= 2 cases belong. The group is a ``line_test_candidate`` when the largest and smallest
    ``p_venturi_up_pa`` differ by more than p_venturi_rel (relative to the smaller), NaN ignored.
    Thresholds are [Guess]; a NaN in a compared column never links.
    """
    n = len(df)
    parent = list(range(n))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    phi = df["phi_total"].to_numpy(float)
    tf = df["t_fuel_avg_k"].to_numpy(float)
    p4 = df["p4_pa"].to_numpy(float)
    kv = [df[k].to_numpy() for k in keys]
    for i in range(n):
        for j in range(i + 1, n):
            if any(not (a[i] == a[j]) for a in kv):
                continue
            if abs(phi[i] - phi[j]) <= phi_tol and abs(tf[i] - tf[j]) <= t_fuel_tol_k and abs(p4[i] - p4[j]) <= p4_tol_pa:
                parent[find(i)] = find(j)
    roots = np.array([find(i) for i in range(n)])
    out = df.copy()
    gid = np.full(n, -1, dtype=int)
    cand = np.zeros(n, dtype=bool)
    nxt = 1
    pv = df["p_venturi_up_pa"].to_numpy(float) if "p_venturi_up_pa" in df else np.full(n, np.nan)
    for r in sorted(set(roots)):
        members = np.where(roots == r)[0]
        if len(members) < 2:
            continue
        gid[members] = nxt
        v = pv[members]
        v = v[np.isfinite(v)]
        if len(v) >= 2 and v.min() > 0 and (v.max() - v.min()) / v.min() > p_venturi_rel:
            cand[members] = True
        nxt += 1
    out["line_test_group"] = gid
    out["line_test_candidate"] = cand
    return out
