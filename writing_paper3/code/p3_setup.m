function S = p3_setup()
%P3_SETUP Shared Paper 3 setup: plants, fixed outer controller, numerical substructure, El Centro.
% Controller: PID shape 0.09 : 9 : 9e-4 (N 512) scaled by the largest kappa with
% outer controller loop NCF >= 0.59 on the INITIAL plant (decision A, stage 2).
% The damaged (5k) identification is loaded for evaluation only.
% Units: dd/dm [mm], k [N/mm], ag [m/s^2], frequency [Hz].
data_dir = fullfile(fileparts(fileparts(mfilename('fullpath'))), 'data');
S.dt = 1/2048; dt = S.dt;
S.ncf_band = [0.1 80]; S.ncf_outer_target = 0.59; S.intensity = 0.2;
id7 = load(fullfile(data_dir, 'tf_sp1_7000_20260627_210411.mat'), ...
    'H_dc_dm', 'a1b0', 'a2', 'a3', 'beta1', 'beta2', 'Kp', 'Ki');
id5 = load(fullfile(data_dir, 'tf_sp1_5000_20260627_233333.mat'), 'H_dc_dm');
sp7 = load(fullfile(data_dir, 'sp1_7000.mat')); sp5 = load(fullfile(data_dir, 'sp1_5000.mat'));
load(fullfile(data_dir, 'fem_sp1_7000.mat'), 'fem');
eq = load(fullfile(data_dir, 'earthquakes.mat'), 'el_centro'); eq = eq.el_centro;

S.H7c = id7.H_dc_dm;
S.H7 = c2d(id7.H_dc_dm, dt, 'zoh'); S.H5 = c2d(id5.H_dc_dm, dt, 'zoh');
C0 = pid(0.09, 9, 9e-4, 1/512, dt, 'IFormula', 'ForwardEuler', 'DFormula', 'ForwardEuler');
S.kappa = fzero(@(k) outerNcf(k*C0*S.H7, S.ncf_band) - S.ncf_outer_target, [1 3]);
S.pid = struct('P', 0.09*S.kappa, 'I', 9*S.kappa, 'D', 9e-4*S.kappa, 'N', 512);
S.C = S.kappa*C0;
S.L7 = S.C*S.H7; S.L5 = S.C*S.H5;
S.T7 = feedback(ss(S.L7), 1); S.T5 = feedback(ss(S.L5), 1);
S.ncf_outer7 = outerNcf(S.L7, S.ncf_band); S.ncf_outer5 = outerNcf(S.L5, S.ncf_band);
[~, ~, ~, wc] = margin(S.L7); S.crossover7_hz = wc/(2*pi);
[~, ~, ~, wc] = margin(S.L5); S.crossover5_hz = wc/(2*pi);

S.par = struct('a1b0', id7.a1b0, 'a2', id7.a2, 'a3', id7.a3, 'beta1', id7.beta1, ...
    'beta2', id7.beta2, 'Kp', id7.Kp, 'Ki', id7.Ki, 'm', sp7.m, 'c', sp7.c, 'k', sp7.k);
S.k7 = sp7.k/1000; S.k5 = sp5.k/1000; S.alpha_v = sp5.k/sp7.k;

fn = fem.num; fd = fn.floor_dofs(:)'; ii = fn.interface_dof; K = fn.K;
hs.n_floor = numel(fd); hs.M = fn.M(fd, fd);
hs.K = K(fd, fd) - K(fd, ii)*(K(ii, ii)\K(ii, fd));
hs.force_to_floor = K(fd, ii)/K(ii, ii);
hs.interface_from_floor = -K(ii, ii)\K(ii, fd);
hs.interface_from_force = -1/K(ii, ii);
hs.ground_force_gain = -(hs.M*fn.influence(fd));
hs.C = femDampingMatrix(fem.ref, fem); hs.force_sign = 1;
S.nm = p3_num_model(hs, dt);
S.num_tf = ss(S.nm.A, S.nm.B_fm, S.nm.C, S.nm.D_fm, dt);

t_eq = eq(:, 1) - eq(1, 1);
S.t = (0:ceil(t_eq(end)/dt))'*dt;
S.ag = interp1(t_eq, S.intensity*eq(:, 2), S.t, 'linear', 0);
S.w_ncf = 2*pi*logspace(log10(S.ncf_band(1)), log10(S.ncf_band(2)), 10000)';
end

function n = outerNcf(L, band)
[~, ~, n] = custom_stability_margins(L, band);
end
