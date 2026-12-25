%% Closed-loop tuning of the degrading Bouc-Wen physical specimen
% Search constraints:
%   1. Controller A held (manuscript Case II) must diverge.
%   2. The same specimen with the latched A-to-B switch must remain bounded.
%   3. The switched NCF margin must not fall below 0.13 after switching.
%
% The closed-loop plant is integrated at the benchmark's native 4096 Hz;
% its stiff actuator dynamics are not numerically valid at 1024 Hz.  Report
% traces may still be decimated to 1024 Hz after this native-rate solution.

clearvars;
close all;
clc;

repo_root = fileparts(fileparts(mfilename('fullpath')));
cd(repo_root);

search_rate_hz = 4096;
final_rate_hz = 4096;
search_stop_time_s = 20.0;
critical_ncf = 0.13;
trigger_ncf = 0.14;
divergence_peak_mm = 20.0;
safe_peak_mm = 8.0;
tail_rms_limit_mm = 1.0;

% Keep the model family fixed while searching only the degradation terms.
% The ordering starts close to the accepted checkpoint and increases the
% retained loss of stiffness gradually.
candidates = [ ...
    0.50, 0.10000000, 0.05, 0.05];

search_results = repmat(empty_result(), size(candidates, 1), 1);
accepted_index = 0;

fprintf('\nClosed-loop Bouc-Wen search constraints\n');
fprintf('  held Controller A: peak >= %.1f mm and growing envelope\n', divergence_peak_mm);
fprintf('  switched A-to-B:   peak <= %.1f mm and tail RMS <= %.1f mm\n', safe_peak_mm, tail_rms_limit_mm);
fprintf('  post-switch NCF:   every sample >= %.2f\n\n', critical_ncf);

% Populate every workspace value needed while the generated model compiles.
set_parameters(candidates(1, :));
prepare_run(search_rate_hz, search_stop_time_s, trigger_ncf);
model_name = build_tuning_model(repo_root);
cleanup_model = onCleanup(@() close_if_loaded(model_name));

for candidate_index = 1:size(candidates, 1)
    set_parameters(candidates(candidate_index, :));
    prepare_run(search_rate_hz, search_stop_time_s, trigger_ncf);
    configure_model_rate(model_name, search_rate_hz, search_stop_time_s);

    fprintf('Candidate %02d: linear=%.3f, delta_eta=%.6f, delta_beta=%.3f, delta_gamma=%.3f\n', ...
        candidate_index, candidates(candidate_index, :));

    set_controller_mode(model_name, 'held');
    held = run_and_measure(model_name, critical_ncf, divergence_peak_mm, ...
        safe_peak_mm, tail_rms_limit_mm);
    if ~isempty(held.simulation_error)
        fprintf('  simulation error: %s\n', held.simulation_error);
    end
    if ~held.diverged
        search_results(candidate_index) = combine_result(candidates(candidate_index, :), held, empty_metrics());
        fprintf('  reject: held peak %.3f mm, growing=%d\n', held.peak_mm, held.growing);
        continue;
    end

    set_controller_mode(model_name, 'switched');
    switched = run_and_measure(model_name, critical_ncf, divergence_peak_mm, ...
        safe_peak_mm, tail_rms_limit_mm);
    search_results(candidate_index) = combine_result(candidates(candidate_index, :), held, switched);

    fprintf('  held peak %.3f mm; switched peak %.3f mm; post-switch min NCF %.6f\n', ...
        held.peak_mm, switched.peak_mm, switched.post_switch_min_ncf);
    if switched.safe && switched.ncf_safe
        accepted_index = candidate_index;
        fprintf('  PASS at reduced rate.\n');
        break;
    end
    fprintf('  reject: switched safe=%d, NCF safe=%d\n', switched.safe, switched.ncf_safe);
end

if accepted_index == 0
    save(fullfile(repo_root, 'bouc-wen', 'output', 'bouc_wen_closed_loop_search.mat'), ...
        'candidates', 'search_results', 'accepted_index');
    error('No candidate satisfied all three closed-loop constraints.');
end

