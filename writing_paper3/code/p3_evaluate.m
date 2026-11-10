%% PAPER 3: EVALUATION OF C0, C1, C2 ON INITIAL AND IDENTIFIED DAMAGED (VALIDATION)
% Loads design.mat from p3_design. The damaged identification is used here
% for evaluation only. Units: dd/dm [mm], J1 [ms], J2/J3 [%], frequency [Hz].
% Set variant = 'matched' or 'gentle' (as p3_matched does) to evaluate delay-matched C2
% leads from data\<variant>.mat: writes fig05/07/09 with suffix _<variant>, an md
% section, and results.<variant>.
clearvars -except variant; close all; clc
if ~exist('variant', 'var'), variant = ''; end
matched = ~isempty(variant); sfx = ''; if matched, sfx = ['_' variant]; end
code_dir = fileparts(mfilename('fullpath')); root = fileparts(code_dir);
data_dir = fullfile(root, 'data'); fig_dir = fullfile(root, 'figures'); md_dir = fullfile(root, 'md');
addpath(code_dir)
S = p3_setup(); dt = S.dt;
load(fullfile(data_dir, 'design.mat'), 'design'); d = design;
G1 = d.G1.tf; f_c = d.f_c_hz; A_c = d.A_c; f_id = d.prediction_check.f_id_hz;
ncfr = @(L) min(abs(1 + L)./sqrt(2*(1 + abs(L).^2)));
resp = @(G) squeeze(freqresp(G, S.w_ncf));
tus = @(G) c2d(G, dt, 'tustin');
Rn = resp(-S.num_tf); B7 = Rn*S.k7.*resp(S.T7); B5 = Rn*S.k5.*resp(S.T5);   % num loop without G
spec = {"initial", S.T7, S.k7, B7, S.ncf_outer7; "damaged (validation)", S.T5, S.k5, B5, S.ncf_outer5};

col.c0 = [0.5 0.5 0.5]; col.c1 = [0.565 0.082 0]; col.blue = [0 0.486 0.659];
col.c2 = {[0.62 0.88 0.69], [0.224 0.749 0.369], [0 0.42 0.18]};
light = @(c) 1 - 0.45*(1 - c);
names = {'C0', 'C1', 'C2 \tau_b 1 ms', 'C2 \tau_b 2 ms', 'C2 \tau_b 4 ms'};
labels = {'C0', 'C1', 'C2 tau_b 1 ms', 'C2 tau_b 2 ms', 'C2 tau_b 4 ms'};
Gs = [{tf(1), G1}, d.C2_tf]; cols = [{col.c0, col.c1}, col.c2];
if matched
    load(fullfile(data_dir, [variant '.mat']), 'matched_design'); Gs(3:5) = matched_design.C2_tf;
    names(3:5) = strcat(names(3:5), [' ' variant]); labels(3:5) = strcat(labels(3:5), [' ' variant]);
    old = load(fullfile(data_dir, 'results.mat'), 'results'); old = old.results;
end
fs_ax = 11;

%% CASE TABLE
tab = table(); runs = cell(numel(Gs), 2);
for j = 1:numel(Gs)
    Gd = tus(Gs{j});
    for s = 1:2
        r = p3_hybrid(S.nm, spec{s, 2}, Gd, spec{s, 3}, S.ag, dt, 'force'); runs{j, s} = r;
        tab = [tab; table(string(labels{j}), spec{s, 1}, r.J1, r.J2, r.J3, spec{s, 5}, ...
            ncfr(spec{s, 4}.*resp(Gd)), r.max_pole, r.stable, 'VariableNames', ...
            {'Case', 'Specimen', 'J1_ms', 'J2_pct', 'J3_pct', 'NCF_outer', 'NCF_num', ...
            'MaxAbsZPole', 'Stable'})]; %#ok<AGROW>
    end
end
disp(tab)
yn = {'no', 'yes'}; fmt = @(x) strrep(sprintf('%.2f', x), 'NaN', 'diverged');
md = ["# Paper 3 case table (El Centro, intensity 0.2, time scale 1)", "", ...
    sprintf("Controller: kappa = %.4f, P %.4g, I %.4g, D %.4g, N 512 (fixed). Outer loop crossover %.2f Hz (initial). Damaged = identified 5k plant, validation only. J1-J3 on raw dm vs d_n before G.", ...
    S.kappa, S.pid.P, S.pid.I, S.pid.D, S.crossover7_hz), "", ...
    "| Case | Specimen | J1 (ms) | J2 (%) | J3 (%) | Outer loop NCF | Num. loop NCF | max abs z | Stable |", ...
    "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"];
