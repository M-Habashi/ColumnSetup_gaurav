%% PAPER 3: PRESENTATION FIGURES, Lead (C1) vs Lead + notch (C2 = gentle, tau_b 4 ms)
% Plotting only: designs from design.mat / gentle.mat, metrics from results.mat.
% Damaged = identified 5k plant (validation). Units: mm, ms, Hz, dB, deg.
clear; close all; clc
code_dir = fileparts(mfilename('fullpath')); root = fileparts(code_dir);
data_dir = fullfile(root, 'data'); fig_dir = fullfile(root, 'figures');
addpath(code_dir)
S = p3_setup(); dt = S.dt;
load(fullfile(data_dir, 'design.mat'), 'design'); d = design;
load(fullfile(data_dir, 'gentle.mat'), 'matched_design'); gm = matched_design;
load(fullfile(data_dir, 'results.mat'), 'results');
tus = @(G) c2d(G, dt, 'tustin');
resp = @(G) squeeze(freqresp(G, S.w_ncf)); ncfr = @(L) min(abs(1 + L)./sqrt(2*(1 + abs(L).^2)));
G = {d.G1.tf, gm.C2_tf{3}}; nm = {'Lead (C1)', 'Lead + notch (C2)'};
red = [0.565 0.082 0]; blue = [0 0.486 0.659]; c = {red, blue};
lr = 1 - 0.55*(1 - red); lb = 1 - 0.55*(1 - blue);
T = {S.T7, S.T5}; K = [S.k7 S.k5]; ls = {'-', '--'}; spn = {'initial', 'damaged'};
f_n = d.f_c_hz; band = [35 80]; fs = 15; lw = 2.5;
sty = @(ax) set(ax, 'FontSize', fs, 'LineWidth', 1.2, 'Box', 'on');

%% pres1: transfer functions
fh = logspace(log10(0.5), 2, 2000)'; wh = 2*pi*fh;
fr = @(H) squeeze(freqresp(H, wh)); db = @(h) 20*log10(abs(h)); ph = @(h) rad2deg(unwrap(angle(h)));
fig = figure('Color', 'w', 'Position', [50 50 1500 760]);
tl = tiledlayout(2, 3, 'TileSpacing', 'compact', 'Padding', 'compact');
ttl = {'Actuator loop H_{cl}', 'Compensator G', 'G \cdot H_{cl}  (d_n \rightarrow dm)'};
ax = gobjects(2, 3); hl = gobjects(0);
for col = 1:3
    for row = 1:2
        ax(row, col) = nexttile(tl, (row - 1)*3 + col); hold(ax(row, col), 'on');
    end
end
for row = 1:2
    q = {db, ph}; q = q{row};
    for s = 1:2
        h = plot(ax(row, 1), fh, q(fr(T{s})), ls{s}, 'Color', 'k', 'LineWidth', lw);
        if row == 1, hl(end+1) = h; h.DisplayName = ['H_{cl} ' spn{s}]; end %#ok<SAGROW>
    end
    for j = 1:2
        plot(ax(row, 2), fh, q(fr(tus(G{j}))), '-', 'Color', c{j}, 'LineWidth', lw);
        for s = 1:2
            h = plot(ax(row, 3), fh, q(fr(T{s}*tus(G{j}))), ls{s}, 'Color', c{j}, 'LineWidth', lw);
            if row == 1, hl(end+1) = h; h.DisplayName = [nm{j} ', ' spn{s}]; end %#ok<SAGROW>
        end
    end
end
for a = ax(:)'
    yl = ylim(a);
    patch(a, band([1 2 2 1]), yl([1 1 2 2]), [0.88 0.88 0.88], 'EdgeColor', 'none', 'HandleVisibility', 'off');
    xline(a, f_n, '-', 'Color', [0.35 0.35 0.35], 'LineWidth', 1, 'HandleVisibility', 'off');
    set(a, 'XScale', 'log', 'Layer', 'top', 'Children', flipud(a.Children)); xlim(a, [0.5 100]); ylim(a, yl);
    grid(a, 'on'); sty(a);
