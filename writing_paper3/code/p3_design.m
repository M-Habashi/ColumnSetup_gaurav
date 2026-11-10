%% PAPER 3: PAPER 1 PREDICTION, C1 LEAD DESIGN, C2 LEAD-NOTCH FAMILY
% Design uses ONLY the initial identification (sp1_7000). The damaged
% identification (sp1_5000) enters only as "identified damaged (validation)".
% Controller: fixed kappa-scaled PID from p3_setup (outer loop NCF 0.59 on initial).
% Units: displacement [mm], force [N], stiffness [N/m], frequency [Hz], delay [ms].
clear; close all; clc
code_dir = fileparts(mfilename('fullpath'));
root = fileparts(code_dir);
data_dir = fullfile(root, 'data'); fig_dir = fullfile(root, 'figures');
addpath(code_dir)

S = p3_setup(); dt = S.dt;
ncf_min = 0.4;
tau_b = [1 2 4]*1e-3;                  % notch delay budgets [s]
alpha = (1:-0.025:0.5)';
f = logspace(log10(0.5), 2, 3000)'; w = 2*pi*f;
fr = @(G) squeeze(freqresp(G, w));
ncf = @(L) min(abs(1 + L)./sqrt(2*(1 + abs(L).^2)));
fprintf('kappa %.4f: P %.4g I %.4g D %.4g; crossover %.2f Hz; outer NCF initial %.3f, damaged (validation) %.3f\n', ...
    S.kappa, S.pid.P, S.pid.I, S.pid.D, S.crossover7_hz, S.ncf_outer7, S.ncf_outer5);

%% 1. PAPER 1 PREDICTION: T(s, alpha) with k -> alpha*k (Paper 1 Eq. 9)
par = S.par;
Hp1 = fr(p3_param_plant(par, 1));
A = zeros(numel(f), numel(alpha));
for i = 1:numel(alpha)
    A(:, i) = abs(fr(p3_param_plant(par, alpha(i)))./Hp1);   % |L(alpha)/L(1)|, C cancels
end
[A_peak, ip] = max(A); A_peak = A_peak(:); f_peak = f(ip); f_peak(alpha == 1) = NaN;  % A = 1 at alpha = 1
A_c = A_peak(end); f_c = f_peak(end);                       % design damage alpha = 0.5

% Validation only: identified damaged ratio |L5k/L7k|
alpha_v = S.alpha_v;
A_id = abs(fr(S.L5)./fr(S.L7));
band_v = f >= 20 & f <= 70;            % interior of the identified band (fits end at 80 Hz)
[A_id_pk, i] = max(A_id.*band_v); f_id_pk = f(i);
A_id_lf = interp1(f, A_id, 1);         % broadband (1 Hz) level of the identified ratio
A_v = abs(fr(p3_param_plant(par, alpha_v))./Hp1);
[A_v_pk, i] = max(A_v); f_v_pk = f(i);
pred = struct('alpha', alpha_v, 'f_pred_hz', f_v_pk, 'A_pred', A_v_pk, ...
    'f_id_hz', f_id_pk, 'A_id', A_id_pk, 'A_id_1Hz', A_id_lf, ...
    'A_id_normalized', A_id_pk/A_id_lf, 'f_err_hz', f_v_pk - f_id_pk, ...
    'A_err_pct', 100*(A_v_pk/A_id_pk - 1), ...
    'A_err_normalized_pct', 100*(A_v_pk/(A_id_pk/A_id_lf) - 1));
fprintf('f_c = %.2f Hz, A_c = %.3f (alpha 0.5)\n', f_c, A_c);
fprintf(['Validation alpha %.3f: predicted peak %.3f at %.2f Hz; identified %.3f at %.2f Hz ' ...
    '(1 Hz level %.3f, normalized %.3f)\n'], alpha_v, A_v_pk, f_v_pk, A_id_pk, f_id_pk, ...
    A_id_lf, A_id_pk/A_id_lf);

