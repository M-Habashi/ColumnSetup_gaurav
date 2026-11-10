%% PAPER 3: VIDEO DATA EXPORT -> video\assets\video_data.mat (-v7, plain numeric fields)
% Same designs and computations as p3_present.m (pres1, pres2, pres3, pres4):
% C1 = design.mat G1 (lead), C2 = gentle.mat C2_tf{3} (lead + notch, tau_b 4 ms).
% Damaged = identified 5k plant (validation). Units: dd/dm [mm], t [s], f [Hz], J1 [ms], J2/J3 [%].
clear; clc
code_dir = fileparts(mfilename('fullpath')); root = fileparts(code_dir);
data_dir = fullfile(root, 'data'); out_dir = fullfile(root, 'video', 'assets');
addpath(code_dir); if ~isfolder(out_dir), mkdir(out_dir); end
S = p3_setup(); dt = S.dt;
load(fullfile(data_dir, 'design.mat'), 'design'); d = design;
load(fullfile(data_dir, 'gentle.mat'), 'matched_design'); gm = matched_design;
load(fullfile(data_dir, 'results.mat'), 'results');
tus = @(G) c2d(G, dt, 'tustin');
resp = @(G) squeeze(freqresp(G, S.w_ncf)); ncfr = @(L) min(abs(1 + L)./sqrt(2*(1 + abs(L).^2)));
G = {d.G1.tf, gm.C2_tf{3}}; T = {S.T7, S.T5}; K = [S.k7 S.k5]; f_n = d.f_c_hz;
cn = {'c1', 'c2'}; sn = {'initial', 'damaged'};

%% pres1: frequency responses (0.5-100 Hz)
f = logspace(log10(0.5), 2, 2000)'; fr = @(H) squeeze(freqresp(H, 2*pi*f));
V.f_hz = f;
for s = 1:2, V.(['H_cl_' sn{s}]) = fr(T{s}); end
for j = 1:2
    V.(['G_' cn{j}]) = fr(tus(G{j}));
    for s = 1:2, V.(['GH_' cn{j} '_' sn{s}]) = fr(T{s}*tus(G{j})); end
end

%% pres2: time histories (decimated to 512 Hz; divergent run kept up to |dm| > 5 mm)
k = (1:4:numel(S.t))'; V.td_c1_damaged = NaN;
for j = 1:2
    for s = 1:2
        r = p3_hybrid(S.nm, T{s}, tus(G{j}), K(s), S.ag, dt, 'force'); kk = k;
        if ~r.stable
            n = find(abs(r.dm) > 5, 1); kk = unique([k(k < n); n]); V.(['td_' cn{j} '_' sn{s}]) = S.t(n);
        end
        V.(['run_' cn{j} '_' sn{s}]) = struct('t', S.t(kk), 'dn', r.dd(kk), 'dm', r.dm(kk), 'stable', double(r.stable));
    end
end

%% pres3: metrics (rows initial, damaged; columns C1, C2)
tb = results.gentle.table; r1 = tb.Case == "C1"; r2 = tb.Case == "C2 tau_b 4 ms gentle";
for m = {'J1_ms', 'J2_pct', 'J3_pct', 'NCF_num', 'NCF_outer', 'Stable'}
    V.metrics.(m{1}) = double([tb.(m{1})(r1), tb.(m{1})(r2)]);
end