end
for col = 1:3, title(ax(1, col), ttl{col}, 'FontWeight', 'normal'); xlabel(ax(2, col), 'Frequency (Hz)'); end
ylabel(ax(1, 1), 'Magnitude (dB)'); ylabel(ax(2, 1), 'Phase (deg)');
hp = patch(ax(1, 1), NaN, NaN, [0.88 0.88 0.88], 'EdgeColor', 'none', 'DisplayName', 'damage amplification (35-80 Hz)');
hn = plot(ax(1, 1), NaN, NaN, '-', 'Color', [0.35 0.35 0.35], 'LineWidth', 1, 'DisplayName', sprintf('notch %.1f Hz', f_n));
lg = legend(ax(1, 1), [hl hp hn], 'NumColumns', 4, 'FontSize', fs - 1); lg.Layout.Tile = 'south';
exportgraphics(fig, fullfile(fig_dir, 'pres1_transfer_functions.png'), 'Resolution', 200);

%% pres2: time histories
t = S.t; run = cell(2, 2);
for j = 1:2, for s = 1:2, run{j, s} = p3_hybrid(S.nm, T{s}, tus(G{j}), K(s), S.ag, dt, 'force'); end, end
fig = figure('Color', 'w', 'Position', [50 50 1500 760]);
tl = tiledlayout(2, 2, 'TileSpacing', 'compact', 'Padding', 'compact');
for s = 1:2
    for p = 1:2
        a = nexttile(tl); hold(a, 'on');
        plot(a, t, run{2, s}.dd, 'k--', 'LineWidth', 3, 'DisplayName', 'desired d_n');
        for j = 1:2
            y = run{j, s}.dm; n = numel(t);
            if ~run{j, s}.stable
                n = find(abs(y) > 5, 1); y = max(min(y, 5), -5); td = t(n);
            end
            plot(a, t(1:n), y(1:n), ls{s}, 'Color', c{j}, 'LineWidth', lw - 0.5*(p == 1), 'DisplayName', nm{j});
        end
        if s == 2 && ~run{1, 2}.stable
            text(a, td + 0.08*(p == 2) + 0.8*(p == 1), 4.2, sprintf('C1 diverges at %.1f s', td), ...
                'Color', red, 'FontSize', fs, 'FontWeight', 'bold');
        end
        if p == 2, xlim(a, [6.5 9]); else, xlim(a, [0 t(end)]); end
        ylim(a, [-5.5 5.5]); grid(a, 'on'); sty(a);
        if p == 1, ylabel(a, {[upper(spn{s}(1)) spn{s}(2:end)], 'Displacement (mm)'}); end
        if s == 1, title(a, ternary(p == 1, 'Full record', 'Zoom 6.5-9 s'), 'FontWeight', 'normal'); end
        if s == 2, xlabel(a, 'Time (s)'); end
        if s == 1 && p == 2, legend(a, 'Location', 'northeast', 'FontSize', fs - 1); end
    end
end
exportgraphics(fig, fullfile(fig_dir, 'pres2_time_histories.png'), 'Resolution', 200);

%% pres3: metrics
tb = results.gentle.table; r1 = tb.Case == "C1"; r2 = tb.Case == "C2 tau_b 4 ms gentle";
mets = {'J1_ms', 'J2_pct', 'J3_pct', 'NCF_num'}; mt = {'J1 (ms)', 'J2 (%)', 'J3 (%)', 'Numerical loop NCF'};
fig = figure('Color', 'w', 'Position', [50 50 1600 480]);
tl = tiledlayout(1, 4, 'TileSpacing', 'compact', 'Padding', 'compact');
for k = 1:4
    a = nexttile(tl); hold(a, 'on');
    v = [tb.(mets{k})(r1), tb.(mets{k})(r2)];                 % rows: initial, damaged
    st = [tb.Stable(r1), tb.Stable(r2)]; v(~st) = NaN;        % diverged: no bar
    b = bar(a, v, 'grouped', 'BarWidth', 0.8);
    for j = 1:2
        b(j).FaceColor = c{j}; b(j).EdgeColor = 'none'; b(j).DisplayName = nm{j};
        x = b(j).XEndPoints;
        for g = 1:2
            if isnan(v(g, j))
                text(a, x(g), 0, 'diverged', 'Color', red, 'FontSize', fs - 1, 'FontWeight', 'bold', ...
                    'Rotation', 90, 'VerticalAlignment', 'middle');
            else
                fmt = '%.1f'; if k == 4, fmt = '%.2f'; end
                text(a, x(g), v(g, j), sprintf(fmt, v(g, j)), 'HorizontalAlignment', 'center', ...
                    'VerticalAlignment', 'bottom', 'FontSize', fs - 2);
            end
        end
    end
    if k == 4, yline(a, 0.4, 'k:', 'LineWidth', 2, 'HandleVisibility', 'off'); end
    ylim(a, [0 1.3*max([v(:); 0.4*(k == 4)])]);
    set(a, 'XTick', 1:2, 'XTickLabel', {'Initial', 'Damaged'}); title(a, mt{k}, 'FontWeight', 'normal');
    grid(a, 'on'); sty(a);