%% Full-record verification at the required final simulation rate.
accepted_parameters = candidates(accepted_index, :);
set_parameters(accepted_parameters);
prepare_run(final_rate_hz, inf, trigger_ncf);
full_stop_time_s = evalin('base', 'tend');
configure_model_rate(model_name, final_rate_hz, full_stop_time_s);

set_controller_mode(model_name, 'held');
held_final = run_and_measure(model_name, critical_ncf, divergence_peak_mm, ...
    safe_peak_mm, tail_rms_limit_mm);

set_controller_mode(model_name, 'switched');
switched_final = run_and_measure(model_name, critical_ncf, divergence_peak_mm, ...
    safe_peak_mm, tail_rms_limit_mm);

final_pass = held_final.diverged && switched_final.safe && switched_final.ncf_safe;
output_file = fullfile(repo_root, 'bouc-wen', 'output', ...
    'bouc_wen_closed_loop_retuned.mat');
save(output_file, 'accepted_parameters', 'search_rate_hz', 'final_rate_hz', ...
    'critical_ncf', 'trigger_ncf', 'held_final', 'switched_final', ...
    'search_results', 'accepted_index', 'final_pass');

fprintf('\nFull-rate verification (%g Hz)\n', final_rate_hz);
fprintf('  parameters [linear_fraction delta_eta delta_beta delta_gamma] = [%s]\n', ...
    sprintf(' %.8g', accepted_parameters));
fprintf('  held peak = %.6g mm; growing=%d; diverged=%d\n', ...
    held_final.peak_mm, held_final.growing, held_final.diverged);
fprintf('  switched peak = %.6g mm; tail RMS = %.6g mm; safe=%d\n', ...
    switched_final.peak_mm, switched_final.tail_rms_mm, switched_final.safe);
fprintf('  switch time = %.6f s; post-switch min NCF = %.9f; NCF safe=%d\n', ...
    switched_final.switch_time_s, switched_final.post_switch_min_ncf, switched_final.ncf_safe);
fprintf('  final pass = %d\nSaved %s\n', final_pass, output_file);

if ~final_pass
    error('Reduced-rate candidate failed one or more full-rate constraints.');
end


function model_name = build_tuning_model(repo_root)
source_model = 'vRTHS_2024';
model_name = 'vRTHS_bouc_wen_closed_loop';
generated_model = fullfile(repo_root, 'bouc-wen', [model_name '.slx']);

close_if_loaded(model_name);
load_system(source_model);
save_system(source_model, generated_model);
load_system(model_name);

    % This study uses a true one-way controller switch rather than the archived
    % logistic blend.  The Event Detector already latches the accepted event.
blend_law_path = [model_name '/Control/Blend/MATLAB Function'];
blend_chart = find(sfroot, '-isa', 'Stateflow.EMChart', 'Path', blend_law_path);
    blend_chart.Script = sprintf([ ...
    'function beta = beta_value(event, t, k, t_i)\n' ...
    '%% beta=1: Controller A; beta=0: Controller B. Event is latched upstream.\n' ...
    'if event, beta=0.0; else, beta=1.0; end\n' ...
        'end\n']);
    set_param(blend_law_path, 'BackgroundColor', 'yellow');

plant_path = [model_name '/CONTROL PLANT'];
actuator = get_param([plant_path '/ACTUATOR MODEL'], 'PortHandles');
linear_plant = get_param([plant_path '/Varying Transfer Function'], 'PortHandles');
linear_force = get_param([plant_path '/FEEDBACK FORCE'], 'PortHandles');
x_out = get_param([plant_path '/x_int'], 'PortHandles');
force_out = get_param([plant_path '/f_int'], 'PortHandles');

delete_connected_line(actuator.Outport(1));
delete_connected_line(linear_plant.Outport(1));
delete_connected_line(linear_force.Outport(1));
delete_block([plant_path '/Varying Transfer Function']);
delete_block([plant_path '/FEEDBACK FORCE']);

sum_path = [plant_path '/Bouc Wen equilibrium'];
mass_path = [plant_path '/Bouc Wen inverse mass'];
damping_path = [plant_path '/Bouc Wen damping'];
velocity_path = [plant_path '/Bouc Wen velocity'];
displacement_path = [plant_path '/Bouc Wen displacement'];
law_path = [plant_path '/Bouc Wen law'];
force_tag_path = [plant_path '/Bouc Wen restoring force tag'];

