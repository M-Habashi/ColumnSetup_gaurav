function r = tao_model(stiffness_scale, intensity)
%TAO_MODEL Linear virtual hybrid simulation of the sp2 test 2 setup.
% Units: t [s], ag [m/s^2], dd/dd_lead/dm/dc [mm], fm [N], floor [m].
folder = fileparts(mfilename('fullpath'));
block = @(name) getfield(load(fullfile(folder, [name '.mat'])), 'block');
eq = block('earthquake');
num = block('fem_numerical');
ref = block('fem_reference');
lead = block('phase_lead');
pid_par = block('outer_controller');
transfer = block('parametric_transfer');
specimen = block('specimen');
cfg = block('simulation_config');
dt = cfg.sample_dt;

%% Numerical FEM: condense the massless interface DOF. Inputs [fm, ag].
f = num.floor_dofs;
i = num.interface_dof;
n = numel(f);
M = num.M(f, f);
K = num.K(f, f) - num.K(f, i)*num.K(i, f)/num.K(i, i);
fem = newmark(M, num.C, K, [num.K(f, i)/num.K(i, i)*cfg.force_sign, -M*num.influence(f)], dt);
out = [-1000*num.K(i, f)/num.K(i, i); eye(n)];  % next floor u [m] -> [dd [mm]; floors [m]]
fem = ss(fem.A, fem.B, out*fem.A(1:n, :), ...
    out*fem.B(1:n, :) + [-1000*cfg.force_sign/num.K(i, i), 0; zeros(n, 2)], dt, ...
    'InputName', {'fm', 'ag'}, 'OutputName', ['dd'; compose('x%d', (1:n)')]);

%% Phase lead, digital PID, transfer system, and specimen spring.
lead = ss(c2d(tf(lead.numerator, lead.denominator), dt, lead.discretization));
pid_d = pid_par.PID_scale*pid(pid_par.P, pid_par.I, pid_par.D, 1/pid_par.derivative_filter_N, dt, ...
    'IFormula', pid_par.IFormula, 'DFormula', pid_par.DFormula);
plant = c2d(transfer_plant(transfer.parameters, specimen.transfer, stiffness_scale), dt, 'zoh');
k = stiffness_scale*specimen.feedback.k/1000;  % fm = k*dm [N/mm]
lead.InputName = 'dd'; lead.OutputName = 'dd_lead';
pid_d.InputName = 'e'; pid_d.OutputName = 'dc';
plant.InputName = 'dc'; plant.OutputName = 'dm';
spring = ss(k, 'InputName', 'dm', 'OutputName', 'fm');
loop = connect(fem, lead, pid_d, plant, spring, sumblk('e = dd_lead - dm'), ...
    'ag', [{'dd'; 'dd_lead'; 'dm'; 'dc'; 'fm'}; fem.OutputName(2:end)]);
outer_open = pid_d*plant;
actuator = feedback(outer_open, 1);  % dd_lead -> dm
r.max_pole = [max(abs(pole(actuator))), max(abs(pole(loop)))];  % [outer, coupled]
r.status = 'UNSTABLE';
if any(r.max_pole >= 1), return, end

%% Simulate the numerical substructure loop and the full/reference FEM.
r.t = (0:ceil(eq.time(end)*cfg.time_scale_factor/dt))'*dt;
r.ag = interp1(eq.time, intensity*eq.acceleration, r.t/cfg.time_scale_factor, 'linear', 0);
y = [zeros(1, 5+n); lsim(loop, r.ag(2:end), r.t(1:end-1))];
[r.dd, r.dd_lead, r.dm, r.dc, r.fm] = deal(y(:,1), y(:,2), y(:,3), y(:,4), y(:,5));
r.floor = y(:, 6:end);
full = newmark(ref.M, ref.C, ref.K, -ref.M*ref.influence, dt);
full = ss(full.A, full.B, full.A(1:n, :), full.B(1:n, :), dt);
x0 = [zeros(2*n, 1); -ref.influence*r.ag(1)];
r.floor_ref = [zeros(1, n); lsim(full, r.ag(2:end), r.t(1:end-1), x0)];
r.d_ref = 1000*r.floor_ref*ref.control_from_floor';

%% NCF margins and J metrics.
num_loop = -fem(1, 1)*k*lead*actuator;  % fm -> dd through the experiment
w = 2*pi*logspace(log10(0.1), log10(80), 10000)';
ncf = @(L) min(abs(1+L)./sqrt(2*(1+abs(L).^2)));
r.ncf = table({'Numerical loop'; 'Outer controller'}, ...
    [ncf(squeeze(freqresp(num_loop, w))); ncf(squeeze(freqresp(outer_open, w)))], ...
    'VariableNames', {'Loop', 'NCF_margin'});
r.J = j_metrics(r, dt);
r.status = 'COMPLETED';
end

function plant = transfer_plant(p, s, scale)
% Physical transfer system with specimen m [kg], c [N*s/m], k [N/m]; only k is scaled.
m = s.m; c = s.c; k = s.k*scale;
plant = tf([p.Kp*p.a1b0, p.Ki*p.a1b0], [m, c+p.a3*m+p.beta1*m, ...
    p.a2+k+p.a3*c+p.beta1*c+p.beta2*m+p.a3*p.beta1*m, ...
    p.a2*p.beta1+p.beta2*c+p.a3*k+p.beta1*k+p.a3*p.beta1*c+p.a3*p.beta2*m, ...
    p.a2*p.beta2+p.beta2*k+p.a3*p.beta2*c+p.a3*p.beta1*k, ...
    p.Kp*p.a1b0+p.a3*p.beta2*k, p.Ki*p.a1b0]);
end

function s = newmark(M, C, K, B, h)
% One average-acceleration Newmark step; state = [u; v; a], u is the next displacement.
n = size(M, 1);
I = eye(n); Z = zeros(n);
S = K + 4/h^2*M + 2/h*C;
U = S\[4/h^2*M+2/h*C, 4/h*M+C, M];
F = S\B;
acc = 4/h^2*(U - [I Z Z]) - 4/h*[Z I Z] - [Z Z I];
s.A = [U; [Z I Z] + h/2*([Z Z I] + acc); acc];
s.B = [F; 2/h*F; 4/h^2*F];
end

function J = j_metrics(r, dt)
% J1 delay [ms]; J2/J3 tracking RMS/peak error [%]; J4-J6 floor RMS error [%];
% J7 interface NMSE [%]. dm is low-passed at 20 Hz (6th order, zero phase).
[b, a] = butter(6, 20/(0.5/dt));
dm = filtfilt(b, a, r.dm - r.dm(1)) + r.dm(1);
nrms = @(x, y) 100*std(x - y)/std(y);
value = [round(1000*dt*finddelay(r.dd, dm), 1); round([nrms(dm, r.dd); ...
    100*max(abs(dm - r.dd))/max(abs(r.dd)); ...
    nrms(r.floor(:,1), r.floor_ref(:,1)); nrms(r.floor(:,2), r.floor_ref(:,2)); ...
    nrms(r.floor(:,3), r.floor_ref(:,3)); ...
    100*mean((dm - r.d_ref).^2)/mean(r.d_ref.^2)], 2)];
J = table(compose('J%d', (1:7)'), value, {'ms'; '%'; '%'; '%'; '%'; '%'; '%'}, ...
    'VariableNames', {'Metric', 'Value', 'Unit'});
end
