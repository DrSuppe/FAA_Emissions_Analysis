%FIG_EI_TFUEL  Supplement Fig. ei_tfuel: EI NOx, CO, UHC vs T_fuel, OLS per fuel and mode (port of fig_ei_tfuel.py).
S = style_paper();
figW = S.col1;  figH = 5.4;  nrow = 3;          % layout
d  = S.csv('ei_tfuel_points');  ft = S.csv('ei_tfuel_fits');  mt = S.csv('ei_tfuel_meta');
spec = {'ei_nox_g_kg','EI_{NOx} (g/kg)'; 'ei_co_g_kg','EI_{CO} (g/kg)'; 'ei_uhc_g_kg','EI_{UHC} (g/kg)'};
lsty = ["-","--"];  mlab = ["P+M","PO"];
modes = ["pilot_and_main","pilot_only"];  mk = {'o','^'};
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, 1, 'TileSpacing','compact', 'Padding','compact');
for k = 1:3
    ax = nexttile(tl);  hold(ax,'on');
    col = spec{k,1};
    for i = 1:3
        c = S.fuelRGB(i,:);
        for m = 1:2
            s = d(d.fuel==S.fuels{i} & d.mode==modes(m) & ~isnan(d.(col)),:);
            if isempty(s), continue, end
            solid = (m==1) & (s.in_p4_band==1);
            scatter(ax, s.t_fuel_avg_k(solid),  s.(col)(solid),  9, c, mk{m}, 'filled', 'MarkerFaceAlpha',0.85, 'MarkerEdgeColor',c, 'LineWidth',0.6);
            scatter(ax, s.t_fuel_avg_k(~solid), s.(col)(~solid), 9, c, mk{m}, 'MarkerEdgeColor',c, 'LineWidth',0.6, 'MarkerEdgeAlpha',0.85);
            f = ft(ft.species==string(col) & ft.fuel==S.fuels{i} & ft.mode==modes(m),:);
            if ~isempty(f)
                x = [f.x_min f.x_max];  plot(ax, x, f.intercept+f.slope*x, 'Color',c, 'LineStyle',lsty(m), 'LineWidth',0.9);
            end
        end
    end
    ylabel(ax, spec{k,2});
    if k < 3, ax.XTickLabel = []; else, xlabel(ax,'fuel temperature T_{fuel} (K)','FontSize',8); end
    if k == 1
        yl = ylim(ax);  ylim(ax, [yl(1), yl(2)+0.6*diff(yl)]);
        h = gobjects(0);  lab = strings(0);
        for i = 1:3
            for m = 1:2
                f = ft(ft.species=="ei_nox_g_kg" & ft.fuel==S.fuels{i} & ft.mode==modes(m),:);
                ml = mlab(m);
                filled = {S.fuelRGB(i,:),'none'};
                if isempty(f)
                    if any(d.fuel==S.fuels{i} & d.mode==modes(m))
                        h(end+1) = plot(ax,NaN,NaN,mk{m},'MarkerSize',3.5,'LineStyle','none','Color',S.fuelRGB(i,:),'MarkerFaceColor',filled{m}); %#ok<SAGROW>
                        lab(end+1) = sprintf('%s, %s: points only', S.fuelLab{i}, ml); %#ok<SAGROW>
                    end
                    continue
                end
                err = "";  if S.fuels{i}=="Jet A" && m==1, err = sprintf('\\pm%.3f', mt.day_boot_sd_jetA_pm_nox); end
                h(end+1) = plot(ax,NaN,NaN,mk{m},'MarkerSize',3.5,'LineStyle',lsty(m),'LineWidth',0.9,'Color',S.fuelRGB(i,:),'MarkerFaceColor',filled{m}); %#ok<SAGROW>
                lab(end+1) = sprintf('%s, %s: %.3f%s', S.fuelLab{i}, ml, f.slope, err); %#ok<SAGROW>
            end
        end
        lg = legend(ax, h, lab, 'Location','northwest', 'FontSize',6);  lg.ItemTokenSize = [14 6];
        lg.Title.String = {'NOx slope (g/kg/K; \pm day bootstrap); P+M: \phi 0.47-0.51,', 'p_4 0.9-1.1 MPa (hollow: off band); PO: pilot only'};
        lg.Title.FontSize = 5.5;  lg.Title.FontWeight = 'normal';
    end
end
linkaxes(findall(fig,'Type','axes'),'x');
S.save(fig, 'ei_tfuel');
