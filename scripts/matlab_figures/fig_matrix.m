%FIG_MATRIX  Supplement Fig. matrix: phi vs T_fuel, colour fuel, marker mode (port of scripts/paper_figures/fig_matrix.py).
S = style_paper();
% ---- layout (one-line changes for a compact variant)
figW = S.col1;  figH = 2.4;
% ----
d = S.csv('matrix_points');
fig = S.newfig(figW, figH);  ax = axes(fig);  hold(ax,'on');  grid(ax,'on');  ax.Layer = 'bottom';
ymax = max(d.phi_metered) + 0.12;
ylim(ax, [min(d.phi_metered)-0.05*(max(d.phi_metered)-min(d.phi_metered)), ymax]);
for lv = S.levels
    patch(ax, lv+S.levelTol*[-1 1 1 -1], ax.YLim([1 1 2 2]), [0.9 0.9 0.9], 'EdgeColor','none', 'HandleVisibility','off');
end
for i = 1:3
    c = S.fuelRGB(i,:);
    s = d(d.fuel==S.fuels{i} & d.mode=="pilot_and_main",:);
    scatter(ax, s.t_fuel_avg_k, s.phi_metered, 14, c, 'o', 'filled', 'MarkerEdgeColor',c, 'LineWidth',0.7, 'HandleVisibility','off');
    s = d(d.fuel==S.fuels{i} & d.mode=="pilot_only",:);
    scatter(ax, s.t_fuel_avg_k, s.phi_metered, 14, c, '^', 'MarkerFaceColor','none', 'LineWidth',0.7, 'HandleVisibility','off');
end
xlabel(ax,'fuel temperature T_{fuel} (K)');  ylabel(ax,'equivalence ratio \phi (-)');
h = gobjects(5,1);  lab = strings(5,1);
for i = 1:3
    h(i) = plot(ax,NaN,NaN,'o','MarkerSize',4,'Color',S.fuelRGB(i,:),'MarkerFaceColor',S.fuelRGB(i,:));
    lab(i) = sprintf('%s (n=%d)', S.fuelLab{i}, sum(d.fuel==S.fuels{i}));
end
h(4) = plot(ax,NaN,NaN,'o','MarkerSize',4,'Color',[.3 .3 .3],'MarkerFaceColor',[.3 .3 .3]);  lab(4) = "pilot and main";
h(5) = plot(ax,NaN,NaN,'^','MarkerSize',4,'Color',[.3 .3 .3]);                               lab(5) = "pilot only";
lg = legend(ax, h, lab, 'Location','northwest', 'NumColumns',2, 'FontSize',6.5);  lg.ItemTokenSize = [10 6];
S.save(fig, 'matrix');
