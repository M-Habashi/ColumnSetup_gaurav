%% PAPER 3: DELAY-MATCHED C2 (equal initial J1 to C1)
% For each C2 notch (fixed: f_c, zeta_z, zeta_p), re-tune the lead (z1, p1) on the
% INITIAL plant so initial J1 = J1(C1) within one sample (stable required), then pick
% by rule (initial-plant data only):
%   rule = 'ncf'    (stage 3, default): highest initial numerical substructure NCF -> variant 'matched'
%   rule = 'gentle' (stage 4): lowest lead gain p1/z1, tie-break J1 closest, then highest NCF
% The candidate grid is simulated once and reused from data\matched.mat (delete it to re-simulate).
% Then evaluates with p3_evaluate (variant mode). Units: frequency [Hz], J1 [ms].
clearvars -except rule; close all; clc
if ~exist('rule', 'var'), rule = 'ncf'; end
variant = 'matched'; if strcmp(rule, 'gentle'), variant = 'gentle'; end
code_dir = fileparts(mfilename('fullpath')); root = fileparts(code_dir);
data_dir = fullfile(root, 'data'); fig_dir = fullfile(root, 'figures');
addpath(code_dir)
S = p3_setup(); dt = S.dt;
load(fullfile(data_dir, 'design.mat'), 'design'); d = design;
ncfr = @(L) min(abs(1 + L)./sqrt(2*(1 + abs(L).^2)));
resp = @(G) squeeze(freqresp(G, S.w_ncf));
tus = @(G) c2d(G, dt, 'tustin');
lead = @(z, p) tf((p/z)*[1 2*pi*z], [1 2*pi*p]);
B7 = squeeze(freqresp(-S.num_tf, S.w_ncf))*S.k7.*resp(S.T7);

r1 = p3_hybrid(S.nm, S.T7, tus(d.G1.tf), S.k7, S.ag, dt); J1t = r1.J1;
tol = 1000*dt + 1e-9;                                  % one sample [ms]
notch = p3_notch(d.f_c_hz, d.A_c, [d.notch.tau_b_ms]/1000, dt);
if ~isfile(fullfile(data_dir, 'matched.mat'))          % delete matched.mat to re-simulate the grid
    zg =logspace(log10(0.4), log10(5), 40); pg = logspace(log10(2), log10(80), 40);
    grids = cell(1, numel(notch));
    for j = 1:numel(notch)
        [J1g, NCFg] = deal(NaN(numel(pg), numel(zg))); STg = false(numel(pg), numel(zg));
        for iz = 1:numel(zg)
            for ip = 1:numel(pg)
                if pg(ip) <= 1.05*zg(iz), continue, end
                Gd = tus(lead(zg(iz), pg(ip))*notch(j).N);
                r = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt);
                J1g(ip, iz) = r.J1; STg(ip, iz) = r.stable; NCFg(ip, iz) = ncfr(B7.*resp(Gd));
            end
        end
        grids{j} = struct('J1_ms', J1g, 'NCF_num', NCFg, 'stable', STg);
    end
else
    m = load(fullfile(data_dir, 'matched.mat'), 'matched_design');
    zg = m.matched_design.z1_grid_hz; pg = m.matched_design.p1_grid_hz; grids = m.matched_design.grids;
end
[Zg, Pg] = meshgrid(zg, pg); gain_g = Pg./Zg;
leads = table(); C2_tf = cell(1, numel(notch));
for j = 1:numel(notch)
    g = grids{j}; err = abs(g.J1_ms - J1t); err(~g.stable | isnan(err)) = Inf;
    ok = err <= tol; reached = any(ok(:));
    if ~reached, ok = err == min(err(:)); end           % closest J1 if no match
    i_ok = find(ok);
    if strcmp(rule, 'ncf')
        [~, q] = max(g.NCF_num(i_ok));
    else
        [~, o] = sortrows([gain_g(i_ok), err(i_ok), -g.NCF_num(i_ok)]); q = o(1);
    end
    ib = i_ok(q); [ip, iz] = ind2sub(size(err), ib);
    C2_tf{j} = lead(zg(iz), pg(ip))*notch(j).N;
    leads = [leads; table(notch(j).tau_b_ms, zg(iz), pg(ip), pg(ip)/zg(iz), g.J1_ms(ib), g.NCF_num(ib), ...
        reached, nnz(ok), 'VariableNames', {'tau_b_ms', 'z1_hz', 'p1_hz', 'gain', 'J1_ms', ...
        'NCF_num_initial', 'matched', 'n_candidates'})]; %#ok<AGROW>
