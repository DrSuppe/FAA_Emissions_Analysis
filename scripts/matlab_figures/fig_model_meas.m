%FIG_MODEL_MEAS  Supplement Fig. model_meas: measured vs model EI NOx and CO, log-log, colour by set (port of fig_model_meas.py).
S = style_paper();
figW = S.col2;  figH = 3.2;  nrow = 1;  ncol = 2;   % layout
r  = S.csv('model_meas_points');  sg = S.csv('model_meas_sigma');
sets = ["CAL","H-T","H-HEFA","H-GS190","H-PO","H-LEAN","H-P20"];
rgb = containers.Map(["CAL","H-T","H-HEFA","H-GS190","H-PO","H-LEAN","H-P20","H-ERA","other"], ...
   {[0 114 178]/255,[86 180 233]/255,[0 158 115]/255,[213 94 0]/255,[204 121 167]/255,[230 159 0]/255,[0 0 0],[153 153 51]/255,[.6 .6 .6]});
mkr = containers.Map(["CAL","H-T","H-HEFA","H-GS190","H-PO","H-LEAN","H-P20","H-ERA","other"], {'o','s','d','^','v','x','+','o','o'});
pretty = containers.Map(["other","H-ERA","CAL","H-T","H-HEFA","H-GS190","H-PO","H-LEAN","H-P20"], ...
   {'off-level, in no set','era check only','calibration','Jet A 478 K','HEFA-SPK','GS190','pilot-only','lean, \phi<0.42','2 MPa'});
obs = {'ei_nox_meas','EI_NOx_model','EI_{NOx}',sg.sigma_ln_nox; 'ei_co_meas','EI_CO_model','EI_{CO}',sg.sigma_ln_co};
fig = S.newfig(figW, figH);
tl = tiledlayout(fig, nrow, ncol, 'TileSpacing','compact', 'Padding','compact');
for k = 1:2
    ax = nexttile(tl);  hold(ax,'on');  box(ax,'off');
    meas = obs{k,1};  mod = obs{k,2};  sig = obs{k,4};
    lo = min([r.(meas); r.(mod)])*0.7;  hi = max([r.(meas); r.(mod)])*1.4;  xs = [lo hi];
    for lab = ["other","H-ERA",sets]
        g = r(r.set_label==lab,:);
        if isempty(g), continue, end
        c = rgb(lab);  m = mkr(lab);
        if any(m == 'x+'), scatter(ax, g.(meas), g.(mod), 9, c, m, 'LineWidth',0.6, 'MarkerEdgeAlpha',0.8);
        else, scatter(ax, g.(meas), g.(mod), 9, c, m, 'filled', 'MarkerFaceAlpha',0.8, 'MarkerEdgeColor','none'); end
    end
    plot(ax, xs, xs, 'k-', 'LineWidth',0.8);
    for f = [2 0.5], plot(ax, xs, xs*f, 'k:', 'LineWidth',0.8); end
    for f = exp([2 -2]*sig), plot(ax, xs, xs*f, 'k--', 'LineWidth',0.7); end
    set(ax,'XScale','log','YScale','log','XLim',xs,'YLim',xs);  pbaspect(ax,[1 1 1]);
    tk = [1 2 5 10 20 50 100 200];  tk = tk(tk>=lo & tk<=hi);
    set(ax,'XTick',tk,'YTick',tk,'XMinorTick','off','YMinorTick','off','XMinorGrid','off','YMinorGrid','off');
    xlabel(ax, sprintf('measured %s (g/kg)', obs{k,3}), 'FontSize',8);  ylabel(ax, sprintf('model %s (g/kg)', obs{k,3}), 'FontSize',8);
end
h = gobjects(0);  lab = strings(0);
for key = [sets "H-ERA" "other"]
    n = sum(r.set_label==key);  c = rgb(key);  m = mkr(key);
    if any(m == 'x+'), h(end+1) = plot(ax,NaN,NaN,m,'MarkerSize',4,'Color',c,'LineWidth',0.6); %#ok<SAGROW>
    else, h(end+1) = plot(ax,NaN,NaN,m,'MarkerSize',4,'Color',c,'MarkerFaceColor',c); end %#ok<SAGROW>
    lab(end+1) = sprintf('%s (n=%d)', pretty(key), n); %#ok<SAGROW>
end
h(end+1) = plot(ax,NaN,NaN,'k-','LineWidth',0.8);   lab(end+1) = "1:1";
h(end+1) = plot(ax,NaN,NaN,'k:','LineWidth',0.8);   lab(end+1) = "factor 2";
h(end+1) = plot(ax,NaN,NaN,'k--','LineWidth',0.7);  lab(end+1) = "\pm2\sigma_{ln}";
lg = legend(ax, h, lab, 'Location','northwest', 'FontSize',6.5);  lg.ItemTokenSize = [14 6];
S.save(fig, 'model_meas');
