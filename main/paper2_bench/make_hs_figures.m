function make_hs_figures()
%MAKE_HS_FIGURES Paper 2 Section 4 figures from the two sp2 hybrid simulation tests.
%   Writes fig_hs_unstable.png, fig_hs_completed.png and fig_hs_reference.png
%   to writing/figures. Time is measured from the start of the earthquake.
here = fileparts(mfilename('fullpath'));
main = fileparts(here);
out = fullfile(main, '..', '..', '..', 'figures');
src = fullfile(main, '..', '..', '..', '..', 'main', 'saved_results', 'tests');   % main checkout (read only)
addpath(fullfile(main, 'control_and_HS', 'd_HS', 'utils_HS'))
set(groot, 'defaultAxesFontName', 'Times New Roman', 'defaultTextFontName', 'Times New Roman', ...
    'defaultAxesFontSize', 8, 'defaultAxesTickDir', 'out', 'defaultAxesBox', 'off')
copper = '#AC6420'; blue = '#007CA8'; green = '#39BF5E'; red = '#901500'; purple = '#74058A';
dkgreen = '#006B2E'; gray = [0.55 0.55 0.55];

U = load(fullfile(src, '20260731', 'instability.mat')); U = U.result;
S = load(fullfile(src, 'sp2_or', 'SP2_HS.mat')); S = S.result;
F = load(fullfile(main, 'saved_results', 'fem', 'fem_5k.mat'));

% unstable test: earthquake start to the actuator stop
t = U.t - U.t(1); t0 = shakeStart(U); k = t >= t0 & t <= t0 + 5.6;
timeHistory(t(k) - t0, U, k, 0.4, fullfile(out, 'fig_hs_unstable.png'), [-20 20], false)   % lambda fixed at one

% completed test
t = S.t - S.t(1); t0 = shakeStart(S); k = t >= t0;
timeHistory(t(k) - t0, S, k, 0.4, fullfile(out, 'fig_hs_completed.png'), [-15 15], true)

% completed test against the full reference FEM driven by the same ground motion
[~, C] = compare_hs_response_to_reference(F.fem, S, 'el_centro', 1, 10, 1, struct('plot', false));
a = C.pause_enable == 0 & C.effective_time >= 5*S.hs.time_scale_factor; te = C.effective_time(a) - 5*S.hs.time_scale_factor; xn = 1000*C.u_test(a, :); xr = 1000*C.u_reference(a, :);
fig = newFig(7.0, 4.2);
tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
for j = 1:3
    ax = nexttile(tl); hold on
    h1 = plot(te, xr(:, j), '--', 'Color', dkgreen, 'LineWidth', 1.6);
    h2 = plot(te, xn(:, j), '-', 'Color', blue, 'LineWidth', 0.7);
    ylabel(sprintf('x_%d (mm)', j)); grid on; xlim([0 te(end)])
    if j < 3, set(ax, 'XTickLabel', []), else, xlabel('Time (s)'), end
end
lg = legend([h1 h2], {'Reference structure', 'Hybrid simulation'}, 'Orientation', 'horizontal', 'Box', 'off');
lg.Layout.Tile = 'north';
print(fig, fullfile(out, 'fig_hs_reference.png'), '-dpng', '-r300'); close(fig)

    function timeHistory(tt, R, k, target, file, ylimD, adaptive)
        fig = newFig(7.0, 4.6);
        tl = tiledlayout(fig, 3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
        ax = nexttile(tl); hold on
        g1 = plot(tt, R.dc(k), '-', 'Color', copper, 'LineWidth', 0.5);
        g2 = plot(tt, R.dm(k), '-', 'Color', blue, 'LineWidth', 0.6);
        g0 = plot(tt, R.dd(k), '--', 'Color', 'k', 'LineWidth', 1.2);
        ylim(ylimD); ylabel('Displacement (mm)'); set(ax, 'XTickLabel', []); grid on; xlim([0 tt(end)])
        ax = nexttile(tl);
        g3 = plot(tt, R.fm(k)/1000, '-', 'Color', purple, 'LineWidth', 0.5);
        ylabel('f_m (kN)'); set(ax, 'XTickLabel', []); grid on; xlim([0 tt(end)])
        ax = nexttile(tl); hold on; yyaxis(ax, 'left')
        g4 = plot(tt, R.b_osi(k), '-', 'Color', green, 'LineWidth', 0.9);
        hs = [g0 g1 g2 g3 g4]; nm = {'Desired d', 'Command v', 'Measured y', 'Measured force f_m', 'Estimate b_{OSI}'};
        if ~isnan(target)
            hs(end+1) = plot(tt([1 end]), [target target], '--', 'Color', gray, 'LineWidth', 0.8); nm{end+1} = 'Target b_{tar}';
        end
        ylim([0.2 0.75]); ylabel('NCF margin'); ax.YColor = 'k';
        yyaxis(ax, 'right')
        if adaptive
            hs(end+1) = plot(tt, R.auth(k), '-.', 'Color', red, 'LineWidth', 1.1); nm{end+1} = 'Adaptive factor \lambda';
            ylim([0 1.1]); ylabel('\lambda'); ax.YColor = red;
        else
            ax.YAxis(2).Visible = 'off';
        end
        xlabel('Time (s)'); grid on; xlim([0 tt(end)])
        lg = legend(hs, nm, 'Orientation', 'horizontal', 'Box', 'off', 'NumColumns', 4);
        lg.Layout.Tile = 'north';
        print(fig, file, '-dpng', '-r300'); close(fig)
    end
end

function t0 = shakeStart(R)
% The El Centro record starts with 5 s of zero acceleration, stretched by the time scale.
f = fieldnames(R); p = R.(f{startsWith(f, 'dd_pause_enable')});
t = R.t - R.t(1); t0 = t(find(p == 0, 1)) + 5*R.hs.time_scale_factor;
end

function fig = newFig(w, h)
fig = figure('Color', 'w', 'Units', 'inches', 'Position', [1 1 w h], 'Visible', 'off', ...
    'PaperUnits', 'inches', 'PaperSize', [w h], 'PaperPosition', [0 0 w h], 'InvertHardcopy', 'off');
end
