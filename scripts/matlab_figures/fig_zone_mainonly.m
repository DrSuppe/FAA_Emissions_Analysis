%FIG_ZONE_MAINONLY  Main Fig. 7 (Figures/zone_mainonly.png): (a) NOx formed per zone, (b) GS190 main-only fuel heating.
%   Panel (a) ports zone_plot_rmfix.py (2026-12-15 session), panel (b) the t145 block of t145_circuit_decoupled.py.
S = style_paper();
% ---- layout
figW = 13.3;  figH = 4.2;  nrow = 1;  ncol = 2;  widths = [1.7 1];     % panel (a) is wider than (b)
% ----
za = S.csv('zone_mainonly_a_zoneshares');  mo = S.csv('zone_mainonly_b_mainonly');  bh = S.csv('zone_mainonly_b_bothheated');
zones = ["pilot","main_burning","main_unburnt","main_D","recirculation","post_flame_core","film_stream"];
zc = [0 114 178; 230 159 0; 240 228 66; 213 94 0; 0 158 115; 153 153 153; 86 180 233]/255;
zl = ["pilot","main burning","main extinguished/air-only","main near-stoichiometric bin (two-mode)","recirculation","post flame core","film stream"];
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, 1, sum(widths)*10, 'TileSpacing','compact', 'Padding','compact');
a = nexttile(tl, [1 round(widths(1)/sum(widths)*sum(widths)*10)]);  hold(a,'on');  box(a,'on');
n = height(za);  pos = zeros(n,1);  neg = zeros(n,1);  h = gobjects(numel(zones),1);
for z = 1:numel(zones)
    v = za.(zones(z));
    for i = 1:n
        if v(i) >= 0, b0 = pos(i); else, b0 = neg(i); end
        if v(i) ~= 0, rectangle(a, 'Position',[za.x(i)-0.4, min(b0,b0+v(i)), 0.8, abs(v(i))], 'FaceColor',zc(z,:), 'EdgeColor','w', 'LineWidth',0.4); end
    end
    pos = pos + max(v,0);  neg = neg + min(v,0);
    h(z) = patch(a, NaN, NaN, zc(z,:), 'EdgeColor','w');
end
yline(a, 0, 'k-', 'LineWidth',0.6);  yline(a, 1, ':', 'Color',[.5 .5 .5], 'LineWidth',0.6);
set(a, 'XTick', za.x, 'XTickLabel', repmat({''}, n, 1), 'FontSize',8, 'TickLabelInterpreter','none');
xlim(a, [min(za.x)-0.7, max(za.x)+0.7]);  ylim(a, [min(neg)-0.1, max(pos)+0.1]);
for i = 1:n, text(a, za.x(i), a.YLim(1), {char(za.network(i)); char(za.label_t(i))}, 'HorizontalAlignment','center', 'VerticalAlignment','top', 'FontSize',8, 'Clipping','off'); end  % multi-line labels via text(): a newline inside an XTickLabel entry is split into separate ticks
ylabel(a, {'share of NO_x at the sampling plane','formed in the zone'}, 'FontSize',9);
title(a, 'NO_x formed per zone, Jet A at 0.95 MPa and equivalence ratio 0.47 (pilot-only case at 0.5 MPa), baseline network and two-mode network (r_m held)', 'FontSize',7);
xlabel(a, {' ';' ';' '}, 'FontSize',8);  % blank lines reserve room under the text() tick labels so the southoutside legend does not overlap them
lg = legend(a, h, zl, 'Location','southoutside', 'NumColumns',4, 'FontSize',7);  lg.ItemTokenSize = [14 6];
text(a, -0.1, 1.04, '(a)', 'Units','normalized', 'FontSize',11);
b = nexttile(tl, [1 sum(widths)*10 - round(widths(1)/sum(widths)*sum(widths)*10)]);  hold(b,'on');  box(b,'on');
h1 = plot(b, bh.t_main_k, bh.ei_nox, 's--', 'Color',[.55 .55 .55], 'MarkerFaceColor','w', 'MarkerSize',6);
h2 = plot(b, mo.t_main_k, mo.baseline_frozen, '^-', 'Color',[31 119 180]/255, 'MarkerFaceColor',[31 119 180]/255, 'LineWidth',1.5);
h3 = plot(b, mo.t_main_k, mo.two_mode_frozen, 'v-', 'Color',[214 39 40]/255, 'MarkerFaceColor',[214 39 40]/255, 'LineWidth',1.5);
h4 = errorbar(b, mo.t_main_k, mo.ei_nox, mo.ei_nox_std, 'o-', 'Color','k', 'MarkerFaceColor','k', 'LineWidth',1.5, 'CapSize',0, 'MarkerSize',6);
xlabel(b,'main-circuit fuel temperature [K]','FontSize',9);  ylabel(b,'EI NO_x [g/kg]','FontSize',9);
title(b,'GS190, phi 0.52, P3 142 psia: main-only fuel heating','FontSize',9,'Interpreter','none');
legend(b, [h1 h4 h2 h3], {'measured, both circuits heated (other days)','measured, main only (pilots 310-345 K)','baseline network (frozen)','two-mode network, r_m held (frozen)'}, 'Location','southeast', 'FontSize',7, 'Interpreter','tex');
text(b, -0.14, 1.04, '(b)', 'Units','normalized', 'FontSize',11);
S.save(fig, 'zone_mainonly');