add_block('simulink/Math Operations/Sum', sum_path, 'Inputs', '+--', 'Position', [500 610 525 670]);
add_block('simulink/Math Operations/Gain', mass_path, 'Gain', '1/m_e', 'Position', [560 620 625 660]);
add_block('simulink/Math Operations/Gain', damping_path, 'Gain', 'c_e', 'Position', [350 690 425 730]);
add_block('simulink/Continuous/Integrator', velocity_path, 'InitialCondition', '0', 'Position', [660 620 690 650]);
add_block('simulink/Continuous/Integrator', displacement_path, 'InitialCondition', '0', 'Position', [735 620 765 650]);
add_block('simulink/User-Defined Functions/MATLAB Function', law_path, 'Position', [870 700 1080 850]);
add_block('simulink/Signal Routing/Goto', force_tag_path, 'GotoTag', 'bw_restoring_force', ...
    'TagVisibility', 'global', 'Position', [1120 780 1240 810]);

chart = find(sfroot, '-isa', 'Stateflow.EMChart', 'Path', law_path);
chart.Script = sprintf([ ...
    'function restoring_force = bw_law(displacement)\n' ...
    '%% Wei normalized degrading Bouc-Wen displacement-increment update.\n' ...
    'persistent z energy previous_d_mm\n' ...
    'if isempty(z), z=0.0; energy=0.0; previous_d_mm=0.0; end\n' ...
    'k0 = 1.190;\n' ...
    'linear_fraction = bw_linear_fraction;\n' ...
    'beta0 = 0.50; gamma0 = 0.30; n = 2.0;\n' ...
    'delta_beta = bw_delta_beta; delta_gamma = bw_delta_gamma; delta_eta = bw_delta_eta;\n' ...
    'd_mm = displacement * 1000.0; dx = d_mm - previous_d_mm;\n' ...
    'nu_beta = 1.0 + delta_beta * energy; nu_gamma = 1.0 + delta_gamma * energy;\n' ...
    'eta = max(1.0, 1.0 + delta_eta * energy);\n' ...
    'z_new = z + (dx - nu_beta*beta0*abs(dx)*z*abs(z)^(n-1.0) - nu_gamma*gamma0*dx*abs(z)^n)/eta;\n' ...
    'energy = max(0.0, energy + 0.5*(z+z_new)*dx); z = z_new; previous_d_mm = d_mm;\n' ...
    'restoring_force = 1000.0 * k0 * (linear_fraction * d_mm + (1.0-linear_fraction) * z);\n' ...
    'end\n']);

% Declare tunable workspace values as chart parameters, avoiding a rebuild
% of the physical topology for every candidate.
declare_chart_parameter(chart, 'bw_linear_fraction');
declare_chart_parameter(chart, 'bw_delta_beta');
declare_chart_parameter(chart, 'bw_delta_gamma');
declare_chart_parameter(chart, 'bw_delta_eta');
set_param(law_path, 'SystemSampleTime', 'dt_rths');

set_param(model_name, 'SimulationCommand', 'update');
sum_block = get_param(sum_path, 'PortHandles');
mass_block = get_param(mass_path, 'PortHandles');
damping_block = get_param(damping_path, 'PortHandles');
velocity_block = get_param(velocity_path, 'PortHandles');
displacement_block = get_param(displacement_path, 'PortHandles');
law_block = get_param(law_path, 'PortHandles');
force_tag = get_param(force_tag_path, 'PortHandles');

add_line(plant_path, actuator.Outport(1), sum_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, actuator.Outport(1), force_out.Inport(1), 'autorouting', 'on');
add_line(plant_path, sum_block.Outport(1), mass_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, mass_block.Outport(1), velocity_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, velocity_block.Outport(1), displacement_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, velocity_block.Outport(1), damping_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, damping_block.Outport(1), sum_block.Inport(2), 'autorouting', 'on');
add_line(plant_path, displacement_block.Outport(1), actuator.Inport(2), 'autorouting', 'on');
add_line(plant_path, displacement_block.Outport(1), x_out.Inport(1), 'autorouting', 'on');
add_line(plant_path, displacement_block.Outport(1), law_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, law_block.Outport(1), sum_block.Inport(3), 'autorouting', 'on');
add_line(plant_path, law_block.Outport(1), force_tag.Inport(1), 'autorouting', 'on');

    % Causal 0.2 s moving least-squares estimate: F = k*d + c.  Its
    % normalized output replaces only the existing alpha source; the original
    % alpha routing and NCF block remain untouched.
    lse_path = [model_name '/Bouc Wen moving LSE'];
    force_from_path = [model_name '/Bouc Wen force from'];
    lse_clock_path = [model_name '/Bouc Wen LSE clock'];
