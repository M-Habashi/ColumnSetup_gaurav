%% Export plain numeric inputs for the Python manual-degradation reproduction
clearvars;

script_dir = fileparts(mfilename('fullpath'));
repo_root = fileparts(script_dir);
addpath(fullfile(repo_root, 'helper'));

case_i = load(fullfile(repo_root, 'Results', 'Case I_Nom_.mat'));
case_ii = load(fullfile(repo_root, 'Results', 'Case II_Nom_.mat'));
case_iii = load(fullfile(repo_root, 'Results', 'Case III_Nom_.mat'));

time_s = double(case_i.Num_resp.Time(:));
numerical_command_m = double(case_i.Num_resp.Data(:, 1));
reference_displacement_m = double(case_i.Ref_Resp(:, 1));
archived_alpha = double(case_ii.alpha.Data(:));
archived_case_ii_displacement_m = double(case_ii.X_m.Data(:));
archived_case_iii_displacement_m = double(case_iii.X_m.Data(:));

assert(numel(time_s) == numel(numerical_command_m));
assert(numel(time_s) == numel(archived_alpha));

mass_kg = 37.8690;
initial_stiffness_n_per_m = 1190000;
damping_ratio = 0.01;
initial_damping_n_s_per_m = 2 * damping_ratio * ...
    sqrt(initial_stiffness_n_per_m * mass_kg);

nominal_plant = inner_open_loop2_with_params( ...
    mass_kg, initial_damping_n_s_per_m, initial_stiffness_n_per_m);
inner_closed_loop = feedback(nominal_plant, 1);
options = pidtuneOptions('PhaseMargin', 60);
controller_a = pidtune(inner_closed_loop, 'PI', 80, options);
controller_a_kp = double(controller_a.Kp);
controller_a_ki = double(controller_a.Ki);

actuator_a1 = 2.1283e13;
actuator_a2 = 4.2297e6;
actuator_a3 = 3.3;
servo_b1 = 425;
servo_b2 = 9.9976e4;
sample_rate_hz = 1 / median(diff(time_s));
prescribed_instability_alpha = 0.23;

output_file = fullfile(script_dir, 'manual_case_reference.mat');
save(output_file, 'time_s', 'numerical_command_m', ...
    'reference_displacement_m', 'archived_alpha', ...
    'archived_case_ii_displacement_m', ...
    'archived_case_iii_displacement_m', 'mass_kg', ...
    'initial_stiffness_n_per_m', 'damping_ratio', ...
    'initial_damping_n_s_per_m', 'controller_a_kp', ...
    'controller_a_ki', 'actuator_a1', 'actuator_a2', ...
    'actuator_a3', 'servo_b1', 'servo_b2', 'sample_rate_hz', ...
    'prescribed_instability_alpha');

fprintf('Controller A: Kp = %.15g, Ki = %.15g\n', ...
    controller_a_kp, controller_a_ki);
fprintf('Saved %s\n', output_file);
