%% TAO virtual hybrid simulation
% Requires Control System Toolbox and Signal Processing Toolbox.
stiffness_scale = 1;   % Scales both specimen stiffness values.
intensity_factor = []; % [] uses the intensity in simulation_config.mat.

tao_folder = fileparts(mfilename('fullpath'));
addpath(tao_folder);
clc;
result = tao_simulate(tao_folder, stiffness_scale, intensity_factor);
plot_tao_result(result);
fprintf('%s\n', result.status);
if strcmp(result.status, 'COMPLETED')
    disp(result.ncf);
    disp(result.j_metrics);
end