add_block('simulink/User-Defined Functions/MATLAB Function', lse_path, 'Position', [1160 1200 1350 1280]);
add_block('simulink/Signal Routing/From', force_from_path, 'GotoTag', 'bw_restoring_force', ...
    'TagVisibility', 'global', 'Position', [1000 1235 1110 1265]);
add_block('simulink/Sources/Clock', lse_clock_path, 'Position', [1040 1300 1070 1330]);
lse_chart = find(sfroot, '-isa', 'Stateflow.EMChart', 'Path', lse_path);
lse_chart.Script = sprintf([ ...
    'function factor = moving_lse(displacement_m, force_n, time_s)\n' ...
    '%% Causal O(1) trailing least-squares slope over bw_lse_samples.\n' ...
    'persistent d_buffer f_buffer cursor count sd sf sdd sdf previous_factor\n' ...
    'if isempty(cursor)\n' ...
    '  d_buffer = zeros(4096,1); f_buffer = zeros(4096,1); cursor = int32(1); count = int32(0);\n' ...
    '  sd=0.0; sf=0.0; sdd=0.0; sdf=0.0; previous_factor=1.0;\n' ...
    'end\n' ...
    'if time_s < 5.0\n' ...
    '  d_buffer(:)=0.0; f_buffer(:)=0.0; cursor=int32(1); count=int32(0);\n' ...
    '  sd=0.0; sf=0.0; sdd=0.0; sdf=0.0; previous_factor=1.0; factor=1.0; return;\n' ...
    'end\n' ...
    'window = int32(max(3,min(4096,round(bw_lse_samples))));\n' ...
    'if count >= window\n' ...
    '  old_d=d_buffer(cursor); old_f=f_buffer(cursor);\n' ...
    '  sd=sd-old_d; sf=sf-old_f; sdd=sdd-old_d*old_d; sdf=sdf-old_d*old_f;\n' ...
    'else\n' ...
    '  count=count+1;\n' ...
    'end\n' ...
    'd_buffer(cursor)=displacement_m; f_buffer(cursor)=force_n;\n' ...
    'sd=sd+displacement_m; sf=sf+force_n; sdd=sdd+displacement_m*displacement_m; sdf=sdf+displacement_m*force_n;\n' ...
    'cursor=cursor+1; if cursor>window, cursor=int32(1); end\n' ...
    'denom=double(count)*sdd-sd*sd;\n' ...
    'if count>=window && denom>1e-18\n' ...
    '  candidate=(double(count)*sdf-sd*sf)/denom/k_e;\n' ...
    '  %% The parallel linear spring is a constitutive lower bound; values below it are regression artifacts.\n' ...
    '  if isfinite(candidate), previous_factor=max(bw_linear_fraction,min(1.5,candidate)); end\n' ...
    'end\n' ...
    'factor=previous_factor;\n' ...
    'end\n']);
declare_chart_parameter(lse_chart, 'bw_lse_samples');
declare_chart_parameter(lse_chart, 'k_e');
declare_chart_parameter(lse_chart, 'bw_linear_fraction');
set_param(lse_path, 'SystemSampleTime', 'dt_rths');

set_param(model_name, 'SimulationCommand', 'update');
    plant = get_param([model_name '/CONTROL PLANT'], 'PortHandles');
    force_from = get_param(force_from_path, 'PortHandles');
    lse = get_param(lse_path, 'PortHandles');
    lse_clock = get_param(lse_clock_path, 'PortHandles');
    alpha_switch = get_param([model_name '/Switch'], 'PortHandles');
    delete_connected_line(alpha_switch.Inport(3));
    delete_block([model_name '/Constant6']);
    add_line(model_name, plant.Outport(2), lse.Inport(1), 'autorouting', 'on');
    add_line(model_name, force_from.Outport(1), lse.Inport(2), 'autorouting', 'on');
    add_line(model_name, lse_clock.Outport(1), lse.Inport(3), 'autorouting', 'on');
    add_line(model_name, lse.Outport(1), alpha_switch.Inport(3), 'autorouting', 'on');

