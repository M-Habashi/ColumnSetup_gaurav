function fig = plot_tao_result(result)
%PLOT_TAO_RESULT Show the TAO response, or an unstable status figure.
close(findall(groot, 'Type', 'figure', 'Tag', 'tao_response'));
fig = figure('Color', 'w', 'Name', ['TAO - ' result.status], ...
    'NumberTitle', 'off', 'Tag', 'tao_response', 'Position', [80 60 1000 900]);
if strcmp(result.status, 'UNSTABLE')
    ax = axes(fig);
    axis(ax, 'off');
    text(ax, 0.5, 0.5, 'UNSTABLE', 'Units', 'normalized', ...
        'HorizontalAlignment', 'center', 'FontSize', 30, ...
        'FontWeight', 'bold', 'Color', '#901500');
    return
end
layout = tiledlayout(fig, 5, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
ids = unique([1:16:numel(result.t), numel(result.t)]);
t = result.t(ids);
ax = nexttile;
plot(ax, t, result.dd(ids), 'k--', 'LineWidth', 2.2); hold(ax, 'on');
plot(ax, t, result.dc(ids), '-', 'Color', '#AC6420');
plot(ax, t, result.dm(ids), '-', 'Color', '#007CA8');
plot(ax, t, result.reference.d(ids), '-', 'Color', '#901500');
ylabel(ax, 'Displacement (mm)'); grid(ax, 'on');
legend(ax, 'Desired dd', 'Command dc', 'Measured dm', 'Full FEM d_r', 'Location', 'best');
limit = 1.1*max(abs([result.dd; result.dc; result.dm; result.reference.d]));
ylim(ax, [-limit, limit]); xlim(ax, [0, result.t(end)]);
ax = nexttile;
plot(ax, t, result.fm(ids), '-', 'Color', '#74058A');
ylabel(ax, 'Force (N)'); grid(ax, 'on');
xlim(ax, [0, result.t(end)]);
for floor_id = 1:3
    ax = nexttile;
    plot(ax, t, 1000*result.floor(ids,floor_id), '-', 'Color', '#007CA8');
    hold(ax, 'on');
    plot(ax, t, 1000*result.reference.floor(ids,floor_id), '--', ...
        'Color', '#006B2E', 'LineWidth', 1.4);
    ylabel(ax, sprintf('Floor %d (mm)', floor_id)); grid(ax, 'on');
    legend(ax, 'Numerical FEM', 'Full FEM', 'Location', 'best');
    limit = 1100*max(abs([result.floor(:,floor_id); result.reference.floor(:,floor_id)]));
    ylim(ax, [-limit, limit]); xlim(ax, [0, result.t(end)]);
end
xlabel(ax, 'Real time (s)');
title(layout, 'TAO - COMPLETED');
end
