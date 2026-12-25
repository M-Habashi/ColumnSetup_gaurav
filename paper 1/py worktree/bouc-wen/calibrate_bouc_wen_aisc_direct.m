%% Direct-displacement AISC 341 calibration of the Bouc-Wen law
% The prescribed displacement is the specimen displacement. This script has
% no actuator, controller, structural plant, earthquake input, or NCF logic.

clearvars;
close all;
clc;

script_dir = fileparts(mfilename('fullpath'));
output_dir = fullfile(script_dir, 'output');
if ~exist(output_dir, 'dir'), mkdir(output_dir); end

native_rate_hz = 4096;
refined_rate_hz = 2*native_rate_hz;
parameter_names = {'alpha','delta_eta','delta_beta','delta_gamma','beta','gamma','n'};
calibration_scope = 'direct_aisc_displacement';
data_policy = ['Prescribed AISC displacement equals true specimen displacement; ' ...
    'the accepted direct model is standard non-degrading Bouc-Wen with all ' ...
    'three degradation coefficients exactly zero and alpha = 0.001, matching ' ...
    'the nominal E/1000 plateau-slope ratio in EN 1993-1-5:2006 informative Annex C.6(2); ' ...
    'no controller, actuator, plant dynamics, earthquake input, or NCF is used.'];

% Verify the retained Kuo-like shape with degradation removed exactly.
% Columns: [alpha delta_eta delta_beta delta_gamma beta gamma n].
candidates = [ ...
    0.0010 0.0 0.0 0.0 0.129055507692 0.038716652308 8];

kuo_gate = struct( ...
    'maximum_plateau_slope_ratio', 0.01, ...
    'minimum_transition_width_fraction', 0.03, ...
    'maximum_transition_width_fraction', 0.06, ...
    'maximum_diagonal_fraction', 0.02, ...
    'minimum_flat_fraction', 0.93, ...
    'maximum_symmetry_error', 0.01, ...
    'minimum_within_stage_retention', 0.98, ...
    'maximum_half_step_force_difference_fraction', 0.001);
visual_target = struct('plateau_slope_ratio',0.001, ...
    'transition_width_fraction',0.045,'diagonal_fraction',0.01, ...
    'flat_fraction',0.95, ...
    'symmetry_error',0.0,'within_stage_retention',0.99);

candidate_results = repmat(empty_result(), size(candidates,1), 1);
best_index = 0;
best_score = inf;

for candidate_index = 1:size(candidates,1)
    parameters = candidates(candidate_index,:);
    [d, f, positive_peaks, last_cycle_start, physical] = ...
        simulate_protocol(parameters, native_rate_hz);
    [d_refined, f_refined, ~, ~, physical_refined] = ...
        simulate_protocol(parameters, refined_rate_hz);
    shared_refined_force = f_refined(1:2:end);
    assert(numel(shared_refined_force) == numel(f), ...
        'Native and refined force histories do not share the same samples.');
    convergence = max(abs(shared_refined_force-f)) / max(abs(f_refined));

    shape = evaluate_shape(d, f, positive_peaks, last_cycle_start);
    shape.half_step_force_difference_fraction = convergence;
    shape.minimum_beta_gamma_margin = min(physical.minimum_margin, ...
        physical_refined.minimum_margin);
    shape.minimum_beta_to_abs_gamma_ratio = min(physical.minimum_ratio, ...
        physical_refined.minimum_ratio);
    shape.physically_admissible = physical.admissible && physical_refined.admissible;
    shape.pass = passes_gate(shape, kuo_gate);
    score = morphology_score(shape, visual_target);

    candidate_results(candidate_index).parameters = parameters;
    candidate_results(candidate_index).metrics = shape;
    candidate_results(candidate_index).visual_score = score;
    candidate_results(candidate_index).pass = shape.pass;

    fprintf(['Candidate %d: plateau slope=%.6f, transition=%.6f, ' ...
        'diagonal=%.6f, flat=%.6f, symmetry=%.6f, retention=%.6f, ' ...
        'half-step=%.6f%%, pass=%d\n'], ...
        candidate_index, shape.plateau_slope_ratio, ...
        shape.transition_width_fraction, shape.diagonal_fraction, ...
        shape.flat_fraction, ...
        shape.symmetry_error, shape.within_stage_retention, ...
        100*shape.half_step_force_difference_fraction, shape.pass);

    if shape.pass && score < best_score
        best_index = candidate_index;
        best_score = score;
    end
end

assert(best_index > 0, ...
    'No direct-displacement candidate passed the Kuo morphology gate.');
direct_parameters = candidates(best_index,:);
kuo_shape_final = candidate_results(best_index).metrics;
direct_final_pass = candidate_results(best_index).pass;
selected_visual_score = candidate_results(best_index).visual_score;
assert(all(direct_parameters(2:4) == 0), ...
    'Direct cyclic set B must remain exactly non-degrading.');
