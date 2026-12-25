%% Flatten archived Simulink timeseries for the static report builder
clearvars;

repo_root = fileparts(fileparts(mfilename('fullpath')));
source_file = fullfile(repo_root,'helper','reporty_2.mat');
source = load(source_file,'Force_act','t','x1_vrths','alpha_data','ind_data','b_th','k_e','fs');

time = source.t(:);
displacement_mm = source.x1_vrths(:)*1000;
force_kn = interp1(source.Force_act.Time(:),source.Force_act.Data(:),time,'linear')/1000;
stiffness_kn_per_mm = source.alpha_data(:)*(source.k_e/1e6);
ncf = source.ind_data(:);
ncf_threshold = source.b_th;
simulation_rate_hz = source.fs;

output_file = fullfile(repo_root,'bouc-wen','output','manual_case_iii_simulink_signals.mat');
save(output_file,'time','displacement_mm','force_kn','stiffness_kn_per_mm', ...
    'ncf','ncf_threshold','simulation_rate_hz','source_file');
fprintf('Saved direct archived Simulink signals to %s\n',output_file);
