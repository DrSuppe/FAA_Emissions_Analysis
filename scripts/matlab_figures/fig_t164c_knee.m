%FIG_T164C_KNEE  Main Fig. 4 (Figures/t164c_knee.png): Jet A NOx on the two sweep days, linear vs two-segment, break bootstrap.
%   Port of the (c) block of docs/analysis/reviewer_2026-12-16/t164_co_lean_knee.py.
S = style_paper();
% ---- layout
figW = 15;  figH = 4;  nrow = 1;  ncol = 3;
% ----
days = ["2026-10-15","2026-10-22"];  br = S.csv('t164c_knee_breaks');  bt = S.csv('t164c_knee_breakboot');
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, ncol, 'TileSpacing','compact', 'Padding','compact');
for k = 1:2
    ax = nexttile(tl);  hold(ax,'on');  box(ax,'on');
    p = S.csv(char("t164c_knee_points_" + days(k)));  cv = S.csv(char("t164c_knee_curves_" + days(k)));  r = br(br.day==days(k),:);
    pt = patch(ax, [r.tb_p16 r.tb_p84 r.tb_p84 r.tb_p16], [0 0 1 1], [1 0 0], 'FaceAlpha',0.15, 'EdgeColor','none', 'HandleVisibility','off');
    h1 = plot(ax, p.t_fuel_avg_k, p.ei_nox_g_kg, 'ko', 'MarkerSize',4, 'MarkerFaceColor','k');
    h2 = plot(ax, cv.t_fuel_avg_k, cv.linear, 'b--');
    h3 = plot(ax, cv.t_fuel_avg_k, cv.two_segment, 'r-');
    yl = [min(p.ei_nox_g_kg) max(p.ei_nox_g_kg)];  ylim(ax, yl + 0.05*diff(yl)*[-1 1]);
    ax.Children(end).Parent.Children;  %#ok<VUNUS>
    yl2 = ax.YLim;  pt.YData = yl2([1 1 2 2]);
    xlabel(ax,'fuel T [K]');  ylabel(ax,'EI_NOx [g/kg]','Interpreter','none');
    title(ax, sprintf('%s  (shaded: 68 %% bootstrap of break)', days(k)), 'FontSize',9, 'Interpreter','none');
    legend(ax, [h2 h3], {'linear', sprintf('2-seg, break %.0f K', r.tb_k)}, 'Location','best', 'FontSize',8);
end
ax = nexttile(tl);  hold(ax,'on');  box(ax,'on');  names = string(bt.Properties.VariableNames);  nlab = [days "pooled_dayFE"];  edges = 330:8:572;
for i = 1:numel(names)
    v = bt.(names(i));  v = v(~isnan(v));
    histogram(ax, v, edges, 'DisplayStyle','stairs', 'Normalization','pdf', 'EdgeColor',S.tab10(i,:), 'LineWidth',1.0, 'DisplayName', nlab(i));
end
xlabel(ax,'bootstrap break [K]');  title(ax,'break distribution (within-day case bootstrap)','FontSize',9);  legend(ax,'Location','best','Interpreter','none','FontSize',8);
S.save(fig, 't164c_knee');
