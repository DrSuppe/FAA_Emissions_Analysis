%FIG_EI_PHI  Main Fig. 5 (Figures/ei_phi.pdf): EI NOx and CO vs phi at the three fuel-temperature levels (port of fig_ei_phi.py).
S = style_paper();
% ---- layout (compact variant: change figW/figH, e.g. S.col1 x 3.0 with nrow/ncol unchanged)
figW = S.col2;  figH = 3.6;  nrow = 2;  ncol = 3;
% ----
d = S.csv('ei_phi_points');  ft = S.csv('ei_phi_fits');
levels = [366 478 589];  cols = {'ei_nox_g_kg','ei_co_g_kg'};  ylab = {'EI_{NOx} (g/kg)','EI_{CO} (g/kg)'};
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, ncol, 'TileSpacing','compact', 'Padding','compact');
ax = gobjects(2,3);
for i = 1:2
    for j = 1:3
        ax(i,j) = nexttile(tl);  hold(ax(i,j),'on');
        for f = 1:3
            c = S.fuelRGB(f,:);
            s = d(d.level_k==levels(j) & d.fuel==S.fuels{f},:);  inb = s.in_p4_band==1;
            scatter(ax(i,j), s.phi_metered(inb),  s.(cols{i})(inb),  8, c, 'filled', 'MarkerFaceAlpha',0.85);
            scatter(ax(i,j), s.phi_metered(~inb), s.(cols{i})(~inb), 8, c, 'MarkerEdgeColor',c, 'LineWidth',0.5, 'MarkerEdgeAlpha',0.85);
            q = ft(ft.level_k==levels(j) & ft.fuel==S.fuels{f},:);
            if i==1 && ~isempty(q), x = [q.x_min q.x_max];  plot(ax(i,j), x, q.intercept+q.slope*x, 'Color',c); end
        end
        if j > 1, ax(i,j).YTickLabel = []; end
        if i == 1, ax(i,j).XTickLabel = []; title(ax(i,j), sprintf('%d K', levels(j)), 'FontSize',8); end
        if j == 1, ylabel(ax(i,j), ylab{i}, 'FontSize',8); end
        if i == 2, xlabel(ax(i,j), 'equivalence ratio \phi (-)', 'FontSize',8); end
    end
end
for i = 1:2, linkaxes(ax(i,:),'y'); end
for j = 1:3, linkaxes(ax(:,j),'x'); end
for j = 1:3                                   % slope annotations, top row
    lines = "slope (g/kg per 0.1 \phi)";
    for f = 1:3
        q = ft(ft.level_k==levels(j) & ft.fuel==S.fuels{f},:);
        if ~isempty(q), lines(end+1) = sprintf('%s: %.1f', S.fuelLab{f}, 0.1*q.slope); end %#ok<SAGROW>
    end
    text(ax(1,j), 0.04, 0.96, lines, 'Units','normalized', 'VerticalAlignment','top', 'FontSize',5.8);
end
h = gobjects(4,1);  lab = strings(4,1);
for f = 1:3
    h(f) = plot(ax(2,2),NaN,NaN,'o','MarkerSize',4,'Color',S.fuelRGB(f,:),'MarkerFaceColor',S.fuelRGB(f,:));
    lab(f) = sprintf('%s (n=%d)', S.fuelLab{f}, sum(d.fuel==S.fuels{f}));
end
h(4) = plot(ax(2,2),NaN,NaN,'o','MarkerSize',4,'Color',[.4 .4 .4],'LineWidth',0.6);  lab(4) = "p_4 outside 0.9-1.1 MPa, not fitted";
lg = legend(ax(2,2), h, lab, 'Location','northeast', 'FontSize',6.5);  lg.ItemTokenSize = [10 6];
lg.Title.String = 'fits on filled points';  lg.Title.FontSize = 6.5;  lg.Title.FontWeight = 'normal';
S.save(fig, 'ei_phi');
