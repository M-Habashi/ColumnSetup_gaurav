function result = tao_simulate(folder, stiffness_scale, intensity_factor)
%TAO_SIMULATE Run the standalone parametric virtual hybrid simulation.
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
specimen = loadBlock(folder, 'specimen');
config = loadBlock(folder, 'simulation_config');
if ~isempty(intensity_factor), config.intensity_factor = intensity_factor; end
dt = config.sample_dt;

%% Condense the massless interface and assemble the Newmark block.
floors = num.floor_dofs(:)';
i = num.interface_dof;
n = numel(floors);
M = num.M(floors, floors);
K = num.K(floors, floors)-num.K(floors, i)*(num.K(i, i)\num.K(i, floors));
interface_from_floor = -num.K(i, i)\num.K(i, floors);
interface_from_force = -1/num.K(i, i);
force_gain = [(num.K(floors, i)/num.K(i, i))*config.force_sign, ...
    -(M*num.influence(floors(:)))];
numerical = newmarkBlock(M, num.C, K, force_gain, dt);
numerical.C = 1000*interface_from_floor*numerical.A(1:n, :);
numerical.D = 1000*(interface_from_floor*numerical.B(1:n, :) ...
    + [interface_from_force*config.force_sign, 0]);
k = stiffness_scale*specimen.feedback.k;

%% Phase lead, digital outer PID, and physical transfer-system model.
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
plant = parametricPlant(physical.parameters, specimen.transfer, stiffness_scale);
[loop, actuator, open_loop, max_coupled_pole] = buildLoop( ...
    numerical, lead_d, controller, plant, k, dt, n);
max_outer_pole = max(abs(pole(actuator)));
result = struct('status', 'UNSTABLE', 'stiffness_scale', stiffness_scale, ...
    'config', config, 'stability', struct('outer_max_abs_pole', max_outer_pole, ...
    'numerical_max_abs_pole', max_coupled_pole), ...
    'ncf', table(), 'j_metrics', table());
if max_outer_pole >= 1 || max_coupled_pole >= 1
    return
end

%% Simulate only after both closed loops pass the stability check.
t = (0:ceil(eq.time(end)*config.time_scale_factor/dt))'*dt;
ag = interp1(eq.time, config.intensity_factor*eq.acceleration, ...
    t/config.time_scale_factor, 'linear', 0);
y = [zeros(1, 5+n); lsim(loop, ag(2:end), t(1:end-1))];
result.t = t;
result.ag = ag;
result.dd = y(:,1);
result.dd_lead = y(:,2);
result.dm = y(:,3);
result.dc = y(:,4);
result.fm = y(:,5);
result.floor = y(:,6:end);
reference = newmarkBlock(ref.M, ref.C, ref.K, -(ref.M*ref.influence), dt);
reference_sys = ss(reference.A, reference.B, ...
    reference.A(1:n, :), reference.B(1:n, :), dt);
x0 = [zeros(2*n, 1); ref.M\(-(ref.M*ref.influence)*ag(1))];
result.reference.floor = [zeros(1, n); lsim(reference_sys, ag(2:end), t(1:end-1), x0)];
result.reference.d = 1000*result.reference.floor*ref.control_from_floor';
result.ncf = ncfMargins(numerical, lead_d, actuator, open_loop, k, dt);
result.j_metrics = validationTable(result, dt);
result.status = 'COMPLETED';
end

function block = loadBlock(folder, name)
data = load(fullfile(folder, [name '.mat']), 'block');
block = data.block;
end

function plant = parametricPlant(p, specimen, scale)
% m [kg], d [N*s/m], k [N/m]; only stiffness is scaled.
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

function [loop, actuator, open_loop, max_abs_pole] = buildLoop(N, lead, controller, plant, k, dt, n)
% Solve current-step force feedback and assemble the closed discrete system.
plant = c2d(plant, dt, 'zoh');
open_loop = controller*plant;
actuator = feedback(open_loop, 1);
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
% Exclude the duplicate dc observer, which does not feed back into the loop.
max_abs_pole = max(abs(eig(A(1:nn+nl+nt, 1:nn+nl+nt))));
end

function metrics = validationTable(result, dt)
% Measured displacement uses a sixth-order, 20 Hz zero-phase low-pass filter.
[b, a] = butter(6, 20/(0.5/dt), 'low');
metric = validation_metrics();
dm = filtfilt(b, a, result.dm-result.dm(1))+result.dm(1);
values = [metric.J1(dm, result.dd, dt); metric.J2(dm, result.dd); ...
    metric.J3(dm, result.dd); ...
    metric.J4(result.floor(:,1), result.reference.floor(:,1)); ...
    metric.J5(result.floor(:,2), result.reference.floor(:,2)); ...
    metric.J6(result.floor(:,3), result.reference.floor(:,3)); ...
    metric.J7(dm, result.reference.d)];
names = {'J1'; 'J2'; 'J3'; 'J4'; 'J5'; 'J6'; 'J7'};
units = {'ms'; '%'; '%'; '%'; '%'; '%'; '%'};
metrics = table(names, values, units, 'VariableNames', {'Metric','Value','Unit'});
end

function margins = ncfMargins(N, lead, actuator, open_loop, k, dt)
% Called only when both closed loops are stable.
num_tf = ss(N.A, N.B(:,1), N.C, N.D(1), dt);
evalc('numerical_loop = minreal(num_tf*(k/1000)*lead*actuator);');
loops = {-numerical_loop, open_loop};
frequency_hz = logspace(log10(0.1), log10(80), 10000)';
values = zeros(2, 1);
for j = 1:2
    response = squeeze(freqresp(loops{j}, 2*pi*frequency_hz));
    values(j) = min(abs(1+response)./sqrt(2*(1+abs(response).^2)));
end
margins = table({'Numerical loop'; 'Outer controller'}, values, ...
    'VariableNames', {'Loop','NCF_margin'});
end
