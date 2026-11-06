function tao_plot(r)
%TAO_PLOT Response figure, or an UNSTABLE banner.
close(findobj(groot, 'Type', 'figure', 'Tag', 'tao'));
fig = figure('Color', 'w', 'Name', ['TAO - ' r.status], 'Tag', 'tao', 'Position', [80 60 1000 900]);
if strcmp(r.status, 'UNSTABLE')
    axis off;
    text(0.5, 0.5, 'UNSTABLE', 'HorizontalAlignment', 'center', 'FontSize', 30, ...
        'FontWeight', 'bold', 'Color', '#901500');
    return
end
tiledlayout(fig, 5, 1, 'TileSpacing', 'compact', 'Padding', 'compact');
i = 1:16:numel(r.t);  % thin the 2048 Hz record for plotting
t = r.t(i);
nexttile;
plot(t, r.dd(i), 'k--', 'LineWidth', 2.2); hold on;
plot(t, r.dc(i), 'Color', '#AC6420');
plot(t, r.dm(i), 'Color', '#007CA8');
plot(t, r.d_ref(i), 'Color', '#901500');
ylabel('Displacement (mm)'); grid on;
legend('Desired dd', 'Command dc', 'Measured dm', 'Full FEM d_r', 'Location', 'best');
nexttile;
plot(t, r.fm(i), 'Color', '#74058A');
ylabel('Force (N)'); grid on;
for j = 1:3
    nexttile;
    plot(t, 1000*r.floor(i,j), 'Color', '#007CA8'); hold on;
    plot(t, 1000*r.floor_ref(i,j), '--', 'Color', '#006B2E', 'LineWidth', 1.4);
    ylabel(sprintf('Floor %d (mm)', j)); grid on;
    legend('Numerical FEM', 'Full FEM', 'Location', 'best');
end
xlabel('Real time (s)');
set(findobj(fig, 'Type', 'axes'), 'XLim', [0 r.t(end)]);
end