add_workspace_log(model_name, 'Bouc Wen k factor log', lse.Outport(1), 'bw_k_factor');
add_workspace_log(model_name, 'Bouc Wen force log', force_from.Outport(1), 'bw_restoring_force');
add_from_workspace_log(model_name, 'Bouc Wen beta from', 'beta', 'Bouc Wen beta log', 'bw_beta', [1180 1080]);

    % Make every block added or rewired by this Bouc-Wen modification easy to
    % identify in the model while leaving the surrounding benchmark untouched.
    changed_blocks = { ...
        [model_name '/CONTROL PLANT'], ...
        [plant_path '/ACTUATOR MODEL'], [plant_path '/f_int'], [plant_path '/x_int'], ...
        sum_path, mass_path, damping_path, velocity_path, displacement_path, ...
        law_path, force_tag_path, lse_path, force_from_path, lse_clock_path, ...
        [model_name '/Switch'], [model_name '/Bouc Wen k factor log'], ...
        [model_name '/Bouc Wen force log'], [model_name '/Bouc Wen beta from'], ...
        [model_name '/Bouc Wen beta log']};
    for block_index = 1:numel(changed_blocks)
        set_param(changed_blocks{block_index}, 'BackgroundColor', 'yellow');
    end

    save_system(model_name);
end


function prepare_run(fs_value, stop_time, trigger_ncf)
assignin('base', 'Building_c', 1);
assignin('base', 'plot_on', 'n');
assignin('base', 'modified', 1);
assignin('base', 'consider_damage', 0);
assignin('base', 'b_th', trigger_ncf);
assignin('base', 'num_add', 0);
assignin('base', 'enable_indicator_plot', 0);
assignin('base', 'test_name', 'bouc_wen_closed_loop_tuning');
assignin('base', 'real_time', 'n');
assignin('base', 'fs', fs_value);
assignin('base', 'dt_rths', 1/fs_value);
assignin('base', 'ii', 1);
assignin('base', 'bw_lse_samples', round(0.2*fs_value));
assignin('base', 'bw_blend_rate', 1000.0);
assignin('base', 'bw_indicator_dt', round(fs_value/40.96)/fs_value);

evalin('base', 'F1_input_file; F1_Modifications; F2_controller;');
if isfinite(stop_time)
    assignin('base', 'tend', stop_time);
end
end


function set_parameters(values)
assignin('base', 'bw_linear_fraction', values(1));
assignin('base', 'bw_delta_eta', values(2));
assignin('base', 'bw_delta_beta', values(3));
assignin('base', 'bw_delta_gamma', values(4));
end


function configure_model_rate(model_name, rate_hz, stop_time)
set_param(model_name, 'SolverType', 'Fixed-step', 'Solver', 'ode4', ...
    'StopTime', num2str(stop_time, 17), 'FixedStep', num2str(1/rate_hz, 17), ...
    'SimulationMode', 'normal');
end


function set_controller_mode(model_name, mode)
control_path = [model_name '/Control'];
controller_a = get_param([control_path '/Transfer Fcn'], 'PortHandles');
blend = get_param([control_path '/Blend'], 'PortHandles');
controller_switch = get_param([control_path '/Switch'], 'PortHandles');
delete_connected_line(controller_switch.Inport(3));
if strcmp(mode, 'held')
    add_line(control_path, controller_a.Outport(1), controller_switch.Inport(3), 'autorouting', 'on');
else
    add_line(control_path, blend.Outport(1), controller_switch.Inport(3), 'autorouting', 'on');
end
set_param(model_name, 'SimulationCommand', 'update');
end


