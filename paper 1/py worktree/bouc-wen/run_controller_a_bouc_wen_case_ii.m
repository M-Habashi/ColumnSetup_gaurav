%% Controller-A-held vRTHS with the calibrated degrading Bouc-Wen specimen
% Builds a copy of vRTHS_2024, replaces the linear time-varying physical
% specimen with the calibrated continuous-state Bouc-Wen law, bypasses the
% A-to-B blend, and exports the resulting first-floor displacement.

clearvars;
close all;
clc;

repo_root = fileparts(fileparts(mfilename('fullpath')));
cd(repo_root);

Building_c = 1;
plot_on = 'n';
modified = 1;
consider_damage = 0;  % Bouc-Wen degradation replaces the manual alpha law.
b_th = 0.13;
num_add = 0;
enable_indicator_plot = 0;
test_name = 'bouc_wen_controller_a_held';
real_time = 'n';
fs = 4096;
dt_rths = 1/fs;
ii = 1;

F1_input_file;
F1_Modifications;
F2_controller;

source_model = 'vRTHS_2024';
model_name = 'vRTHS_bouc_wen_case_ii';
generated_model = fullfile(repo_root, 'bouc-wen', [model_name '.slx']);
output_file = fullfile(repo_root, 'bouc-wen', 'output', ...
    'controller_a_bouc_wen_case_ii.mat');

if bdIsLoaded(model_name)
    close_system(model_name, 0);
end
load_system(source_model);
save_system(source_model, generated_model);
load_system(model_name);

%% Hold Controller A for the complete record.
control_path = [model_name '/Control'];
controller_a = get_param([control_path '/Transfer Fcn'], 'PortHandles');
controller_b = get_param([control_path '/Transfer Fcn1'], 'PortHandles');
controller_switch = get_param([control_path '/Switch'], 'PortHandles');
delete_connected_line(controller_switch.Inport(3));
delete_block([control_path '/Blend']);
delete_connected_line(controller_a.Outport(1));
delete_connected_line(controller_b.Outport(1));
add_line(control_path, controller_a.Outport(1), controller_switch.Inport(3), ...
    'autorouting', 'on');

%% Replace the physical specimen by a nonlinear continuous-state plant.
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
z_path = [plant_path '/Bouc Wen z'];
energy_path = [plant_path '/Bouc Wen energy'];
law_path = [plant_path '/Bouc Wen law'];

add_block('simulink/Math Operations/Sum', sum_path, ...
    'Inputs', '+--', 'Position', [500 610 525 670]);
add_block('simulink/Math Operations/Gain', mass_path, ...
    'Gain', '1/m_e', 'Position', [560 620 625 660]);
add_block('simulink/Math Operations/Gain', damping_path, ...
    'Gain', 'c_e', 'Position', [350 690 425 730]);
add_block('simulink/Continuous/Integrator', velocity_path, ...
    'InitialCondition', '0', 'Position', [660 620 690 650]);
add_block('simulink/Continuous/Integrator', displacement_path, ...
    'InitialCondition', '0', 'Position', [735 620 765 650]);
add_block('simulink/Continuous/Integrator', z_path, ...
    'InitialCondition', '0', 'Position', [735 760 765 790]);
add_block('simulink/Continuous/Integrator', energy_path, ...
    'InitialCondition', '0', 'Position', [735 820 765 850]);
add_block('simulink/User-Defined Functions/MATLAB Function', law_path, ...
    'Position', [870 700 1060 850]);

chart = find(sfroot, '-isa', 'Stateflow.EMChart', 'Path', law_path);
chart.Script = sprintf([ ...
    'function [z_dot, energy_dot, restoring_force] = bw_law(displacement, velocity, z, energy)\n' ...
    '%% Calibrated degrading Bouc-Wen law; displacement is m, z is mm.\n' ...
    'k0 = 1.190; %% kN/mm = MN/m\n' ...
    'linear_fraction = 0.614;\n' ...
    'beta0 = 0.50;\n' ...
    'gamma0 = 0.30;\n' ...
    'n = 2.0;\n' ...
    'delta_beta = 0.05;\n' ...
    'delta_gamma = 0.05;\n' ...
    'delta_eta = 0.00914314;\n' ...
    'd_mm = displacement * 1000.0;\n' ...
    'v_mm = velocity * 1000.0;\n' ...
    'nu_beta = 1.0 + delta_beta * energy;\n' ...
    'nu_gamma = 1.0 + delta_gamma * energy;\n' ...
    'eta = max(1.0, 1.0 + delta_eta * energy);\n' ...
    'direction = sign(v_mm * z);\n' ...
    'shape = 1.0 - (nu_gamma * gamma0 + nu_beta * beta0 * direction) * abs(z)^n;\n' ...
    'z_dot = (v_mm / eta) * shape;\n' ...
    'energy_dot = abs(z * v_mm);\n' ...
    'restoring_force = 1000.0 * k0 * (linear_fraction * d_mm + (1.0-linear_fraction) * z);\n' ...
    'end\n']);

set_param(model_name, 'SimulationCommand', 'update');

sum_block = get_param(sum_path, 'PortHandles');
mass_block = get_param(mass_path, 'PortHandles');
damping_block = get_param(damping_path, 'PortHandles');
velocity_block = get_param(velocity_path, 'PortHandles');
displacement_block = get_param(displacement_path, 'PortHandles');
z_block = get_param(z_path, 'PortHandles');
energy_block = get_param(energy_path, 'PortHandles');
law_block = get_param(law_path, 'PortHandles');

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
add_line(plant_path, velocity_block.Outport(1), law_block.Inport(2), 'autorouting', 'on');
add_line(plant_path, z_block.Outport(1), law_block.Inport(3), 'autorouting', 'on');
add_line(plant_path, energy_block.Outport(1), law_block.Inport(4), 'autorouting', 'on');
add_line(plant_path, law_block.Outport(1), z_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, law_block.Outport(2), energy_block.Inport(1), 'autorouting', 'on');
add_line(plant_path, law_block.Outport(3), sum_block.Inport(3), 'autorouting', 'on');

save_system(model_name);
set_param(model_name, 'SolverType', 'Fixed-step', 'Solver', 'ode4', ...
    'StopTime', 'tend', 'FixedStep', 'dt_rths', 'SimulationMode', 'normal');

sim_out = sim(model_name);
if isa(sim_out, 'Simulink.SimulationOutput')
    time = sim_out.t(:);
    x1_vrths = sim_out.X_m.Data(:,1);
else
    % This legacy model writes its logged signals directly to the workspace.
    time = t(:);
    x1_vrths = X_m.Data(:,1);
end
peak_abs_displacement_mm = max(abs(x1_vrths)) * 1000.0;
simulation_rate_hz = fs;
controller = 'A held';
specimen = 'calibrated degrading Bouc-Wen';
save(output_file, 'time', 'x1_vrths', 'peak_abs_displacement_mm', ...
    'simulation_rate_hz', 'controller', 'specimen');

fprintf('Bouc-Wen Controller-A-held peak |x1| = %.6g mm\n', ...
    peak_abs_displacement_mm);
fprintf('Saved %s\n', output_file);

function delete_connected_line(port_handle)
line_handle = get_param(port_handle, 'Line');
if line_handle ~= -1
    delete_line(line_handle);
end
end