%% pres4: Pareto, lead only vs lead + 4 ms notch over the C1 design grid
B7 = squeeze(freqresp(-S.num_tf, S.w_ncf))*S.k7.*resp(S.T7);
B5 = squeeze(freqresp(-S.num_tf, S.w_ncf))*S.k5.*resp(S.T5);
gr = d.C1_grid; [Z, P] = meshgrid(gr.z1_hz, gr.p1_hz); idx = find(gr.stable);
lead = @(z, p) tf((p/z)*[1 2*pi*z], [1 2*pi*p]);
N4 = tf([1 2*d.notch(3).zeta_z*2*pi*f_n (2*pi*f_n)^2], [1 2*d.notch(3).zeta_p*2*pi*f_n (2*pi*f_n)^2]);
pr = results.pareto; xL = pr.lead_J1_ms; yL = pr.lead_ncf_damaged;
[xN, yN, yL0, yN0] = deal(NaN(numel(idx), 1));        % yL0/yN0: same NCF on the initial specimen
for q = 1:numel(idx)
    Gd = tus(lead(Z(idx(q)), P(idx(q)))*N4); yL0(q) = ncfr(B7.*resp(tus(lead(Z(idx(q)), P(idx(q))))));
    r7 = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt); r5 = p3_hybrid(S.nm, S.T5, Gd, S.k5, S.ag, dt, false);
    if r7.stable, xN(q) = r7.J1; yN(q) = ncfr(B5.*resp(Gd))*r5.stable; yN0(q) = ncfr(B7.*resp(Gd)); end
end
yy = tb.NCF_num.*tb.Stable; dmg = tb.Specimen ~= "initial";
[fxL, fyL] = paretoFront(xL, yL); [fxN, fyN] = paretoFront(xN, yN);
V.pareto = struct('lead_J1_ms', xL, 'lead_ncf_damaged', yL, 'notch_J1_ms', xN, 'notch_ncf_damaged', yN, ...
    'lead_ncf_initial', yL0, 'notch_ncf_initial', yN0, ...
    'front_lead_x', fxL, 'front_lead_y', fyL, 'front_notch_x', fxN, 'front_notch_y', fyN, ...
    'c1', [tb.J1_ms(r1 & ~dmg), yy(r1 & dmg)], 'c2', [tb.J1_ms(r2 & ~dmg), yy(r2 & dmg)]);

%% design constants
wn = 2*pi*f_n; nt = d.notch(3);
V.design = struct('f_notch_hz', f_n, 'zeta_z', nt.zeta_z, 'zeta_p', nt.zeta_p, ...
    'tau_notch_ms', 1000*2*(nt.zeta_p - nt.zeta_z)/wn, 'tau_b_ms', nt.tau_b_ms, 'band_hz', [35 80], ...
    'k_initial_MN_m', S.k7/1000, 'k_damaged_MN_m', S.k5/1000, 'dt', dt, 'ncf_min', 0.4);
V.center_sweep = results.center_sweep;
save(fullfile(out_dir, 'video_data.mat'), '-struct', 'V', '-v7');

%% check printout
f4 = @(J) max([0; yN(xN <= J + 1e-9)]); fL = @(J) max([0; yL(xL <= J + 1e-9)]);
fprintf('Fronts at J1 <= 32/36/40/45 ms: lead %s, lead+notch %s\n', mat2str(arrayfun(fL, [32 36 40 45]), 3), ...
    mat2str(arrayfun(f4, [32 36 40 45]), 3));
fprintf('C1 diverges at %.3f s; notch %.2f Hz, tau %.2f ms; k %.2f -> %.2f MN/m\n', V.td_c1_damaged, f_n, ...
    V.design.tau_notch_ms, V.design.k_initial_MN_m, V.design.k_damaged_MN_m);
for m = fieldnames(V.metrics)', fprintf('%-9s initial C1 %.4f C2 %.4f | damaged C1 %.4f C2 %.4f\n', m{1}, V.metrics.(m{1})'); end
for j = 1:2, [nu, de] = tfdata(G{j}, 'v'); fprintf('%s num %s den %s\n', cn{j}, mat2str(nu, 6), mat2str(de, 6)); end

function [fx, fy] = paretoFront(x, y)
ok = ~isnan(x) & ~isnan(y); [fx, o] = sort(x(ok)); fy = cummax(y(o));
keep = [true; diff(fy) > 0]; fx = fx(keep); fy = fy(keep);
fx = [fx(:)'; fx(:)']; fx = fx(:); fy = [fy(:)'; fy(:)']; fy = fy(:);
fx = fx(2:end); fy = fy(1:end-1);
end