for i = 1:height(tab)
    md(end+1) = sprintf("| %s | %s | %s | %s | %s | %.3f | %.3f | %.5f | %s |", tab.Case(i), ...
        tab.Specimen(i), fmt(tab.J1_ms(i)), fmt(tab.J2_pct(i)), fmt(tab.J3_pct(i)), ...
        tab.NCF_outer(i), tab.NCF_num(i), tab.MaxAbsZPole(i), yn{tab.Stable(i) + 1}); %#ok<SAGROW>
end
if matched
    prev = readlines(fullfile(md_dir, 'results_table.md')); head = "## " + matched_design.section;
    k = find(prev == head, 1);
    if ~isempty(k)
        e = find(startsWith(prev(k+1:end), "## "), 1); if isempty(e), e = numel(prev) - k + 1; end
        prev(k:k+e-1) = [];
    end
    lt = matched_design.leads;
    md = [prev(:)', head, "", sprintf("C2 leads re-tuned on the initial plant so initial J1 matches C1 (%.2f ms, within one sample); notches unchanged. Selection: %s", matched_design.J1_target_ms, matched_design.rule_text), ...
        arrayfun(@(i) sprintf("- tau_b %g ms: z1 %.3f Hz, p1 %.3f Hz, gain %.3f", lt.tau_b_ms(i), lt.z1_hz(i), lt.p1_hz(i), lt.gain(i)), 1:height(lt)), "", md(5:end), ""];
end
writelines(md, fullfile(md_dir, 'results_table.md'));

% fig05: grouped bars
fig = figure('Color', 'w', 'Position', [100 100 1000 420]);
tl = tiledlayout(1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
vals = {reshape(tab.J1_ms, 2, [])', reshape(tab.NCF_num, 2, [])'};
ylab = {'J1 delay (ms)', 'Numerical substructure loop NCF'};
for p = 1:2
    ax = nexttile; v = vals{p}; b = bar(ax, v, 'grouped'); hold(ax, 'on');
    b(1).FaceColor = 'flat'; b(2).FaceColor = 'flat'; b(2).LineStyle = '--'; b(2).LineWidth = 1.2;
    b(1).CData = vertcat(cols{:}); b(2).CData = cell2mat(cellfun(light, cols(:), 'UniformOutput', false));
    for s = 1:2
        x = b(s).XEndPoints; y = v(:, s)';
        txt = arrayfun(@(q) fmt(q), y, 'UniformOutput', false);
        if p == 2, txt = arrayfun(@(q) sprintf('%.3f', q), y, 'UniformOutput', false); end
        if p == 2 && s == 2, u = ~tab.Stable(2:2:end)'; txt(u) = strcat(txt(u), ' (unstable)'); end
        y(isnan(y)) = 0; text(ax, x, y, txt, 'HorizontalAlignment', 'center', ...
            'VerticalAlignment', 'bottom', 'FontSize', 8);
    end
    if p == 2, yline(ax, 0.4, 'k:', 'NCF 0.4', 'LineWidth', 1.4, 'LabelHorizontalAlignment', 'left'); end
    set(ax, 'XTickLabel', names, 'FontSize', fs_ax); grid(ax, 'on'); ylabel(ax, ylab{p}); ylim(ax, [0 1.35*max(v(:))]);
    legend(ax, b, {'initial (solid edge)', 'damaged, validation (light, dashed edge)'}, ...
        'Location', 'northeast', 'FontSize', 9);
end
title(tl, 'Case comparison: initial vs identified damaged (validation)', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, ['fig05_case_table' sfx '.png']), 'Resolution', 200);

if ~matched
%% fig06: NUMERICAL LOOP NCF VS ALPHA (Paper 1 model: H7 * Hp(alpha)/Hp(1), k -> alpha k)
alpha = d.alpha; [~, den1] = tfdata(p3_param_plant(S.par, 1), 'v');
[ncf_a, pol_a] = deal(NaN(numel(alpha), numel(Gs))); [ncf_out_a, st_out_a] = deal(NaN(numel(alpha), 1));
for i = 1:numel(alpha)
    [~, dena] = tfdata(p3_param_plant(S.par, alpha(i)), 'v');
    Ha = c2d(ss(zpk(S.H7c)*zpk(tf(den1, dena))), dt, 'zoh'); La = S.C*Ha; Ta = feedback(ss(La), 1);
    [~, ~, ncf_out_a(i)] = custom_stability_margins(La, S.ncf_band); st_out_a(i) = isstable(Ta);
    Ba = Rn*alpha(i)*S.k7.*resp(Ta);
    for j = 1:numel(Gs)
        Gd = tus(Gs{j}); ncf_a(i, j) = ncfr(Ba.*resp(Gd));
        r = p3_hybrid(S.nm, Ta, Gd, alpha(i)*S.k7, S.ag, dt, false); pol_a(i, j) = r.max_pole;
    end