%% 2. C1 GRID: G1 = (p1/z1)(s+z1)/(s+p1), unity DC, on the initial plant
base7 = squeeze(freqresp(-S.num_tf*S.k7*S.T7, S.w_ncf));     % num loop without G
lead = @(z, p) tf((p/z)*[1 2*pi*z], [1 2*pi*p]);       % z, p in Hz
z1_grid = logspace(log10(0.5), log10(30), 25);
p1_grid = logspace(log10(1), log10(200), 25);
[J1m, J2m, J3m, NCFm, POLm] = deal(NaN(numel(p1_grid), numel(z1_grid)));
tic
for iz = 1:numel(z1_grid)
    for ip = 1:numel(p1_grid)
        if p1_grid(ip) <= 1.05*z1_grid(iz), continue, end
        Gd = c2d(lead(z1_grid(iz), p1_grid(ip)), dt, 'tustin');
        NCFm(ip, iz) = ncf(base7.*squeeze(freqresp(Gd, S.w_ncf)));
        r = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt);
        POLm(ip, iz) = r.max_pole; J1m(ip, iz) = r.J1; J2m(ip, iz) = r.J2; J3m(ip, iz) = r.J3;
    end
end
fprintf('C1 grid: %.1f s\n', toc);
feas = POLm < 1 & NCFm >= ncf_min;
cost = abs(J1m) + 1e-6*J2m; cost(~feas) = Inf;
[~, ib] = min(cost(:)); [ipb, izb] = ind2sub(size(cost), ib);
z1 = z1_grid(izb); p1 = p1_grid(ipb);
G1 = lead(z1, p1);
fprintf('C1: z1 %.3f Hz, p1 %.3f Hz, gain %.3f, J1 %.2f ms, J2 %.2f %%, NCF %.3f\n', ...
    z1, p1, p1/z1, J1m(ib), J2m(ib), NCFm(ib));

%% 3. C2 FAMILY: C2 = G1 * N(s), notch at f_c, depth 1/A_c, width from tau_b
notch = p3_notch(f_c, A_c, tau_b, dt);
for j = 1:numel(notch), notch(j).C2 = G1*notch(j).N; end
disp(struct2table(rmfield(notch, {'N', 'C2'})))

%% 4. SAVE
design = struct('f_c_hz', f_c, 'A_c', A_c, 'alpha', alpha, 'f_hz', f, 'A', A, ...
    'A_peak', A_peak, 'f_peak_hz', f_peak, 'A_id_validation', A_id, ...
    'prediction_check', pred, 'param_plant', par, 'kappa', S.kappa, 'pid', S.pid, 'dt', dt, ...
    'intensity', S.intensity, 'ncf_band_hz', S.ncf_band, 'ncf_min', ncf_min, ...
    'ncf_outer_initial', S.ncf_outer7, 'ncf_outer_damaged_validation', S.ncf_outer5, ...
    'outer_crossover_initial_hz', S.crossover7_hz, 'outer_crossover_damaged_validation_hz', S.crossover5_hz, ...
    'G1', struct('z1_hz', z1, 'p1_hz', p1, 'gain', p1/z1, 'tf', G1), ...
    'C1_grid', struct('z1_hz', z1_grid, 'p1_hz', p1_grid, 'J1_ms', J1m, 'J2_pct', J2m, ...
    'J3_pct', J3m, 'NCF_num', NCFm, 'max_abs_z_pole', POLm, 'stable', POLm < 1, 'feasible', feas), ...
    'notch', rmfield(notch, {'N', 'C2'}), 'C2_tf', {{notch.C2}});
save(fullfile(data_dir, 'design.mat'), 'design');

%% FIGURES
col.c0 = [0.5 0.5 0.5]; col.c1 = [0.565 0.082 0];
col.c2 = {[0.62 0.88 0.69], [0.224 0.749 0.369], [0 0.42 0.18]};
band = f(A(:, end) >= A_c/sqrt(2)); band = [min(band) max(band)];   % -3 dB band of A(f, 0.5)
fs_ax = 11;

