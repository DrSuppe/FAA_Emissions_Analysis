%FIG_T115_KNEE_JETA  Main Fig. 3 (Figures/t115_knee_jetA.png): Jet A EI vs fuel temperature, day offsets removed; NOx break bootstrap.
%   Port of the 'Fig 1' block of docs/analysis/reviewer_2026-12-15/t115_superheat.py.
S = style_paper();
% ---- layout
figW = 13;  figH = 4.0;  nrow = 1;  ncol = 3;
% ----
p = S.csv('t115_knee_jetA_points');  cv = S.csv('t115_knee_jetA_curves');  bb = S.csv('t115_knee_jetA_breakboot');  mt = S.csv('t115_knee_jetA_meta');
days = unique(p.test_date);  % first-seen order = sorted dates
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, ncol, 'TileSpacing','compact', 'Padding','compact');
tags = {'nox','co'};
sp = {'nox_day_adjusted','EI NO_x, day-adjusted [g/kg]'; 'co_day_adjusted','EI CO, day-adjusted [g/kg]'};
for k = 1:2
    ax = nexttile(tl);  hold(ax,'on');  grid(ax,'on');  box(ax,'on');  h = gobjects(0);  lab = strings(0);
    for i = 1:numel(days)
        m = p.test_date==days(i);  c = S.tab10(mod(i-1,10)+1,:);
        h(end+1) = scatter(ax, p.t_fuel_avg_k(m), p.(sp{k,1})(m), 16, c, 'filled', 'MarkerFaceAlpha',0.75); lab(end+1) = days(i); %#ok<SAGROW>
    end
    if k == 1
        h(end+1) = plot(ax, cv.t_fuel_avg_k, cv.nox_two_segment, 'k-', 'LineWidth',1.8);  lab(end+1) = sprintf('two-segment, break %.0f K', mt.tb_nox_k);
    end
    lin = cv.([tags{k} '_linear']);
    h(end+1) = plot(ax, cv.t_fuel_avg_k, lin, 'k--', 'LineWidth',1.2);  lab(end+1) = "linear";
    xlabel(ax,'mass-weighted fuel temperature [K]');  ylabel(ax, sp{k,2});
    title(ax, sprintf('Jet A, equivalence ratio 0.47-0.51 (%d cases, %d test days)', mt.n, mt.n_days), 'FontSize',9);
    if k == 1, lg = legend(ax, h, lab, 'Location','northwest', 'NumColumns',2, 'FontSize',6);  lg.ItemTokenSize = [14 6]; end
end
ax = nexttile(tl);  box(ax,'on');
histogram(ax, bb.break_k, 330:8:572, 'FaceColor',[31 95 168]/255, 'FaceAlpha',0.6, 'EdgeColor','none');
xlabel(ax,'break in fuel temperature [K]');  ylabel(ax,'bootstrap draws over test days');  title(ax,'NO_x break, bootstrap over test days','FontSize',9);
legend(ax, 'NO_x', 'Location','northeast');
S.save(fig, 't115_knee_jetA');
