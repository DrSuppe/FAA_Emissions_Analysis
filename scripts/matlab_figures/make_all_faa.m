%MAKE_ALL  Run every MATLAB figure script (after: .venv/bin/python scripts/matlab_figures/export_figure_data.py).
%   Run it by full path or with scripts/matlab_figures on the path; a failing figure is reported at the end, the others still run.
here = fileparts(mfilename('fullpath'));  addpath(here);
names = {'fig_t115_knee_jetA','fig_t164c_knee','fig_ei_phi','fig_pressure_exponent','fig_zone_mainonly', ...
         'fig_closure','fig_matrix','fig_ei_tfuel','fig_model_meas'};
failed = {};
for k = 1:numel(names)
    fprintf("--- %s\n", names{k});  close all;  clearvars -except names failed k here;
    try
        run(fullfile(here, [names{k} '.m']));
    catch err
        fprintf(2, 'FAILED %s: %s\n', names{k}, err.message);  failed{end+1} = names{k}; %#ok<SAGROW>
    end
end
close all;
if ~isempty(failed), error('make_all: %d figure(s) failed: %s', numel(failed), strjoin(failed, ', ')); end