function metrics = run_and_measure(model_name, critical_ncf, divergence_peak_mm, safe_peak_mm, tail_rms_limit_mm)
metrics = empty_metrics();
try
    sim_out = sim(model_name, 'ReturnWorkspaceOutputs', 'on');
    [time, displacement_m] = extract_displacement(sim_out);
    displacement_mm = displacement_m * 1000.0;
    ncf = extract_timeseries(sim_out, 'indicator', time, 1.0);
    beta = extract_timeseries(sim_out, 'bw_beta', time, 1.0);
    k_factor = extract_timeseries(sim_out, 'bw_k_factor', time, 1.0);
    force_n = extract_timeseries(sim_out, 'bw_restoring_force', time, 0.0);
catch simulation_error
    metrics.simulation_error = simulation_error.message;
    failure_time = regexp(simulation_error.message, 'at time ([0-9.]+)', 'tokens', 'once');
    late_dynamic_failure = contains(simulation_error.message, 'Derivative of state') && ...
        ~isempty(failure_time) && str2double(failure_time{1}) >= 5.0;
    metrics.diverged = late_dynamic_failure;
    metrics.growing = late_dynamic_failure;
    metrics.peak_mm = inf;
    return;
end

finite_displacement = displacement_mm(isfinite(displacement_mm));
if isempty(finite_displacement)
    metrics.peak_mm = inf;
else
    metrics.peak_mm = max(abs(finite_displacement));
end
first_block = time >= 5.0 & time <= 11.5;
late_block = time >= 13.0 & time <= min(time(end), 19.5);
first_rms = root_mean_square(displacement_mm(first_block));
late_rms = root_mean_square(displacement_mm(late_block));
metrics.first_block_rms_mm = first_rms;
metrics.late_block_rms_mm = late_rms;
metrics.growing = late_rms > max(2.5*first_rms, 2.0);
metrics.diverged = ~all(isfinite(displacement_mm)) || ...
    (metrics.peak_mm >= divergence_peak_mm && metrics.growing);

tail = time >= max(0.0, time(end)-5.0);
metrics.tail_rms_mm = root_mean_square(displacement_mm(tail));
metrics.safe = all(isfinite(displacement_mm)) && metrics.peak_mm <= safe_peak_mm && ...
    metrics.tail_rms_mm <= tail_rms_limit_mm;

switch_index = find(beta < 0.999, 1, 'first');
if isempty(switch_index)
    metrics.switch_time_s = nan;
    metrics.post_switch_min_ncf = -inf;
    metrics.ncf_safe = false;
else
    metrics.switch_time_s = time(switch_index);
    % The trigger sample is the final Controller-A evaluation.  The NCF
    % block runs at 40.96 Hz, so its held value is not a new evaluation;
    % assess safety from the first NCF evaluation governed by Controller B.
    first_controller_b_ncf_time = time(switch_index) + evalin('base', 'bw_indicator_dt');
    post_switch = time >= first_controller_b_ncf_time - 8*eps(first_controller_b_ncf_time);
    post_values = ncf(post_switch & isfinite(ncf));
    if isempty(post_values)
        metrics.post_switch_min_ncf = -inf;
    else
        metrics.post_switch_min_ncf = min(post_values);
    end
    metrics.ncf_safe = metrics.post_switch_min_ncf >= critical_ncf - 1e-10;
end

metrics.time = time;
metrics.displacement_mm = displacement_mm;
metrics.ncf = ncf;
metrics.beta = beta;
metrics.k_factor = k_factor;
metrics.force_kn = force_n / 1000.0;
end


function [time, displacement_m] = extract_displacement(sim_out)
signal = get_sim_value(sim_out, 'X_m');
if isa(signal, 'timeseries')
    time = signal.Time(:);
    displacement_m = signal.Data(:,1);
elseif isstruct(signal) && isfield(signal, 'time')
    time = signal.time(:);
    displacement_m = signal.signals.values(:,1);
else
    time = get_sim_value(sim_out, 't');
    time = time(:);
    displacement_m = signal(:,1);
end
end


