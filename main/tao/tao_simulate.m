function result = tao_simulate(folder, stiffness_scale, intensity_factor)
%TAO_SIMULATE Assemble the standalone VHS blocks and simulate with lsim.
% Units: t [s], ag [m/s^2], dd/dd_lead/dc/dm [mm], fm [N], floor [m].
if nargin < 1, folder = fileparts(mfilename('fullpath')); end
if nargin < 2, stiffness_scale = 1; end
if nargin < 3, intensity_factor = []; end
eq = loadBlock(folder, 'earthquake');
num = loadBlock(folder, 'fem_numerical');
ref = loadBlock(folder, 'fem_reference');
lead = loadBlock(folder, 'phase_lead');
pid_values = loadBlock(folder, 'outer_controller');
physical = loadBlock(folder, 'parametric_transfer');
fitted = loadBlock(folder, 'blackbox_transfer');
specimen = loadBlock(folder, 'specimen');
config = loadBlock(folder, 'simulation_config');
if ~isempty(intensity_factor), config.intensity_factor = intensity_factor; end
dt = config.sample_dt;
t = (0:ceil(eq.time(end)*config.time_scale_factor/dt))'*dt;
ag = interp1(eq.time, config.intensity_factor*eq.acceleration, ...
    t/config.time_scale_factor, 'linear', 0);

%% Condense the massless interface exactly as in vHS.m.
floors = num.floor_dofs(:)';
i = num.interface_dof;
hs.n_floor = numel(floors);
hs.M = num.M(floors, floors);
hs.K = num.K(floors, floors) - num.K(floors, i)*(num.K(i, i)\num.K(i, floors));
hs.C = num.C;
hs.force_to_floor = num.K(floors, i)/num.K(i, i);
hs.interface_from_floor = -num.K(i, i)\num.K(i, floors);
hs.interface_from_force = -1/num.K(i, i);
hs.ground_force_gain = -(hs.M*num.influence(floors(:)));
hs.force_sign = config.force_sign;
hs.time = eq.time;
hs.ag = config.intensity_factor*eq.acceleration;
hs.time_scale_factor = config.time_scale_factor;
k = stiffness_scale*specimen.feedback.k;
numerical = newmarkBlock(hs.M, hs.C, hs.K, ...
    [hs.force_to_floor*hs.force_sign, hs.ground_force_gain], dt);
numerical.C = 1000*hs.interface_from_floor*numerical.A(1:hs.n_floor, :);
numerical.D = 1000*(hs.interface_from_floor*numerical.B(1:hs.n_floor, :) ...
    + [hs.interface_from_force*hs.force_sign, 0]);

%% Phase lead includes the saved notch; the PID is the digital outer loop.
p = lead.parameters;
lead_tf = tf(1);
if p.enabled
    lead_tf = p.gain*tf(poly(-2*pi*p.zero_hz), poly(-2*pi*p.pole_hz));
    for j = 1:size(p.notch_sections, 1)
        w = 2*pi*p.notch_sections(j, 1);
        lead_tf = lead_tf*tf([1, 2*p.notch_sections(j, 2)*w, w^2], ...
            [1, 2*p.notch_sections(j, 3)*w, w^2]);
    end
end
lead_d = ss(c2d(lead_tf, dt, lead.discretization));
controller = pid_values.PID_scale*pid(pid_values.P, pid_values.I, pid_values.D, ...
    1/pid_values.derivative_filter_N, dt, ...
    'IFormula', pid_values.IFormula, 'DFormula', pid_values.DFormula);
plant_fit = tf(fitted.numerator, fitted.denominator, fitted.sample_time);
plant_param = parametricPlant(physical.parameters, specimen.transfer, stiffness_scale);

%% Both paths use identical integration, input, feedback spring, PID and lead.
[result.blackbox, fit_actuator] = simulateLoop(numerical, lead_d, controller, ...
    plant_fit, k, t, ag, hs.n_floor);
result.parametric = simulateLoop(numerical, lead_d, controller, ...
    plant_param, k, t, ag, hs.n_floor);
reference = newmarkBlock(ref.M, ref.C, ref.K, -(ref.M*ref.influence), dt);
n = size(ref.M, 1);
reference_sys = ss(reference.A, reference.B, ...
    reference.A(1:n, :), reference.B(1:n, :), dt);
x0 = [zeros(2*n, 1); ref.M\(-(ref.M*ref.influence)*ag(1))];
result.reference.floor = [zeros(1, n); lsim(reference_sys, ag(2:end), t(1:end-1), x0)];
result.reference.d = 1000*result.reference.floor*ref.control_from_floor';

%% Verify the assembled lsim response against the unmodified VHS recurrence.
[vfloor, vdd, vlead, vdm, vdc, vfm] = vhs_reference(hs, ...
    fit_actuator, pid_values, k, dt, lead_d);
vhs = struct('dd', vdd, 'dd_lead', vlead, 'dc', vdc, ...
    'dm', vdm, 'fm', vfm, 'floor', vfloor);
result.comparison = compareSignals(result.parametric, result.blackbox);
result.replication_check = compareSignals(result.blackbox, vhs);
result.t = t;
result.ag = ag;
result.config = config;
result.stiffness_scale = stiffness_scale;
result.specimen = specimen;
result.parametric_numerator = plant_param.Numerator{1};
result.parametric_denominator = plant_param.Denominator{1};
result.description = ['VHS model comparison, not a replay of the physical experiment. ' ...
    'The full/reference FEM remains fixed when specimen stiffness is changed.'];
end

function block = loadBlock(folder, name)
data = load(fullfile(folder, [name '.mat']), 'block');
block = data.block;
end