% fig01: amplification
fig = figure('Color', 'w', 'Position', [100 100 760 460]);
a_show = [1 0.9 0.8 0.7 0.6 0.5];
shade = linspace(0.78, 0.12, numel(a_show));
for i = 1:numel(a_show)
    [~, k] = min(abs(alpha - a_show(i)));
    semilogx(f, A(:, k), '-', 'Color', shade(i)*[1 1 1], 'LineWidth', 1.6, ...
        'DisplayName', sprintf('\\alpha = %.1f (Paper 1 model)', a_show(i))); hold on
end
[~, k] = min(abs(alpha - 0.75));
semilogx(f, A(:, k), '-', 'Color', [0.45 0.45 0.45], 'LineWidth', 2.6, ...
    'DisplayName', sprintf('\\alpha = %.3f (model, k_{5k}/k_{7k})', alpha_v));
semilogx(f(f <= 80), A_id(f <= 80), 'k--', 'LineWidth', 2.4, ...
    'DisplayName', 'identified damaged |L_{5k}/L_{7k}| (validation)');
xline(f_c, ':', sprintf('f_c = %.1f Hz, A_c = %.1f', f_c, A_c), 'Color', col.c1, ...
    'LineWidth', 1.5, 'LabelVerticalAlignment', 'top', 'HandleVisibility', 'off', 'FontSize', fs_ax);
grid on; xlim([0.5 100]); ylim([0 max(14, 1.1*A_c)]);
xlabel('Frequency (Hz)'); ylabel('A(f,\alpha) = |L(\alpha)/L(1)|');
title('Outer controller open-loop amplification under stiffness degradation');
legend('Location', 'northwest', 'FontSize', 9); set(gca, 'FontSize', fs_ax);
exportgraphics(fig, fullfile(fig_dir, 'fig01_amplification.png'), 'Resolution', 200);