end
lg = legend(a, b, 'FontSize', fs, 'Orientation', 'horizontal'); lg.Layout.Tile = 'south';
exportgraphics(fig, fullfile(fig_dir, 'pres3_metrics.png'), 'Resolution', 200);

%% pres4: why notch (lead-only vs lead + 4 ms notch over the C1 design grid)
B7 = squeeze(freqresp(-S.num_tf, S.w_ncf))*S.k7.*resp(S.T7);
B5 = squeeze(freqresp(-S.num_tf, S.w_ncf))*S.k5.*resp(S.T5);
gr = d.C1_grid; [Z, P] = meshgrid(gr.z1_hz, gr.p1_hz); idx = find(gr.stable);
lead = @(z, p) tf((p/z)*[1 2*pi*z], [1 2*pi*p]);
N4 = tf([1 2*d.notch(3).zeta_z*2*pi*f_n (2*pi*f_n)^2], [1 2*d.notch(3).zeta_p*2*pi*f_n (2*pi*f_n)^2]);
pr = results.pareto; xL = pr.lead_J1_ms; yL = pr.lead_ncf_damaged;
[xN, yN] = deal(NaN(numel(idx), 1));
for q = 1:numel(idx)
    Gd = tus(lead(Z(idx(q)), P(idx(q)))*N4);
    r7 = p3_hybrid(S.nm, S.T7, Gd, S.k7, S.ag, dt); r5 = p3_hybrid(S.nm, S.T5, Gd, S.k5, S.ag, dt, false);
    if r7.stable, xN(q) = r7.J1; yN(q) = ncfr(B5.*resp(Gd))*r5.stable; end
end
fig = figure('Color', 'w', 'Position', [50 50 1000 650]); a = axes(fig); hold(a, 'on');
scatter(a, xL, yL, 30, lr, 'filled', 'DisplayName', 'lead only');
scatter(a, xN, yN, 30, lb, 'filled', 'DisplayName', 'lead + 4 ms notch');
[fx, fy] = paretoFront(xL, yL); plot(a, fx, fy, '-', 'Color', red, 'LineWidth', 3, 'DisplayName', 'lead-only front');
[fx, fy] = paretoFront(xN, yN); plot(a, fx, fy, '-', 'Color', blue, 'LineWidth', 3, 'DisplayName', 'lead + notch front');
yy = tb.NCF_num.*tb.Stable; dmg = tb.Specimen ~= "initial";
plot(a, tb.J1_ms(r1 & ~dmg), yy(r1 & dmg), 'p', 'MarkerSize', 24, 'MarkerFaceColor', red, 'MarkerEdgeColor', 'k', 'DisplayName', nm{1});
plot(a, tb.J1_ms(r2 & ~dmg), yy(r2 & dmg), 'o', 'MarkerSize', 16, 'MarkerFaceColor', blue, 'MarkerEdgeColor', 'k', 'LineWidth', 1.5, 'DisplayName', nm{2});
xlabel(a, 'J1 delay, initial (ms)'); ylabel(a, 'Numerical loop NCF, damaged');
title(a, 'At equal delay, only the notch survives damage', 'FontWeight', 'normal');
xlim(a, [0 85]); ylim(a, [-0.01 1.05*max([yL; yN])]); grid(a, 'on'); sty(a);
legend(a, 'Location', 'northwest', 'FontSize', fs - 1);
exportgraphics(fig, fullfile(fig_dir, 'pres4_why_notch.png'), 'Resolution', 200);
f4 = @(J) max([0; yN(xN <= J + 1e-9)]); fL = @(J) max([0; yL(xL <= J + 1e-9)]);
fprintf('Fronts at J1 <= 32/36/40/45 ms: lead %s, lead+notch %s\n', mat2str(arrayfun(fL, [32 36 40 45]), 3), ...
    mat2str(arrayfun(f4, [32 36 40 45]), 3));

function out = ternary(c, a, b)
if c, out = a; else, out = b; end
end

function [fx, fy] = paretoFront(x, y)
ok = ~isnan(x) & ~isnan(y); [fx, o] = sort(x(ok)); fy = cummax(y(o));
keep = [true; diff(fy) > 0]; fx = fx(keep); fy = fy(keep);
fx = [fx(:)'; fx(:)']; fx = fx(:); fy = [fy(:)'; fy(:)']; fy = fy(:);
fx = fx(2:end); fy = fy(1:end-1);
end