function plant = parametricPlant(p, specimen, scale)
% Same physical polynomial as identify_analog_closed_loop_params/model_poly.
% m [kg], d [N*s/m], k [N/m]; only k is degraded by scale.
m = specimen.m;
d = specimen.c;
k = specimen.k*scale;
numerator = [p.Kp*p.a1b0, p.Ki*p.a1b0];
denominator = [m, d+p.a3*m+p.beta1*m, ...
    p.a2+k+p.a3*d+p.beta1*d+p.beta2*m+p.a3*p.beta1*m, ...
    p.a2*p.beta1+p.beta2*d+p.a3*k+p.beta1*k+p.a3*p.beta1*d+p.a3*p.beta2*m, ...
    p.a2*p.beta2+p.beta2*k+p.a3*p.beta2*d+p.a3*p.beta1*k, ...
    p.Kp*p.a1b0+p.a3*p.beta2*k, p.Ki*p.a1b0];
plant = tf(numerator, denominator);
end

function model = newmarkBlock(M, C, K, force_gain, h)
% One Newmark step; state = [u; velocity; acceleration], output uses next u.
n = size(M, 1);
I = eye(n);
Z = zeros(n);
U = (K+4/h^2*M+2/h*C)\[4/h^2*M+2/h*C, 4/h*M+C, M];
F = (K+4/h^2*M+2/h*C)\force_gain;
acceleration = 4/h^2*(U-[I,Z,Z])-4/h*[Z,I,Z]-[Z,Z,I];
velocity = [Z,I,Z]+h/2*([Z,Z,I]+acceleration);
model.A = [U; velocity; acceleration];
model.B = [F; 2/h*F; 4/h^2*F];
end

function [response, actuator] = simulateLoop(N, lead, controller, plant, k, t, ag, n)
% Solve the current-step algebraic force feedback before assembling lsim.
dt = t(2)-t(1);
if plant.Ts == 0
    plant = c2d(plant, dt, 'zoh');
elseif plant.Ts ~= dt
    plant = d2d(plant, dt, 'zoh');
end
actuator = feedback(controller*plant, 1);
[At, Bt, Ct, Dt] = ssdata(ss(actuator));
[Al, Bl, Cl, Dl] = ssdata(lead);
[Ac, Bc, Cc, Dc] = ssdata(ss(controller));
nn = size(N.A, 1); nl = size(Al, 1); nt = size(At, 1); nc = size(Ac, 1);
in = 1:nn; il = nn+(1:nl); it = nn+nl+(1:nt); ic = nn+nl+nt+(1:nc);
ns = nn+nl+nt+nc;
k_mm = k/1000;
denominator = 1-N.D(1)*k_mm*Dt*Dl;
dd = [N.C, N.D(1)*k_mm*Dt*Cl, N.D(1)*k_mm*Ct, zeros(1,nc)]/denominator;
dd_ag = N.D(2)/denominator;
dd_lead = Dl*dd; dd_lead(il) = dd_lead(il)+Cl;
dd_lead_ag = Dl*dd_ag;
dm = Dt*dd_lead; dm(it) = dm(it)+Ct;
dm_ag = Dt*dd_lead_ag;
force = k_mm*dm; force_ag = k_mm*dm_ag;
err = dd_lead-dm; err_ag = dd_lead_ag-dm_ag;
dc = Dc*err; dc(ic) = dc(ic)+Cc;
A = blkdiag(N.A, Al, At, Ac);
B = zeros(ns, 1);
A(in,:) = A(in,:)+N.B(:,1)*force;
B(in) = N.B(:,2)+N.B(:,1)*force_ag;
A(il,:) = A(il,:)+Bl*dd; B(il) = Bl*dd_ag;
A(it,:) = A(it,:)+Bt*dd_lead; B(it) = Bt*dd_lead_ag;
A(ic,:) = A(ic,:)+Bc*err; B(ic) = Bc*err_ag;
C = [dd; dd_lead; dm; dc; force; A(1:n,:)];
D = [dd_ag; dd_lead_ag; dm_ag; Dc*err_ag; force_ag; B(1:n)];
loop = ss(A, B, C, D, dt);
y = [zeros(1, 5+n); lsim(loop, ag(2:end), t(1:end-1))];
response = struct('dd', y(:,1), 'dd_lead', y(:,2), 'dm', y(:,3), ...
    'dc', y(:,4), 'fm', y(:,5), 'floor', y(:,6:end));
% The separately reconstructed dc observer does not feed back into the loop.
response.max_abs_pole = max(abs(eig(A(1:nn+nl+nt, 1:nn+nl+nt))));
end

function metrics = compareSignals(current, baseline)
names = {'dd'; 'dd_lead'; 'dc'; 'dm'; 'fm'; 'floor_1'; 'floor_2'; 'floor_3'};
units = {'mm'; 'mm'; 'mm'; 'mm'; 'N'; 'mm'; 'mm'; 'mm'};
x = [current.dd,current.dd_lead,current.dc,current.dm,current.fm,1000*current.floor];
y = [baseline.dd,baseline.dd_lead,baseline.dc,baseline.dm,baseline.fm,1000*baseline.floor];
rms_difference = sqrt(mean((x-y).^2, 1))';
baseline_rms = sqrt(mean(y.^2, 1))';
relative_rms_percent = 100*rms_difference./baseline_rms;
peak_current = max(abs(x), [], 1)';
peak_baseline = max(abs(y), [], 1)';
max_abs_difference = max(abs(x-y), [], 1)';
metrics = table(names, units, rms_difference, relative_rms_percent, ...
    max_abs_difference, peak_current, peak_baseline, ...
    'VariableNames', {'Channel','Unit','RMS_difference','Relative_RMS_percent', ...
    'Max_abs_difference','Peak_current','Peak_baseline'});
end