end
fig = figure('Color', 'w', 'Position', [100 100 1000 560]);
tl = tiledlayout(1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile; hold(ax, 'on');
for j = 1:numel(Gs)
    plot(ax, alpha, ncf_a(:, j), '-', 'Color', cols{j}, 'LineWidth', 1.8, 'DisplayName', [names{j} ' (Paper 1 model)']);
    u = pol_a(:, j) >= 1;
    plot(ax, alpha(u), ncf_a(u, j), 'x', 'Color', cols{j}, 'MarkerSize', 8, 'LineWidth', 1.5, 'HandleVisibility', 'off');
    plot(ax, S.alpha_v, tab.NCF_num(2*j), 's', 'MarkerSize', 10, 'MarkerFaceColor', cols{j}, ...
        'MarkerEdgeColor', 'k', 'DisplayName', [names{j} ' identified 5k (validation)']);
end
yline(ax, 0.4, 'k:', 'LineWidth', 1.4, 'HandleVisibility', 'off');
set(ax, 'XDir', 'reverse', 'FontSize', fs_ax); grid(ax, 'on'); xlim(ax, [0.5 1]);
xlabel(ax, 'Degradation factor \alpha'); ylabel(ax, 'Numerical substructure loop NCF');
title(ax, 'Numerical substructure loop (x = coupled loop unstable)');
legend(ax, 'Location', 'southoutside', 'FontSize', 8, 'NumColumns', 2);
ax = nexttile; plot(ax, alpha, ncf_out_a, 'k-', 'LineWidth', 1.8, 'DisplayName', 'Paper 1 model'); hold(ax, 'on');
u = st_out_a == 0; plot(ax, alpha(u), ncf_out_a(u), 'kx', 'MarkerSize', 9, 'LineWidth', 1.5, 'DisplayName', 'outer loop unstable');
plot(ax, S.alpha_v, S.ncf_outer5, 'ks', 'MarkerSize', 10, 'MarkerFaceColor', 'k', 'DisplayName', 'identified 5k (validation)');
yline(ax, 0.4, 'k:', 'LineWidth', 1.4, 'HandleVisibility', 'off');
set(ax, 'XDir', 'reverse', 'FontSize', fs_ax); grid(ax, 'on'); xlim(ax, [0.5 1]);
xlabel(ax, 'Degradation factor \alpha'); ylabel(ax, 'Outer controller loop NCF');
title(ax, 'Outer controller loop (same for all cases)'); legend(ax, 'Location', 'southwest', 'FontSize', 9);
title(tl, 'Stability margin vs predicted stiffness degradation', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig06_ncf_vs_alpha.png'), 'Resolution', 200);

end
%% fig07: PARETO, initial J1 vs damaged numerical NCF (validation)
g = d.C1_grid;
if matched
    pr = old.pareto; [xL, yL, sL, fL, xN, yN, sN, fN] = deal(pr.lead_J1_ms, pr.lead_ncf_damaged, ...
        pr.lead_damaged_stable, pr.lead_feasible_initial, pr.notch_J1_ms, pr.notch_ncf_damaged, ...
        pr.notch_damaged_stable, pr.notch_feasible_initial);
else [Z, P] = meshgrid(g.z1_hz, g.p1_hz);
idx = find(g.stable); notch2 = d.notch(2);
N2 = tf([1 2*notch2.zeta_z*2*pi*f_c (2*pi*f_c)^2], [1 2*notch2.zeta_p*2*pi*f_c (2*pi*f_c)^2]);
lead = @(z, p) tf((p/z)*[1 2*pi*z], [1 2*pi*p]);
[yL, xN, yN] = deal(NaN(numel(idx), 1)); [sL, sN, fN] = deal(false(numel(idx), 1));
for q = 1:numel(idx)
    Gl = lead(Z(idx(q)), P(idx(q)));
    for m = 1:2
        Gd = tus(Gl); if m == 2, Gd = tus(Gl*N2); end
        r5 = p3_hybrid(S.nm, S.T5, Gd, S.k5, S.ag, dt, false); y = ncfr(B5.*resp(Gd))*r5.stable;
        if m == 1, yL(q) = y; sL(q) = r5.stable;
        else
            r7 = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt); xN(q) = r7.J1; yN(q) = y; sN(q) = r5.stable;
            fN(q) = r7.stable && ncfr(B7.*resp(Gd)) >= d.ncf_min;
        end
    end
end
xL = g.J1_ms(idx); fL = g.feasible(idx);
end
front = @(x, y) paretoFront(x, y);
fig = figure('Color', 'w', 'Position', [100 100 820 520]); ax = axes(fig); hold(ax, 'on');
scatter(ax, xL(~fL), yL(~fL), 14, col.c0, 'filled', 'DisplayName', 'lead only, NCF_{init} < 0.4');
scatter(ax, xL(fL), yL(fL), 18, col.c1, 'filled', 'DisplayName', 'lead only, feasible on initial');
scatter(ax, xN(fN), yN(fN), 18, col.c2{1}, 'filled', 'MarkerEdgeColor', col.c2{3}, ...
    'DisplayName', 'lead \times notch (f_c, \tau_b 2 ms), feasible on initial');
[fx, fy] = front(xL, yL); plot(ax, fx, fy, '-', 'Color', col.c1, 'LineWidth', 2, 'DisplayName', 'lead-only front (all stable)');
[fx, fy] = front(xL(fL), yL(fL)); plot(ax, fx, fy, '--', 'Color', col.c1, 'LineWidth', 1.6, 'DisplayName', 'lead-only front (feasible on initial)');
[fx, fy] = front(xN(fN), yN(fN)); plot(ax, fx, fy, '-', 'Color', col.c2{3}, 'LineWidth', 2, 'DisplayName', 'lead \times notch front (feasible on initial)');
yc = tab.NCF_num.*tab.Stable;   % damaged-unstable cases at NCF 0, as the clouds
plot(ax, tab.J1_ms(3), yc(4), 'p', 'MarkerSize', 16, 'MarkerFaceColor', col.c1, 'MarkerEdgeColor', 'k', 'DisplayName', 'C1');
for j = 3:5
    plot(ax, tab.J1_ms(2*j-1), yc(2*j), 'o', 'MarkerSize', 11, 'MarkerFaceColor', cols{j}, ...
        'MarkerEdgeColor', 'k', 'LineWidth', 1.2, 'DisplayName', names{j});
end
if matched
    yo = old.table.NCF_num.*old.table.Stable;
    for j = 3:5
        plot(ax, old.table.J1_ms(2*j-1), yo(2*j), 'o', 'MarkerSize', 9, 'MarkerEdgeColor', cols{j}, ...
            'LineWidth', 1.5, 'DisplayName', [strrep(names{j}, [' ' variant], '') ' (C1 lead, unmatched)']);
    end
end
plot(ax, tab.J1_ms(1), yc(2), 'd', 'MarkerSize', 11, 'MarkerFaceColor', col.c0, 'MarkerEdgeColor', 'k', 'DisplayName', 'C0');
grid(ax, 'on'); set(ax, 'FontSize', fs_ax); xlim(ax, [0 max(xL)*1.02]);
xlabel(ax, 'J1 on the initial specimen (ms)'); ylabel(ax, 'Numerical loop NCF on identified damaged (validation)');
title(ax, {'Initial delay vs damaged margin', '(damaged-unstable candidates plotted at NCF 0)'});
legend(ax, 'Location', 'eastoutside', 'FontSize', 8);
exportgraphics(fig, fullfile(fig_dir, ['fig07_pareto' sfx '.png']), 'Resolution', 200);

if ~matched
%% fig08: NOTCH CENTER SENSITIVITY (tau_b = 2 ms, depth 1/A_c, lead G1)
fn = 20:1:70; [J1f, n7f, n5f, s5f] = deal(NaN(size(fn)));
for i = 1:numel(fn)
    nt = p3_notch(fn(i), A_c, 2e-3, dt); Gd = tus(G1*nt.N);
    r7 = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt); r5 = p3_hybrid(S.nm, S.T5, Gd, S.k5, S.ag, dt, false);
    J1f(i) = r7.J1; n7f(i) = ncfr(B7.*resp(Gd)); n5f(i) = ncfr(B5.*resp(Gd)); s5f(i) = r5.stable;