assert(direct_parameters(1) == 0.001, ...
    'Direct cyclic set B must retain the E/1000 alpha = 0.001 plateau ratio.');

output_file = fullfile(output_dir, 'bouc_wen_aisc_direct_calibration.mat');
save(output_file, 'calibration_scope', 'data_policy', 'parameter_names', ...
    'direct_parameters', 'direct_final_pass', 'native_rate_hz', ...
    'refined_rate_hz', 'candidates', 'candidate_results', 'best_index', ...
    'selected_visual_score', 'visual_target', 'kuo_gate', 'kuo_shape_final');

fprintf('\nSelected direct cyclic set B: [%s ]\n', ...
    sprintf(' %.12g',direct_parameters));
fprintf('Saved %s\n', output_file);


function result = empty_result()
result = struct('parameters',nan(1,7),'metrics',struct(), ...
    'visual_score',inf,'pass',false);
end


function [displacement_mm, force_kn, positive_peaks, last_cycle_start, physical] = ...
        simulate_protocol(parameters, sample_rate_hz)
drift_levels_rad = [0.00375 0.005 0.0075 0.010 0.015 0.020 0.030 0.040];
cycles_per_level = [6 6 6 4 2 2 2 2];
specimen_height_mm = 641.35;
cycle_period_s = 6.0;
quarter_samples = round(sample_rate_hz*cycle_period_s/4);
total_samples = sum(cycles_per_level)*4*quarter_samples+1;
displacement_mm = zeros(total_samples,1);
positive_peaks = cell(numel(drift_levels_rad),1);
cursor = 1;
last_cycle_start = 1;

for level = 1:numel(drift_levels_rad)
    amplitude = specimen_height_mm*drift_levels_rad(level);
    for cycle = 1:cycles_per_level(level)
        if level == numel(drift_levels_rad) && cycle == cycles_per_level(level)
            last_cycle_start = cursor;
        end
        targets = [amplitude 0 -amplitude 0];
        for target_index = 1:numel(targets)
            segment = linspace(displacement_mm(cursor),targets(target_index), ...
                quarter_samples+1)';
            next_indices = (cursor+1):(cursor+quarter_samples);
            displacement_mm(next_indices) = segment(2:end);
            cursor = cursor+quarter_samples;
            if target_index == 1
                positive_peaks{level}(end+1,1) = cursor;
            end
        end
    end
end

alpha = parameters(1);
delta_eta = parameters(2);
delta_beta = parameters(3);
delta_gamma = parameters(4);
beta = parameters(5);
gamma = parameters(6);
n = parameters(7);
k0_kn_per_mm = 1.190;
force_kn = zeros(size(displacement_mm));
z = 0.0;
energy = 0.0;
minimum_margin = inf;
minimum_ratio = inf;
admissible = true;

for sample = 2:numel(displacement_mm)
    dx = displacement_mm(sample)-displacement_mm(sample-1);
    nu_beta = 1+delta_beta*energy;
    nu_gamma = 1+delta_gamma*energy;
    eta = max(1,1+delta_eta*energy);
    beta_effective = nu_beta*beta;
    gamma_effective = nu_gamma*gamma;
    margin = beta_effective-abs(gamma_effective);
    ratio = beta_effective/max(abs(gamma_effective),eps);
    minimum_margin = min(minimum_margin,margin);
    minimum_ratio = min(minimum_ratio,ratio);
    admissible = admissible && all(isfinite([nu_beta nu_gamma eta])) && ...
        nu_beta > 0 && nu_gamma > 0 && eta > 0 && margin > 0;
    z_new = z+(dx-nu_beta*beta*abs(dx)*z*abs(z)^(n-1) ...
        -nu_gamma*gamma*dx*abs(z)^n)/eta;
    energy = max(0,energy+0.5*(z+z_new)*dx);
    z = z_new;
    force_kn(sample) = k0_kn_per_mm*(alpha*displacement_mm(sample)+(1-alpha)*z);
end
physical = struct('admissible',admissible,'minimum_margin',minimum_margin, ...
    'minimum_ratio',minimum_ratio);
end


function shape = evaluate_shape(displacement_mm, force_kn, positive_peaks, last_cycle_start)
k0_kn_per_mm = 1.190;
cycle_d = displacement_mm(last_cycle_start:end);
cycle_f = force_kn(last_cycle_start:end);
peak_force = max(abs(cycle_f));
zero_indices = abs(cycle_d) <= 1e-12;
zero_intercept_ratio = mean(abs(cycle_f(zero_indices)))/peak_force;
normalized_loop_area = abs(trapz(cycle_d,cycle_f)) / ...
    (4*max(abs(cycle_d))*peak_force);