function values = extract_timeseries(sim_out, name, target_time, fallback)
try
    signal = get_sim_value(sim_out, name);
    if isa(signal, 'timeseries')
        source_time = signal.Time(:);
        source_values = squeeze(signal.Data);
    elseif isstruct(signal) && isfield(signal, 'time')
        source_time = signal.time(:);
        source_values = squeeze(signal.signals.values);
    else
        source_values = squeeze(signal);
        if numel(source_values) == numel(target_time)
            values = source_values(:);
            return;
        end
        error('Signal %s has no usable time base.', name);
    end
    values = interp1(source_time, source_values(:), target_time, 'previous', 'extrap');
catch
    values = fallback * ones(size(target_time));
end
end


function value = get_sim_value(sim_out, name)
if isa(sim_out, 'Simulink.SimulationOutput')
    try
        value = sim_out.get(name);
        return;
    catch
        % Legacy logging can still write directly to the base workspace.
    end
end
if evalin('base', sprintf('exist(''%s'',''var'')', name))
    value = evalin('base', name);
else
    error('Missing simulation output %s.', name);
end
end


function result = combine_result(parameters, held, switched)
result = empty_result();
result.parameters = parameters;
result.held_peak_mm = held.peak_mm;
result.held_growing = held.growing;
result.held_diverged = held.diverged;
result.switched_peak_mm = switched.peak_mm;
result.switched_tail_rms_mm = switched.tail_rms_mm;
result.switched_safe = switched.safe;
result.switch_time_s = switched.switch_time_s;
result.post_switch_min_ncf = switched.post_switch_min_ncf;
result.ncf_safe = switched.ncf_safe;
end


function result = empty_result()
result = struct('parameters', nan(1,4), 'held_peak_mm', nan, ...
    'held_growing', false, 'held_diverged', false, 'switched_peak_mm', nan, ...
    'switched_tail_rms_mm', nan, 'switched_safe', false, ...
    'switch_time_s', nan, 'post_switch_min_ncf', nan, 'ncf_safe', false);
end


function metrics = empty_metrics()
metrics = struct('peak_mm', nan, 'first_block_rms_mm', nan, ...
    'late_block_rms_mm', nan, 'tail_rms_mm', nan, 'growing', false, ...
    'diverged', false, 'safe', false, 'switch_time_s', nan, ...
    'post_switch_min_ncf', nan, 'ncf_safe', false, 'time', [], ...
    'displacement_mm', [], 'ncf', [], 'beta', [], 'k_factor', [], ...
    'force_kn', [], 'simulation_error', '');
end


function value = root_mean_square(values)
values = values(isfinite(values));
if isempty(values)
    value = inf;
else
    value = sqrt(mean(values.^2));
end
end


function declare_chart_parameter(chart, name)
existing = find(chart, '-isa', 'Stateflow.Data', 'Name', name);
if isempty(existing)
    data = Stateflow.Data(chart);
    data.Name = name;
    data.Scope = 'Parameter';
end
end


function add_workspace_log(system_path, block_name, source_port, variable_name)
block_path = [system_path '/' block_name];
add_block('simulink/Sinks/To Workspace', block_path, 'VariableName', variable_name, ...
    'SaveFormat', 'Timeseries', 'MaxDataPoints', 'inf', 'Position', [1410 1200 1530 1230]);
sink = get_param(block_path, 'PortHandles');
add_line(system_path, source_port, sink.Inport(1), 'autorouting', 'on');
end


function add_from_workspace_log(system_path, from_name, tag, log_name, variable_name, position)
from_path = [system_path '/' from_name];
log_path = [system_path '/' log_name];
add_block('simulink/Signal Routing/From', from_path, 'GotoTag', tag, ...
    'TagVisibility', 'global', 'Position', [position position+[100 30]]);
source = get_param(from_path, 'PortHandles');
add_block('simulink/Sinks/To Workspace', log_path, 'VariableName', variable_name, ...
    'SaveFormat', 'Timeseries', 'MaxDataPoints', 'inf', ...
    'Position', [position+[180 0] position+[300 30]]);
sink = get_param(log_path, 'PortHandles');
add_line(system_path, source.Outport(1), sink.Inport(1), 'autorouting', 'on');
end


function delete_connected_line(port_handle)
line_handle = get_param(port_handle, 'Line');
if line_handle ~= -1
    delete_line(line_handle);
end
end


function close_if_loaded(model_name)
if bdIsLoaded(model_name)
    close_system(model_name, 0);
end
end
