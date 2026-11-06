%% TAO virtual hybrid simulation: open and press Run.
stiffness_scale = 1;  % scales both specimen stiffness values
intensity = 1;        % earthquake intensity factor

addpath(fileparts(mfilename('fullpath')));
clc;
result = tao_model(stiffness_scale, intensity);
tao_plot(result);
disp(result.status);
if strcmp(result.status, 'COMPLETED')
    disp(result.ncf);
    disp(result.J);
end
