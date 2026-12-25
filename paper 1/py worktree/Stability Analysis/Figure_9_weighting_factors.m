% Parameter definition
n = 20;
t_star = 0;
t = linspace(0, 1, 1000);

% Define Gamma
gamma = zeros(size(t));
mask = t >= t_star;
gamma(mask) = 1 ./ (1 + exp(-n .* (t(mask) - 5/n)));

% Define Complementary
gamma_comp = 1 - gamma;

% 1. Figure Specs
font_size = 10;
line_scale = 1;
curve_line_width = 1.5 * line_scale;
axis_line_width = 0.5 * line_scale;
fig = figure('Units', 'inches', 'Position', [2, 2, 8.27, 3]);

% 2. Plotting
hold on;
% Plot Gamma (Blue - #0c558e)
p1 = plot(t, gamma, 'Color', '#0c558e', 'LineWidth', curve_line_width);

% Plot Complementary (Grey - #555555)
p2 = plot(t, gamma_comp, 'Color', '#555555', 'LineWidth', curve_line_width);

% 3. Axes Configuration
grid on; box on;
xlim([0, 1]);
ylim([-0.05, 1.05]);

% Typography
set(gca, 'FontName', 'Times New Roman', 'FontSize', font_size, ...
    'TickLabelInterpreter', 'latex', 'LineWidth', axis_line_width);

% Labels
xlabel('$t$ (sec)', 'Interpreter', 'latex', 'FontSize', font_size);
ylabel('Weighting Factors', 'Interpreter', 'latex', 'FontSize', font_size);

% Legend
lgd = legend([p1, p2], {'$\gamma(t)$', '$1 - \gamma(t)$'}, ...
    'Location', 'northeast', ...
    'Interpreter', 'latex', 'FontSize', font_size);
lgd.ItemTokenSize = [20, 18];

% 5. Output
script_path = mfilename('fullpath');
[script_dir, script_name] = fileparts(script_path);
output_file = fullfile(script_dir, [script_name '.svg']);
drawnow;
exportgraphics(fig, output_file, ...
    'ContentType', 'vector', ...
    'Units', 'inches', ...
    'Width', 6.27, ...
    'Padding', 0, ...
    'PreserveAspectRatio', 'on');
