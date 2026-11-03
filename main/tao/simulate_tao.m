%% Standalone SP2 test 2 virtual hybrid simulation (no Simulink)
% Requires MATLAB and Control System Toolbox. All inputs are in this folder.
% Units: displacement commands [mm], floor response [m], force [N], time [s].
tao_folder = fileparts(mfilename('fullpath'));
addpath(tao_folder);

stiffness_scale = 1;   % 1 = saved specimens; 0.5 = halve both specimen k values.
intensity_factor = []; % [] = SP2 test 2 intensity (1); 0.025 = current vHS default.
make_plots = true;
save_outputs = true;

result = tao_simulate(tao_folder, stiffness_scale, intensity_factor);
disp('Parametric transfer model versus the fixed black-box model')
disp(result.comparison)
disp('Standalone black-box simulation versus the original VHS response engine')
disp(result.replication_check)
fprintf('Coupled maximum pole magnitude: black-box %.12g; parametric %.12g\n', ...
    result.blackbox.max_abs_pole, result.parametric.max_abs_pole);

if make_plots
    figure('Color', 'w', 'Name', 'TAO: SP2 test 2 transfer-model comparison');
    tiledlayout(3, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
    ids = 1:16:numel(result.t);
    nexttile;
    plot(result.t(ids), result.parametric.dd(ids), 'k--', 'LineWidth', 2.2);
    hold on;
    plot(result.t(ids), result.parametric.dc(ids), '-', 'Color', '#AC6420');
    plot(result.t(ids), result.parametric.dm(ids), '-', 'Color', '#007CA8');
    plot(result.t(ids), result.blackbox.dm(ids), '--', 'Color', '#007CA8');
    ylabel('Displacement (mm)'); grid on;
    legend('Desired dd (parametric)', 'Command dc (parametric)', ...
        'Measured dm (parametric)', 'Measured dm (black-box)', 'Location', 'best');
    limit = 1.1*max(abs([result.parametric.dd; result.parametric.dc; ...
        result.parametric.dm; result.blackbox.dm]));
    ylim([-limit, limit]); xlim([0, result.t(end)]);
    title('SP2 test 2: same VHS loop, two transfer-system models');
    nexttile;
    plot(result.t(ids), result.parametric.fm(ids), '-', 'Color', '#74058A');
    hold on;
    plot(result.t(ids), result.blackbox.fm(ids), '--', 'Color', '#74058A');
    ylabel('Force (N)'); grid on;
    legend('Parametric', 'Black-box', 'Location', 'best');
    limit = 1.1*max(abs([result.parametric.fm; result.blackbox.fm]));
    ylim([-limit, limit]); xlim([0, result.t(end)]);
    nexttile;
    plot(result.t(ids), 1000*result.parametric.floor(ids, 1), '-', 'Color', '#AC6420');
    hold on;
    plot(result.t(ids), 1000*result.blackbox.floor(ids, 1), '--', 'Color', '#AC6420');
    plot(result.t(ids), 1000*result.reference.floor(ids, 1), '--', ...
        'Color', '#006B2E', 'LineWidth', 1.6);
    ylabel('Floor 1 (mm)'); xlabel('Real time (s)'); grid on;
    legend('Parametric', 'Black-box', 'Full reference FEM', 'Location', 'best');
    limit = 1100*max(abs([result.parametric.floor(:,1); ...
        result.blackbox.floor(:,1); result.reference.floor(:,1)]));
    ylim([-limit, limit]); xlim([0, result.t(end)]);
end

if save_outputs
    output_folder = fullfile(tao_folder, 'results');
    if ~isfolder(output_folder), mkdir(output_folder); end
    save(fullfile(output_folder, 'simulation.mat'), 'result', '-v7.3');
    writetable(result.comparison, fullfile(output_folder, 'comparison.csv'));
    writetable(result.replication_check, fullfile(output_folder, 'replication_check.csv'));
    if make_plots
        exportgraphics(gcf, fullfile(output_folder, 'response_comparison.png'), 'Resolution', 180);
    end
end
