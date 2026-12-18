%FIG_CLOSURE  Supplement Fig. closure: beta_N2 and EI_NOx metered/c.b. per test day (port of fig_closure.py).
S = style_paper();
figW = S.col2;  figH = 3.0;  vgap = 0.12;      % layout
d  = S.csv('closure_days');  gp = S.csv('closure_gaps');  dl = S.csv('closure_daylabels');  cn = S.csv('closure_counts');
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, 2, 1, 'TileSpacing','none', 'Padding','compact');
ax1 = nexttile(tl);  ax2 = nexttile(tl);
hold(ax1,'on');  hold(ax2,'on');  nd = height(dl);
patch(ax1, [0.5 nd+0.5 nd+0.5 0.5], [0.85 0.85 1.15 1.15], [0.9 0.9 0.9], 'EdgeColor','none');
for i = 1:3
    s = d(d.fuel==S.fuels{i},:);  c = S.fuelRGB(i,:);
    errorbar(ax1, s.day_index, s.beta_median, s.beta_median-s.beta_p16, s.beta_p84-s.beta_median, 'o', 'Color',c, 'MarkerFaceColor',c, 'MarkerSize',3, 'LineWidth',0.8, 'CapSize',0);
    errorbar(ax2, s.day_index, s.ratio_nox_median, s.ratio_nox_median-s.ratio_nox_p16, s.ratio_nox_p84-s.ratio_nox_median, 'o', 'Color',c, 'MarkerFaceColor',c, 'MarkerSize',3, 'LineWidth',0.8, 'CapSize',0);
end
for g = gp.gap_before_day_index'
    xline(ax1, g-0.5, ':', 'Color',[.4 .4 .4], 'LineWidth',0.8);  xline(ax2, g-0.5, ':', 'Color',[.4 .4 .4], 'LineWidth',0.8);
end
yline(ax2, 1.0, '-', 'Color',[.5 .5 .5], 'LineWidth',0.6);
ylabel(ax1,'\beta_{N_2} (-)');  ylabel(ax2,'EI_{NOx} metered / c.b. (-)');
set(ax1,'XTickLabel',[]);  xlim(ax1,[0.5 nd+0.5]);  xlim(ax2,[0.5 nd+0.5]);
set(ax2,'XTick',1:nd,'XTickLabel',cellstr(dl.label),'XTickLabelRotation',90,'FontSize',5.5);
xlabel(ax2,'test day (date order)','FontSize',8);
h = gobjects(3,1);  lab = strings(3,1);
for i = 1:3
    h(i) = plot(ax1,NaN,NaN,'o','MarkerSize',4,'Color',S.fuelRGB(i,:),'MarkerFaceColor',S.fuelRGB(i,:));
    lab(i) = sprintf('%s (n=%d)', S.fuelLab{i}, cn.n(cn.fuel==S.fuels{i}));
end
lg = legend(ax1, h, lab, 'Location','northwest', 'NumColumns',3, 'FontSize',6.5);  lg.ItemTokenSize = [10 6];
S.save(fig, 'closure');
