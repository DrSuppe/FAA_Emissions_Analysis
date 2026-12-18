%FIG_PRESSURE_EXPONENT  Main Fig. 6 (Figures/pressure_exponent.pdf): matched 10-vs-20 bar pairs and exponent vs phi (port of run_pressure_exponent.py figure()).
S = style_paper();
% ---- layout
figW = S.col2;  figH = 3.2;  nrow = 1;  ncol = 2;
% ----
pn = S.csv('pressure_exponent_pairs');  pf = S.csv('pressure_exponent_fuel');
mmap = containers.Map({'o','s','D','^','v','P','*','X'}, {'o','s','d','^','v','+','p','x'});   % matplotlib -> MATLAB markers
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, ncol, 'TileSpacing','compact', 'Padding','compact');
a = nexttile(tl);  hold(a,'on');
for k = 1:height(pn)
    r = pn(k,:);  fi = S.fuelIdx(r.fuel);  if isempty(fi), c = [0 0 0]; else, c = S.fuelRGB(fi,:); end
    m = mmap(char(r.marker_matlab));
    plot(a, log([r.p_lo r.p_hi]), log([r.ei_lo r.ei_hi]), '-', 'Color',[c 0.7], 'LineWidth',0.8);
    plot(a, log(r.p_lo), log(r.ei_lo), m, 'Color',c, 'MarkerSize',4, 'MarkerFaceColor','none');
    plot(a, log(r.p_hi), log(r.ei_hi), m, 'Color',c, 'MarkerSize',4, 'MarkerFaceColor',c);
end
xlabel(a,'ln (P4 / bar)');  ylabel(a,'ln (EI_{NOx} / g kg^{-1})');
title(a,'matched pairs (colour: fuel, marker: config, open: low-P mean)', 'FontSize',8);
b = nexttile(tl);  hold(b,'on');  fuels = unique(pn.fuel, 'stable');  h = gobjects(0);  lab = strings(0);
for f = fuels'
    fi = S.fuelIdx(f);  if isempty(fi), c = [0 0 0]; else, c = S.fuelRGB(fi,:); end
    q = pn(pn.fuel==f,:);  m = pf(pf.fuel==f,:);
    patch(b, [0 1 1 0], m.n_wmean+m.quoted_unc*[-1 -1 1 1], c, 'FaceAlpha',0.12, 'EdgeColor','none', 'HandleVisibility','off');
    yline(b, m.n_wmean, '--', 'Color',c, 'LineWidth',0.8);
    h(end+1) = errorbar(b, q.phi, q.n, q.sigma_n, 'o', 'Color',c, 'MarkerFaceColor',c, 'MarkerSize',4, 'CapSize',4, 'LineStyle','none'); %#ok<SAGROW>
    lab(end+1) = sprintf('%s (N=%d)', f, height(q)); %#ok<SAGROW>
end
xlim(b, [min(pn.phi)-0.05*range(pn.phi)-0.005, max(pn.phi)+0.05*range(pn.phi)+0.005]);
xl = xlim(b);
for p = findobj(b,'Type','patch')', p.XData = xl([1 2 2 1]); end
xlabel(b,'\phi (pair mean)');  ylabel(b,'n per pair');  title(b,'exponent vs phi (dashed: fuel mean, band: quoted unc.)', 'FontSize',8);
legend(b, h, lab, 'Location','best');
S.save(fig, 'pressure_exponent');
