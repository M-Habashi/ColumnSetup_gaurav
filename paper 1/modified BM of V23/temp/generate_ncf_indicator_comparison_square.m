%% Generate the square stability-indicator comparison for presentation
% This file shows the numerical-loop and outer-controller indicators without reading
% project files or calling project-specific MATLAB functions. Its parameter
% snapshot and three-story numerical-substructure matrices are embedded
% below. The only MATLAB dependency is Control System Toolbox.
%
% Run this file as a script. It creates only
%   fig_ncf_indicator_comparison_square.png
% beside this script, at 800 dpi and 6.27 inches wide.

clearvars
clc

%% Embedded values used by the current manuscript figure
alpha = 1:-0.01:0;
sampleCount = numel(alpha);

% Last-run Controller A snapshot.
controllerKp = 1.370751821695333;
controllerKi = 72.15254329846532;

% Modified benchmark specimen values.
initialMass = 29.13;           % kg, used in the numerical partition
physicalMass = 1.3 * initialMass;
specimenStiffness = 1190e3;     % N/m
physicalDampingRatio = 0.0097;

% Benchmark transfer-system constants.
a1 = 2.1283e13;
a2 = 4.2297e6;
a3 = 3.3;
b1 = 425;
b2 = 9.9976e4;

% Three-story benchmark matrices (Building Case 1).
massMatrix = diag([1000, 1000, 1000]);
stiffnessMatrix = [ ...
     26054883.879603837, -23133938.877108198,   5937035.463339146; ...
    -23133938.877108198,  32560774.186380334, -14419970.777236981; ...
      5937035.463339146, -14419970.777236985,   9267275.506224312];
dampingMatrix = [ ...
    14084.275745299876,  -7873.031460913151,   440.4514988426247; ...
    -7873.031460913151,  14943.622937895665, -6348.672096305331; ...
      440.45149884262497, -6348.672096305332, 7223.101316804461];

% The numerical substructure is formed before the benchmark's 30% physical
% mass increase. Preserve that ordering to reproduce the source analysis.
numericalMassE = zeros(3);
numericalMassE(1, 1) = initialMass;
numericalStiffnessE = zeros(3);
numericalStiffnessE(1, 1) = specimenStiffness;
numericalDampingE = zeros(3);
numericalDampingE(1, 1) = 2 * physicalDampingRatio * ...
    sqrt(initialMass * specimenStiffness);

numericalMass = massMatrix - numericalMassE;
numericalStiffness = stiffnessMatrix - numericalStiffnessE;
numericalDamping = dampingMatrix - numericalDampingE;
storyCount = size(massMatrix, 1);
identityStory = eye(storyCount);
onesStory = ones(storyCount, 1);

stateA = [zeros(storyCount), identityStory; ...
    -(numericalMass \ numericalStiffness), ...
    -(numericalMass \ numericalDamping)];
stateB = [zeros(storyCount, 1), zeros(storyCount); ...
    -(numericalMass \ massMatrix) * onesStory, -inv(numericalMass)];
stateC = [identityStory, zeros(storyCount); ...
    zeros(storyCount), identityStory; ...
    -(numericalMass \ numericalStiffness), ...
    -(numericalMass \ numericalDamping)];
stateD = [zeros(storyCount, 1), zeros(storyCount); ...
    zeros(storyCount, 1), zeros(storyCount); ...
    (-(numericalMass \ massMatrix) + identityStory) * onesStory, ...
    -inv(numericalMass)];
numericalSystem = ss(stateA, stateB, stateC, stateD);

controllerA = pid(controllerKp, controllerKi, 0, 0);

%% Evaluate the four indicators as stiffness degrades
delayNumerical = zeros(1, sampleCount);
delayPhysical = zeros(1, sampleCount);
gainPhysicalDb = zeros(1, sampleCount);
ncfMargin = zeros(1, sampleCount);

