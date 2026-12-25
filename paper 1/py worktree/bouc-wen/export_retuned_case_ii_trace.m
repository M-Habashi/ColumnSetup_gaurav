%% Export the retuned Controller-A-held trajectory up to a finite failure limit
clearvars;
close all;
clc;

repo_root = fileparts(fileparts(mfilename('fullpath')));
cd(repo_root);

Building_c=1; plot_on='n'; modified=1; consider_damage=0; b_th=0.14;
num_add=0; enable_indicator_plot=0; test_name='retuned_case_ii_export';
real_time='n'; fs=4096; dt_rths=1/fs; ii=1;
calibration_file=fullfile(repo_root,'bouc-wen','output','bouc_wen_closed_loop_retuned.mat');
calibration=load(calibration_file,'accepted_parameters','final_pass');
assert(isfield(calibration,'final_pass') && logical(calibration.final_pass), ...
    'The closed-loop Controller A/B calibration is not accepted.');
assert(isfield(calibration,'accepted_parameters') && ...
    numel(calibration.accepted_parameters)==4 && ...
    all(isfinite(calibration.accepted_parameters)), ...
    'Expected four finite closed-loop calibration parameters.');
accepted_parameters=double(calibration.accepted_parameters(:)');
bw_linear_fraction=accepted_parameters(1); bw_delta_eta=accepted_parameters(2);
bw_delta_beta=accepted_parameters(3); bw_delta_gamma=accepted_parameters(4);
bw_lse_samples=round(0.2*fs); bw_blend_rate=1000;
bw_indicator_dt=100/fs;
F1_input_file; F1_Modifications; F2_controller;

model_file = fullfile(repo_root, 'bouc-wen', 'vRTHS_bouc_wen_closed_loop.slx');
model_name = 'vRTHS_bouc_wen_closed_loop';
if bdIsLoaded(model_name), close_system(model_name,0); end
load_system(model_file);

% Hold Controller A.
control_path=[model_name '/Control'];
controller_a=get_param([control_path '/Transfer Fcn'],'PortHandles');
controller_switch=get_param([control_path '/Switch'],'PortHandles');
delete_connected_line(controller_switch.Inport(3));
add_line(control_path,controller_a.Outport(1),controller_switch.Inport(3),'autorouting','on');

% Stop normally at a clearly divergent but finite 20 mm displacement.
abs_path=[model_name '/Case II displacement magnitude'];
compare_path=[model_name '/Case II 20 mm failure boundary'];
stop_path=[model_name '/Case II safety stop'];
add_block('simulink/Math Operations/Abs',abs_path,'Position',[1200 300 1235 330]);
add_block('simulink/Logic and Bit Operations/Compare To Constant',compare_path, ...
    'const','0.020','relop','>=','Position',[1275 295 1375 335]);
add_block('simulink/Sinks/Stop Simulation',stop_path, ...
    'Position',[1415 300 1470 330]);
for yellow_path={abs_path,compare_path,stop_path}
    set_param(yellow_path{1},'BackgroundColor','yellow');
end
set_param([control_path '/Switch'],'BackgroundColor','yellow');
plant=get_param([model_name '/CONTROL PLANT'],'PortHandles');
abs_block=get_param(abs_path,'PortHandles');
compare_block=get_param(compare_path,'PortHandles');
stop_block=get_param(stop_path,'PortHandles');
add_line(model_name,plant.Outport(2),abs_block.Inport(1),'autorouting','on');
add_line(model_name,abs_block.Outport(1),compare_block.Inport(1),'autorouting','on');
add_line(model_name,compare_block.Outport(1),stop_block.Inport(1),'autorouting','on');

set_param(model_name,'SolverType','Fixed-step','Solver','ode4', ...
    'StopTime','tend','FixedStep','dt_rths','SimulationMode','normal');
sim_out=sim(model_name,'ReturnWorkspaceOutputs','on');
try
    X=sim_out.get('X_m');
catch
    X=X_m;
end
if isa(X,'timeseries')
    time=X.Time(:); x1_vrths=X.Data(:,1);
else
    time=t(:); x1_vrths=X(:,1);
end
bw_k_factor=extract_signal(sim_out,'bw_k_factor',time,1.0);
bw_restoring_force=extract_signal(sim_out,'bw_restoring_force',time,0.0);
indicator=extract_signal(sim_out,'indicator',time,1.0);
bw_beta=extract_signal(sim_out,'bw_beta',time,1.0);
peak_abs_displacement_mm=max(abs(x1_vrths))*1000;
failure_boundary_mm=20.0;
stop_time_s=time(end);
parameters=[bw_linear_fraction bw_delta_eta bw_delta_beta bw_delta_gamma];
output_file=fullfile(repo_root,'bouc-wen','output','controller_a_bouc_wen_case_ii_retuned.mat');
save(output_file,'time','x1_vrths','peak_abs_displacement_mm', ...
    'failure_boundary_mm','stop_time_s','parameters','fs', ...
    'bw_k_factor','bw_restoring_force','indicator','bw_beta');
fprintf('Retuned Case II reached %.6f mm at %.6f s.\n',peak_abs_displacement_mm,stop_time_s);
fprintf('Saved %s\n',output_file);

function delete_connected_line(port_handle)
line_handle=get_param(port_handle,'Line');
if line_handle~=-1, delete_line(line_handle); end
end

function values=extract_signal(sim_out,name,target_time,fallback)
try
    signal=sim_out.get(name);
    if isa(signal,'timeseries')
        values=interp1(signal.Time(:),squeeze(signal.Data),target_time,'previous','extrap');
    elseif isstruct(signal) && isfield(signal,'time')
        values=interp1(signal.time(:),squeeze(signal.signals.values),target_time,'previous','extrap');
    else
        values=squeeze(signal);
        if numel(values)~=numel(target_time), error('Signal has no matching time base.'); end
        values=values(:);
    end
catch
    values=fallback*ones(size(target_time));
end
end