delta_d = diff(cycle_d);
midpoint_force = 0.5*(cycle_f(1:end-1)+cycle_f(2:end));
valid_increment = delta_d ~= 0;
tangent_ratio = abs(diff(cycle_f)./delta_d)/k0_kn_per_mm;
valid_increment = valid_increment & isfinite(tangent_ratio);
tangent_ratio = tangent_ratio(valid_increment);
midpoint_force = midpoint_force(valid_increment);
plateau_tangent = tangent_ratio(abs(midpoint_force) >= 0.85*peak_force);
assert(~isempty(plateau_tangent), ...
    'The final cycle has no increments on the force plateau.');
plateau_slope_ratio = percentile_linear(plateau_tangent,90);
diagonal_fraction = mean(tangent_ratio > 0.05 & tangent_ratio < 0.50);
flat_fraction = mean(tangent_ratio <= 0.05);

quarter = (numel(cycle_f)-1)/4;
assert(quarter == round(quarter), ...
    'The final cycle does not contain four equal displacement legs.');
transition_widths = nan(2,1);
legs = [1 3];
signs = [-1 1];
amplitude = max(abs(cycle_d));
for transition_index = 1:2
    indices = (legs(transition_index)*quarter+1):((legs(transition_index)+1)*quarter+1);
    oriented_force = signs(transition_index)*cycle_f(indices)/peak_force;
    leg_displacement = cycle_d(indices);
    lower_index = find(oriented_force >= -0.8,1,'first');
    if ~isempty(lower_index)
        upper_relative = find(oriented_force(lower_index:end) >= 0.8,1,'first');
    else
        upper_relative = [];
    end
    assert(~isempty(lower_index) && ~isempty(upper_relative), ...
        'A final-cycle reversal leg does not cross both force thresholds.');
    upper_index = lower_index-1+upper_relative;
    transition_widths(transition_index) = abs(leg_displacement(upper_index)- ...
        leg_displacement(lower_index))/(2*amplitude);
end
transition_width_fraction = mean(transition_widths);
half = (numel(cycle_f)-1)/2;
first_half = cycle_f(1:(half+1));
second_half = cycle_f((half+1):end);
symmetry_error = sqrt(mean((first_half+second_half).^2))/peak_force;
retention = inf;
for level = 1:numel(positive_peaks)
    indices = positive_peaks{level};
    level_retention = abs(force_kn(indices(end)))/max(abs(force_kn(indices(1))),eps);
    retention = min(retention,level_retention);
end
shape = struct('zero_intercept_ratio',zero_intercept_ratio, ...
    'normalized_loop_area',normalized_loop_area, ...
    'plateau_slope_ratio',plateau_slope_ratio, ...
    'transition_width_fraction',transition_width_fraction, ...
    'diagonal_fraction',diagonal_fraction,'flat_fraction',flat_fraction, ...
    'symmetry_error',symmetry_error, ...
    'within_stage_retention',retention,'peak_force_kn',peak_force, ...
    'last_cycle_work_kn_mm',abs(trapz(cycle_d,cycle_f)));
end


function value = percentile_linear(values,percent)
values = sort(values(:));
position = 1+(numel(values)-1)*percent/100;
lower = floor(position);
upper = ceil(position);
if lower == upper
    value = values(lower);
else
    weight = position-lower;
    value = values(lower)*(1-weight)+values(upper)*weight;
end
end


function pass = passes_gate(shape, gate)
pass = shape.plateau_slope_ratio <= gate.maximum_plateau_slope_ratio && ...
    shape.transition_width_fraction >= gate.minimum_transition_width_fraction && ...
    shape.transition_width_fraction <= gate.maximum_transition_width_fraction && ...
    shape.diagonal_fraction <= gate.maximum_diagonal_fraction && ...
    shape.flat_fraction >= gate.minimum_flat_fraction && ...
    shape.symmetry_error <= gate.maximum_symmetry_error && ...
    shape.within_stage_retention >= gate.minimum_within_stage_retention && ...
    shape.half_step_force_difference_fraction <= ...
        gate.maximum_half_step_force_difference_fraction && ...
    shape.physically_admissible;
end


function score = morphology_score(shape, target)
score = ((shape.plateau_slope_ratio-target.plateau_slope_ratio)/0.005)^2 + ...
    ((shape.transition_width_fraction-target.transition_width_fraction)/0.015)^2 + ...
    ((shape.diagonal_fraction-target.diagonal_fraction)/0.01)^2 + ...
    ((shape.flat_fraction-target.flat_fraction)/0.05)^2 + ...
    (shape.symmetry_error/0.01)^2 + ...
    ((shape.within_stage_retention-target.within_stage_retention)/0.05)^2;
end