for sample = 1:sampleCount
    alphaNow = alpha(sample);
    stiffnessNow = alphaNow * specimenStiffness;
    dampingNow = 2 * physicalDampingRatio * ...
        sqrt(stiffnessNow * physicalMass);

    plantDenominator = innerPlantDenominator(physicalMass, dampingNow, ...
        stiffnessNow, a2, a3, b1, b2);
    innerOpenLoop = tf(a1, plantDenominator);
    trackingPlant = feedback(innerOpenLoop, 1);
    physicalOpenLoop = controllerA * trackingPlant;
    physicalMargins = allmargin(physicalOpenLoop);

    delayPhysical(sample) = stableMinimum( ...
        physicalMargins.DelayMargin, physicalMargins.Stable, false);
    gainPhysicalDb(sample) = stableMinimum( ...
        physicalMargins.GainMargin, physicalMargins.Stable, true);
    ncfMargin(sample) = ncfMarginAtAlpha(alphaNow, physicalMass, ...
        specimenStiffness, physicalDampingRatio, controllerKp, ...
        controllerKi, a1, a2, a3, b1, b2) * ...
        double(isstable(feedback(physicalOpenLoop, 1)));

    physicalD = [stiffnessNow, zeros(1, 2), dampingNow, ...
        zeros(1, 2), physicalMass, zeros(1, 2)];
    physicalModel = ss(zeros(9), eye(9), zeros(1, 9), physicalD);
    combinedModel = series(numericalSystem, -physicalModel);
    numericalLoop = minreal(combinedModel(:, 2), 1e-8);
    numericalMargins = allmargin(numericalLoop);
    delayNumerical(sample) = stableMinimum( ...
        numericalMargins.DelayMargin, numericalMargins.Stable, false);
end

normalizedDelayNumerical = normalizeMargin(delayNumerical);
normalizedDelayPhysical = normalizeMargin(delayPhysical);
normalizedGainPhysical = normalizeMargin(gainPhysicalDb);
normalizedNcf = normalizeMargin(ncfMargin);
alphaCritical = theoreticalCriticalAlpha(controllerA, physicalMass, ...
    specimenStiffness, physicalDampingRatio, a1, a2, a3, b1, b2);

%% Simple presentation plot (the indicator calculations above are unchanged)
figWidth = 6.27 * 1.20;
figHeight = 6.27;
fontName = 'Arial';
fontSize = 12;
lineWidth = 2;

% Reuse this comparison's figure when rerunning in the same MATLAB session.
fig = findall(groot, 'Type', 'figure', 'Name', 'NCF indicator comparison (square)');
if isempty(fig)
    fig = figure('Name', 'NCF indicator comparison (square)');
else
    fig = fig(1);
    clf(fig);
end
set(fig, 'Units', 'inches', 'Position', [1 1 figWidth figHeight], ...
    'Color', 'w', 'Visible', 'on');
ax = axes('Parent', fig, 'Units', 'normalized', ...
    'Position', [0.13 0.12 0.83 0.83], ...
    'XDir', 'reverse', 'XLim', [0 1], 'YLim', [0 2], ...
    'XTick', 0:0.1:1, 'YTick', 0:0.2:2, ...
    'XTickLabel', [], 'YTickLabel', [], 'TickLength', [0 0], ...
    'GridColor', [0.7 0.7 0.7], 'GridLineStyle', '--', 'GridAlpha', 1, ...
    'FontName', fontName, ...
    'FontSize', fontSize, 'LineWidth', 0.75, ...
    'XColor', 'k', 'YColor', 'k', 'Box', 'off', 'Layer', 'bottom');
grid(ax, 'on');
ax.Toolbar.Visible = 'off';
hold(ax, 'on');

hDelayNumerical = plot(ax, alpha, normalizedDelayNumerical, '-', ...
    'Color', '#DA1BAA', 'LineWidth', lineWidth);
hNcf = plot(ax, alpha, normalizedNcf, '-', ...
    'Color', '#1071E5', 'LineWidth', lineWidth);

xlabel(ax, 'Degradation \rightarrow', 'Interpreter', 'tex', ...
    'FontName', fontName, 'FontSize', 2 * fontSize, 'Color', 'k');
ylabel(ax, 'Stability margin \rightarrow', 'Interpreter', 'tex', ...
    'FontName', fontName, 'FontSize', 2 * fontSize, 'Color', 'k');
lgd = legend(ax, [hDelayNumerical, hNcf], ...
    {'SI-Numerical', 'SI-Outer controller'}, ...
    'Interpreter', 'none', 'FontName', fontName, ...
    'FontSize', fontSize, 'Location', 'northeast', ...
    'Box', 'on', 'Color', 'w', 'EdgeColor', 'k');
try
    lgd.ItemTokenSize = [24 15];
catch
end

hold(ax, 'off');
% Arrows are part of the labels; the rotated vertical label points upward.

scriptPath = mfilename('fullpath');
if isempty(scriptPath)
    outputDirectory = pwd;
else
    outputDirectory = fileparts(scriptPath);
end
outputPath = fullfile(outputDirectory, ...
    'fig_ncf_indicator_comparison_square.png');
