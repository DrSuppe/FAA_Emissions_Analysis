function S = style_paper()
%STYLE_PAPER Shared style for the MATLAB ports of the paper figures (mirror of scripts/paper_figures/_style.py).
%   S = style_paper() sets graphics defaults and returns colours, widths and helpers:
%     S.root, S.csv(name), S.newfig(w,h), S.save(fig,name), S.fuel(f), S.fuelLabel(f), S.tab10
S.root = fileparts(fileparts(fileparts(mfilename('fullpath'))));   % repo root
S.col1 = 3.25;  S.col2 = 6.75;                                     % inch, asmeconf column and text width
S.fuels = {'Jet A','HEFA','GS190'};
S.fuelRGB = [31 119 180; 44 160 44; 217 95 2]/255;  % FUEL_COLOURS
S.fuelLab = {'Jet A','HEFA-SPK','GS190'};                          % FUEL_LABELS
S.levels = [366 478 589];  S.levelTol = 30;
S.tab10 = [31 119 180; 255 127 14; 44 160 44; 214 39 40; 148 103 189; 140 86 75; 227 119 194; 127 127 127; 188 189 34; 23 190 207]/255;
S.fontName = 'Helvetica';
set(groot, 'defaultAxesFontName',S.fontName, 'defaultTextFontName',S.fontName, 'defaultLegendFontName',S.fontName, ...
    'defaultAxesFontSize',7, 'defaultAxesLabelFontSizeMultiplier',8/7, 'defaultAxesTitleFontSizeMultiplier',8/7, ...
    'defaultLegendFontSize',7, 'defaultAxesLineWidth',0.6, 'defaultAxesBox','off', 'defaultAxesTickDir','out', ...
    'defaultAxesTickLength',[0.015 0.015], 'defaultAxesXGrid','on', 'defaultAxesYGrid','on', ...
    'defaultAxesGridAlpha',1, 'defaultAxesGridColor',[0.88 0.88 0.88], 'defaultAxesMinorGridColor',[0.9 0.9 0.9], 'defaultAxesGridLineWidth',0.4, 'defaultLineLineWidth',1.0, ...
    'defaultAxesTitleFontWeight','normal', 'defaultLegendBox','off');
S.csv     = @(name) readtable(fullfile(S.root,'data','processed','matlab_figures',[name '.csv']), 'TextType','string', 'VariableNamingRule','modify', 'DatetimeType','text');
S.newfig  = @newfig;
S.save    = @(fig,name) savefig_paper(S.root, fig, name);
S.fuelIdx = @(f) find(strcmp(S.fuels, string(f)));
end

function fig = newfig(w, h)
fig = figure('Units','inches','Position',[1 1 w h],'Color','w','PaperUnits','inches','PaperSize',[w h],'PaperPosition',[0 0 w h]);
end

function savefig_paper(root, fig, name)
d = fullfile(root,'docs','paper_ideal','Figures','matlab');
if ~exist(d,'dir'), mkdir(d); end
exportgraphics(fig, fullfile(d,[name '.pdf']), 'ContentType','vector');
exportgraphics(fig, fullfile(d,[name '.png']), 'Resolution',200);
fprintf('wrote %s.pdf/.png\n', fullfile(d,name));
end