% fig02: compensator gain and delay vs damage band
fig = figure('Color', 'w', 'Position', [100 100 760 720]);
tl = tiledlayout(3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
fh = logspace(log10(0.5), 2, 2000)'; wh = 2*pi*fh;
resp = @(G) squeeze(freqresp(c2d(G, dt, 'tustin'), wh));
lines = {'C0 (no compensator)', tf(1), col.c0; ...
    sprintf('C1 lead (%.2f\\rightarrow%.1f Hz)', z1, p1), G1, col.c1};
for j = 1:numel(tau_b)
    lines(end+1, :) = {sprintf('C2, \\tau_b = %g ms', 1000*tau_b(j)), notch(j).C2, col.c2{j}};
end
g1 = resp(G1);
for p = 1:3
    ax = nexttile; hold(ax, 'on');
    yl = {[0.05 1.3*p1/z1], [-160 20], [-1 8.5]};
    patch(ax, band([1 2 2 1]), yl{p}([1 1 2 2]), [0.95 0.85 0.85], 'EdgeColor', 'none', ...
        'DisplayName', 'predicted damage band (A(f,0.5) \geq A_c/\surd2)');
    for j = 1:size(lines, 1)
        g = resp(lines{j, 2});
        y = {abs(g), -unwrap(angle(g))./wh*1000, -unwrap(angle(g./g1))./wh*1000};
        if p == 3 && j < 3, continue, end
        plot(ax, fh, y{p}, '-', 'Color', lines{j, 3}, 'LineWidth', 1.6, 'DisplayName', lines{j, 1});
    end
    set(ax, 'XScale', 'log', 'FontSize', fs_ax); grid(ax, 'on'); xlim(ax, [0.5 100]); ylim(ax, yl{p});
    if p == 1, set(ax, 'YScale', 'log'); ylabel(ax, '|G(j\omega)| (-)');
        legend(ax, 'Location', 'southeast', 'FontSize', 9);
    elseif p == 2, ylabel(ax, {'Equivalent delay', '-\angleG/\omega (ms)'});
        text(ax, 0.6, -15, 'negative = advance (lead)', 'FontSize', 9);
    else, ylabel(ax, {'Notch-added delay', '-\angle(C2/C1)/\omega (ms)'}); xlabel(ax, 'Frequency (Hz)');
        legend(ax, 'Location', 'northwest', 'FontSize', 9);
    end
end
title(tl, 'Compensator gain sits on the predicted damage band; the notch removes it', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig02_lead_gain_vs_damage_band.png'), 'Resolution', 200);

% fig03: C1 design maps
fig = figure('Color', 'w', 'Position', [100 100 1000 430]);
tl = tiledlayout(1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
maps = {abs(J1m), NCFm}; names = {'|J1| (ms), stable candidates (initial)', 'Numerical substructure loop NCF'};
J1plot = abs(J1m); J1plot(POLm >= 1) = NaN; maps{1} = J1plot;
for p = 1:2
    ax = nexttile;
    pcolor(ax, z1_grid, p1_grid, maps{p}); shading(ax, 'flat'); hold(ax, 'on');
    contour(ax, z1_grid, p1_grid, double(feas), [0.5 0.5], 'k-', 'LineWidth', 2);
    contour(ax, z1_grid, p1_grid, double(POLm < 1), [0.5 0.5], 'k:', 'LineWidth', 1.4);
    plot(ax, z1, p1, 'p', 'MarkerSize', 16, 'MarkerFaceColor', col.c1, 'MarkerEdgeColor', 'w');
    set(ax, 'XScale', 'log', 'YScale', 'log', 'FontSize', fs_ax, 'Layer', 'top'); colorbar(ax);
    xlabel(ax, 'Lead zero z_1 (Hz)'); ylabel(ax, 'Lead pole p_1 (Hz)'); title(ax, names{p});
    if p == 2, clim(ax, [0 0.6]); end
    legend(ax, {'', 'feasible boundary (stable, NCF \geq 0.4)', 'stability boundary', ...
        sprintf('chosen C1: z_1 %.2f, p_1 %.1f Hz', z1, p1)}, 'Location', 'southeast', 'FontSize', 9);
end
title(tl, 'C1 lead grid on the initial specimen (El Centro, time scale 1)', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig03_c1_design_map.png'), 'Resolution', 200);

% fig04: prediction check
fig = figure('Color', 'w', 'Position', [100 100 900 400]);
tl = tiledlayout(1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile; plot(ax, alpha, f_peak, '-', 'Color', [0.3 0.3 0.3], 'LineWidth', 2, ...
    'DisplayName', 'Paper 1 model (initial id., k\rightarrow\alphak)'); hold(ax, 'on');
plot(ax, alpha_v, f_id_pk, 'ks', 'MarkerSize', 10, 'MarkerFaceColor', 'k', ...
    'DisplayName', 'identified damaged peak, 20-70 Hz (validation)');
set(ax, 'XDir', 'reverse', 'FontSize', fs_ax); grid(ax, 'on');
xlabel(ax, 'Degradation factor \alpha'); ylabel(ax, 'Peak frequency (Hz)');
ylim(ax, [0 60]); legend(ax, 'Location', 'southwest', 'FontSize', 9);
ax = nexttile; semilogy(ax, alpha, A_peak, '-', 'Color', [0.3 0.3 0.3], 'LineWidth', 2, ...
    'DisplayName', 'Paper 1 model'); hold(ax, 'on');
plot(ax, alpha_v, A_id_pk, 'ks', 'MarkerSize', 10, 'MarkerFaceColor', 'k', ...
    'DisplayName', 'identified damaged peak (validation)');
plot(ax, alpha_v, A_id_pk/A_id_lf, 'ks', 'MarkerSize', 10, 'LineWidth', 1.5, ...
    'DisplayName', 'identified, normalized by its 1 Hz ratio');
set(ax, 'XDir', 'reverse', 'FontSize', fs_ax); grid(ax, 'on');
xlabel(ax, 'Degradation factor \alpha'); ylabel(ax, 'Peak amplification max_f A');
legend(ax, 'Location', 'northwest', 'FontSize', 9);
title(tl, 'Paper 1 prediction vs identified damaged plant', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig04_prediction_check.png'), 'Resolution', 200);