end
fig = figure('Color', 'w', 'Position', [100 100 800 600]);
tl = tiledlayout(2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
ax = nexttile; hold(ax, 'on');
plot(ax, fn, n7f, '-', 'Color', col.c2{2}, 'LineWidth', 2, 'DisplayName', 'C2 initial');
plot(ax, fn, n5f, '--', 'Color', col.c2{2}, 'LineWidth', 2, 'DisplayName', 'C2 damaged (validation)');
plot(ax, fn(~s5f), n5f(~s5f), 'x', 'Color', col.c2{3}, 'MarkerSize', 9, 'LineWidth', 1.5, 'DisplayName', 'damaged coupled loop unstable');
yline(ax, tab.NCF_num(3), '-', 'C1 initial', 'Color', col.c1, 'LineWidth', 1.2, 'HandleVisibility', 'off');
yline(ax, tab.NCF_num(4), '--', 'C1 damaged', 'Color', col.c1, 'LineWidth', 1.2, 'HandleVisibility', 'off');
yline(ax, 0.4, 'k:', 'LineWidth', 1.2, 'HandleVisibility', 'off');
ylabel(ax, 'Numerical loop NCF'); legend(ax, 'Location', 'best', 'FontSize', 9);
ax2 = nexttile; hold(ax2, 'on');
plot(ax2, fn, J1f, '-', 'Color', col.c2{2}, 'LineWidth', 2, 'DisplayName', 'C2 initial');
yline(ax2, tab.J1_ms(3), '-', 'C1 initial', 'Color', col.c1, 'LineWidth', 1.2, 'HandleVisibility', 'off');
ylabel(ax2, 'J1 initial (ms)'); xlabel(ax2, 'Notch center frequency (Hz)');
for a = [ax ax2]
    xline(a, f_c, '-', sprintf('Paper 1 f_c %.1f Hz', f_c), 'Color', col.c1, 'LineWidth', 1.4, 'HandleVisibility', 'off');
    xline(a, f_id, 'k--', sprintf('identified 5k peak %.0f Hz (validation)', f_id), 'LineWidth', 1.6, 'HandleVisibility', 'off');
    grid(a, 'on'); set(a, 'FontSize', fs_ax);
end
title(tl, 'Notch center sensitivity (\tau_b = 2 ms, depth 1/A_c, lead C1)', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig08_notch_center_sensitivity.png'), 'Resolution', 200);

end
%% fig09: TIME HISTORIES, C1 and C2 tau_b 2 ms
sel = [2 4]; t = S.t;
if strcmp(variant, 'gentle')   % C1 vs the damaged-stable C2 with smallest tau_b, else tau_b 4 ms
    j2 = 2 + find(tab.Stable(6:2:10), 1); if isempty(j2), j2 = 5; end; sel = [2 j2];
end
[~, k] = max(abs(runs{2, 1}.dd)); win = t(k) + [-1 1.5];
fig = figure('Color', 'w', 'Position', [100 100 1200 900]);
tl = tiledlayout(4, 3, 'TileSpacing', 'compact', 'Padding', 'compact');
lim = 3*max(abs(runs{2, 1}.dd));
for j = sel
    for s = 1:2
        r = runs{j, s}; n = numel(t); note = '';
        e = find(abs(r.dm) > lim, 1);
        if ~r.stable && ~isempty(e), n = e; note = sprintf(' DIVERGED at %.2f s', t(e)); end
        ls = '-'; if s == 2, ls = '--'; end
        lbl = sprintf('%s, %s%s', labels{j}, spec{s, 1}, note);
        for p = 1:3
            ax = nexttile; hold(ax, 'on');
            if p < 3
                plot(ax, t(1:n), r.dd(1:n), 'k--', 'LineWidth', 2.2, 'DisplayName', 'd_n desired');
                plot(ax, t(1:n), r.dm(1:n), ls, 'Color', col.blue, 'LineWidth', 1.0, 'DisplayName', 'dm measured');
                ylabel(ax, 'mm');
            else
                plot(ax, t(1:n), r.dm(1:n) - r.dd(1:n), ls, 'Color', cols{j}, 'LineWidth', 1.0, 'DisplayName', 'dm - d_n');
                ylabel(ax, 'error (mm)');
            end
            if p == 2, xlim(ax, win); else, xlim(ax, [0 t(end)]); end
            grid(ax, 'on'); set(ax, 'FontSize', 9);
            if p == 1, title(ax, lbl, 'FontSize', 10); legend(ax, 'Location', 'northeast', 'FontSize', 8); end
            if p == 2, title(ax, 'zoom: strongest motion', 'FontSize', 10); end
            if p == 3, title(ax, strrep(sprintf('tracking error, J2 %.2f %%', r.J2), 'NaN %', 'n/a (diverged)'), 'FontSize', 10); end
        end
    end
end
xlabel(tl, 'Time (s)'); title(tl, 'El Centro, time scale 1: desired d_n vs measured dm', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, ['fig09_time_histories' sfx '.png']), 'Resolution', 200);

if ~matched
%% fig10: CLOSED-LOOP T*G (d_n -> dm)
fh = logspace(log10(0.5), 2, 2000)'; wh = 2*pi*fh;
fig = figure('Color', 'w', 'Position', [100 100 800 650]);
tl = tiledlayout(2, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
ax1 = nexttile; ax2 = nexttile; hold([ax1 ax2], 'on');
for j = [1 2 4]
    for s = 1:2
        h = squeeze(freqresp(spec{s, 2}*tus(Gs{j}), wh)); ls = '-'; if s == 2, ls = '--'; end
        nm_ = sprintf('%s, %s', names{j}, spec{s, 1});
        plot(ax1, fh, abs(h), ls, 'Color', cols{j}, 'LineWidth', 1.6, 'DisplayName', nm_);
        plot(ax2, fh, -unwrap(angle(h))./wh*1000, ls, 'Color', cols{j}, 'LineWidth', 1.6, 'DisplayName', nm_);
    end
end
set([ax1 ax2], 'XScale', 'log', 'FontSize', fs_ax); set(ax1, 'YScale', 'log'); grid([ax1 ax2], 'on');
xlim([ax1 ax2], [0.5 100]); ylim(ax2, [-20 120]);
ylabel(ax1, '|T G| (d_n \rightarrow dm)'); ylabel(ax2, 'Phase delay -\angle(TG)/\omega (ms)');
xlabel(ax2, 'Frequency (Hz)'); legend(ax1, 'Location', 'southwest', 'FontSize', 8, 'NumColumns', 2);
title(tl, 'Closed-loop d_n \rightarrow dm (solid initial, dashed identified damaged, validation)', 'FontSize', 12);
exportgraphics(fig, fullfile(fig_dir, 'fig10_bode.png'), 'Resolution', 200);

end
%% SAVE
if matched
    results = old; results.(variant) = struct('rule', matched_design.rule_text, 'table', tab, 'leads', matched_design.leads, ...
        'J1_target_ms', matched_design.J1_target_ms);
    save(fullfile(data_dir, 'results.mat'), 'results'); return
end
results = struct('table', tab, 'kappa', S.kappa, 'pid', S.pid, 'crossover_initial_hz', S.crossover7_hz, ...
    'ncf_outer_initial', S.ncf_outer7, 'ncf_outer_damaged_validation', S.ncf_outer5, ...
    'ncf_vs_alpha', struct('alpha', alpha, 'cases', {labels}, 'ncf_num', ncf_a, 'max_abs_z_pole', pol_a, 'ncf_outer', ncf_out_a, 'outer_stable', st_out_a), ...
    'pareto', struct('lead_J1_ms', xL, 'lead_ncf_damaged', yL, 'lead_damaged_stable', sL, 'lead_feasible_initial', fL, ...
    'notch_J1_ms', xN, 'notch_ncf_damaged', yN, 'notch_damaged_stable', sN, 'notch_feasible_initial', fN), ...
    'center_sweep', struct('f_n_hz', fn, 'J1_initial_ms', J1f, 'ncf_initial', n7f, 'ncf_damaged', n5f, 'damaged_stable', s5f));
save(fullfile(data_dir, 'results.mat'), 'results');

function [fx, fy] = paretoFront(x, y)
% Upper-left front: max y for J1 <= x. NaN entries dropped.
ok = ~isnan(x) & ~isnan(y); [fx, o] = sort(x(ok)); fy = cummax(y(o));
keep = [true; diff(fy) > 0]; fx = fx(keep); fy = fy(keep);
fx = [fx(:)'; fx(:)']; fx = fx(:); fy = [fy(:)'; fy(:)']; fy = fy(:);
fx = fx(2:end); fy = fy(1:end-1);   % staircase
end