end
fprintf('C1 J1 target %.2f ms, rule %s\n', J1t, rule); disp(leads)
rule_text = "highest initial numerical substructure loop NCF.";
section = "Delay-matched";
if strcmp(rule, 'gentle')
    rule_text = "lowest lead gain p1/z1 (tie-break: J1 closest to target, then highest initial numerical NCF).";
    section = "Delay-matched, lowest lead gain";
end
matched_design = struct('J1_target_ms', J1t, 'rule', rule, 'rule_text', rule_text, 'section', section, ...
    'leads', leads, 'C2_tf', {C2_tf}, 'z1_grid_hz', zg, 'p1_grid_hz', pg, 'grids', {grids}, ...
    'notch', rmfield(notch, 'N'));
save(fullfile(data_dir, [variant '.mat']), 'matched_design');

%% fig02_<variant>: compensator gain and delay vs predicted damage band
A = d.A; band = d.f_hz(A(:, end) >= d.A_c/sqrt(2)); band = [min(band) max(band)];
col.c0 = [0.5 0.5 0.5]; col.c1 = [0.565 0.082 0];
col.c2 = {[0.62 0.88 0.69], [0.224 0.749 0.369], [0 0.42 0.18]};
fh = logspace(log10(0.5), 2, 2000)'; wh = 2*pi*fh; rs = @(G) squeeze(freqresp(tus(G), wh));
lines = {'C0 (no compensator)', tf(1), col.c0; ...
    sprintf('C1 lead (%.2f\\rightarrow%.2f Hz)', d.G1.z1_hz, d.G1.p1_hz), d.G1.tf, col.c1};
for j = 1:numel(notch)
    lines(end+1, :) = {sprintf(['C2 ' variant ', \\tau_b = %g ms (lead %.2f\\rightarrow%.1f Hz)'], ...
        leads.tau_b_ms(j), leads.z1_hz(j), leads.p1_hz(j)), C2_tf{j}, col.c2{j}}; %#ok<SAGROW>
end
g1 = rs(d.G1.tf);
fig = figure('Color', 'w', 'Position', [100 100 760 720]);
tl = tiledlayout(3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
for p = 1:3
    ax = nexttile; hold(ax, 'on');
    yl = {[0.05 1.3*max([leads.gain; d.G1.gain])], [-160 20], [-15 15]};
    patch(ax, band([1 2 2 1]), yl{p}([1 1 2 2]), [0.95 0.85 0.85], 'EdgeColor', 'none', ...
        'DisplayName', 'predicted damage band (A(f,0.5) \geq A_c/\surd2)');
    for j = 1:size(lines, 1)
        g = rs(lines{j, 2});
        y = {abs(g), -unwrap(angle(g))./wh*1000, -unwrap(angle(g./g1))./wh*1000};
        if p == 3 && j < 3, continue, end
        plot(ax, fh, y{p}, '-', 'Color', lines{j, 3}, 'LineWidth', 1.6, 'DisplayName', lines{j, 1});
    end
    set(ax, 'XScale', 'log', 'FontSize', 11); grid(ax, 'on'); xlim(ax, [0.5 100]); ylim(ax, yl{p});
    if p == 1, set(ax, 'YScale', 'log'); ylabel(ax, '|G(j\omega)| (-)');
        legend(ax, 'Location', 'southeast', 'FontSize', 8);
    elseif p == 2, ylabel(ax, {'Equivalent delay', '-\angleG/\omega (ms)'});
        text(ax, 0.6, -15, 'negative = advance (lead)', 'FontSize', 9);
    else, ylabel(ax, {'Delay relative to C1', '-\angle(C2/C1)/\omega (ms)'}); xlabel(ax, 'Frequency (Hz)');
        yline(ax, 0, 'k:', 'HandleVisibility', 'off'); legend(ax, 'Location', 'northwest', 'FontSize', 8);
    end
end
title(tl, sprintf('%s C2: lead re-tuned to C1''s initial J1, notch unchanged', section), 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, ['fig02_lead_gain_vs_damage_band_' variant '.png']), 'Resolution', 200);

%% EVALUATE (fig05/07/09 _<variant>, results.<variant>, md section)
p3_evaluate