drawnow;
ax.Toolbar.Visible = 'off';
exportgraphics(fig, outputPath, 'Resolution', 800, ...
    'Units', 'inches', 'Width', figWidth, 'Height', figHeight, 'Padding', 0, ...
    'PreserveAspectRatio', 'on');
fprintf('Generated presentation figure: %s\n', outputPath);
fprintf('Controller A: Kp = %.12g, Ki = %.12g; alpha_cr = %.6f.\n', ...
    controllerKp, controllerKi, alphaCritical);

%% Local functions
function denominator = innerPlantDenominator(mass, damping, stiffness, ...
        a2, a3, b1, b2)
a3b1 = a3 + b1;
b1a3b2 = b1 * a3 + b2;
denominator = [mass, ...
    damping + mass * a3b1, ...
    stiffness + a3b1 * damping + a2 + mass * b1a3b2, ...
    stiffness * a3b1 + damping * b1a3b2 + b1 * a2 + b2 * a3 * mass, ...
    stiffness * b1a3b2 + b2 * a3 * damping + b2 * a2, ...
    b2 * a3 * stiffness];
end

function value = stableMinimum(candidates, stable, convertToDb)
if ~stable
    value = 0;
    return
end
candidates = candidates(isfinite(candidates) & candidates > 0);
if isempty(candidates)
    value = Inf;
else
    value = min(candidates);
    if convertToDb
        value = 20 * log10(value);
    end
end
end

function normalized = normalizeMargin(values)
reference = values(1);
if ~isfinite(reference) || reference == 0
    error('ncfComparison:MarginNormalization', ...
        'The nominal margin must be finite and nonzero.');
end
normalized = values / reference;
normalized(~isfinite(normalized)) = NaN;
end

function margin = ncfMarginAtAlpha(alpha, mass, stiffnessNominal, zeta, ...
        kp, ki, a1, a2, a3, b1, b2)
frequency = logspace(-1, 4, 10000);
s = 1i * frequency;
stiffness = alpha * stiffnessNominal;
damping = 2 * zeta * sqrt(stiffness * mass);
denominator = innerPlantDenominator(mass, damping, stiffness, ...
    a2, a3, b1, b2);
plant = a1 ./ (polyval(denominator, s) + a1);
controller = kp + ki ./ s;
sigma = (sqrt(abs(plant).^2 + 1) .* sqrt(abs(controller).^2 + 1)) ...
    ./ abs(1 + plant .* controller);
margin = 1 / max(sigma);
end

function alphaCritical = theoreticalCriticalAlpha(controller, mass, ...
        stiffness, zeta, a1, a2, a3, b1, b2)
s = tf('s');
Ga1 = a1 / (s^2 + b1 * s + b2);
Ga2 = a2 * s;
Ga3 = 1 / (s + a3);
Y = minreal(Ga3 * (Ga2 + Ga1 * (controller + 1)), 1e-10);

equation = @(omega) criticalEquation(omega, Y, mass, stiffness, zeta);
frequencyGrid = logspace(-1, 4, 20000);
residual = arrayfun(equation, frequencyGrid);
finite = isfinite(residual);
signChanges = find(finite(1:end-1) & finite(2:end) & ...
    residual(1:end-1) .* residual(2:end) <= 0);
if isempty(signChanges)
    error('ncfComparison:NoCriticalFrequency', ...
        'No positive root was found for the critical-frequency equation.');
end

rootsFound = nan(size(signChanges));
for index = 1:numel(signChanges)
    bracket = frequencyGrid(signChanges(index) + [0 1]);
    rootsFound(index) = fzero(equation, bracket);
end
rootsFound = rootsFound(isfinite(rootsFound) & rootsFound > 0);
if isempty(rootsFound)
    error('ncfComparison:CriticalFrequencyFailed', ...
        'The critical-frequency equation did not converge to a positive root.');
end
[~, selectedRoot] = min(abs(rootsFound - 282.2));
omegaCritical = rootsFound(selectedRoot);
YCritical = evalfr(Y, 1i * omegaCritical);
alphaCritical = imag(YCritical)^2 / ...
    (4 * zeta^2 * omegaCritical^2 * mass * stiffness);
end

function value = criticalEquation(omega, Y, mass, stiffness, zeta)
response = evalfr(Y, 1i * omega);
value = mass * omega^2 / stiffness - real(response) / stiffness - ...
    imag(response)^2 / (4 * zeta^2 * omega^2 * mass * stiffness);
end
