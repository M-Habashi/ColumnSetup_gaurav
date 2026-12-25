"use strict";

const SVG_NS = "http://www.w3.org/2000/svg";
const TIME_CANVAS_HEIGHT = 240;
const HYSTERESIS_CANVAS_HEIGHT = 500;
let TIME_BOUNDS = { left: 76, right: 738, top: 30, bottom: 190 };
let HYSTERESIS_BOUNDS = { left: 82, right: 738, top: 34, bottom: 430 };
let floatingPlotIndex = 0;
let floatingPlotZIndex = 100;

function fitSvgToRenderedAspect(svg, kind) {
  const canvasHeight = kind === "time" ? TIME_CANVAS_HEIGHT : HYSTERESIS_CANVAS_HEIGHT;
  const renderedWidth = Math.max(svg.clientWidth, 1);
  const renderedHeight = Math.max(svg.clientHeight, 1);
  const canvasWidth = Math.max(420, Math.round(canvasHeight * renderedWidth / renderedHeight));
  svg.setAttribute("viewBox", `0 0 ${canvasWidth} ${canvasHeight}`);
  if (kind === "time") {
    TIME_BOUNDS = { left: 76, right: canvasWidth - 22, top: 30, bottom: 190 };
    return TIME_BOUNDS;
  }
  HYSTERESIS_BOUNDS = { left: 82, right: canvasWidth - 22, top: 34, bottom: 430 };
  return HYSTERESIS_BOUNDS;
}

function extent(values) {
  let minimum = Infinity;
  let maximum = -Infinity;
  values.forEach(value => {
    if (!Number.isFinite(value)) return;
    minimum = Math.min(minimum, value);
    maximum = Math.max(maximum, value);
  });
  return [minimum, maximum];
}

function paddedDomain(values, fraction = 0.08) {
  let [minimum, maximum] = extent(values);
  if (!Number.isFinite(minimum) || !Number.isFinite(maximum)) return [-1, 1];
  let span = maximum - minimum;
  if (span < 1e-9) span = Math.max(Math.abs(maximum) * 0.1, 0.1);
  const padding = span * fraction;
  return [minimum - padding, maximum + padding];
}

function ticks(domain, count = 5) {
  const rawStep = (domain[1] - domain[0]) / Math.max(1, count - 1);
  const power = 10 ** Math.floor(Math.log10(Math.max(rawStep, Number.EPSILON)));
  const normalized = rawStep / power;
  const step = (normalized <= 1 ? 1 : normalized <= 2 ? 2 : normalized <= 5 ? 5 : 10) * power;
  const start = Math.ceil(domain[0] / step) * step;
  const values = [];
  for (let value = start; value <= domain[1] + step * 0.001; value += step) values.push(value);
  return values;
}

function formatTick(value, span) {
  if (Math.abs(value) < 1e-10) return "0";
  if (span < 0.2) return value.toFixed(3);
  if (span < 2) return value.toFixed(2);
  if (span < 20) return value.toFixed(1);
  return value.toFixed(0);
}

function scale(domain, range) {
  const span = domain[1] - domain[0] || 1;
  return value => range[0] + (value - domain[0]) / span * (range[1] - range[0]);
}

function invert(domain, range, value) {
  const ratio = (value - range[0]) / (range[1] - range[0] || 1);
  return domain[0] + ratio * (domain[1] - domain[0]);
}

function pathFor(samples, xValue, yValue, xScale, yScale) {
  const plotted = decimateForPath(samples, xValue, yValue);
  return plotted.map((sample, index) => `${index ? "L" : "M"}${xScale(xValue(sample)).toFixed(2)} ${yScale(yValue(sample)).toFixed(2)}`).join(" ");
}

function decimateForPath(samples, xValue, yValue, maximumPoints = 4000) {
  if (samples.length <= maximumPoints) return samples;
  const bucketCount = Math.max(1, Math.floor((maximumPoints - 2) / 4));
  const bucketSize = (samples.length - 2) / bucketCount;
  const selectedIndices = new Set([0, samples.length - 1]);
  for (let bucket = 0; bucket < bucketCount; bucket += 1) {
    const start = 1 + Math.floor(bucket * bucketSize);
    const end = Math.min(samples.length - 1, 1 + Math.floor((bucket + 1) * bucketSize));
    if (end <= start) continue;
    let minimumX = start;
    let maximumX = start;
    let minimumY = start;
    let maximumY = start;
    for (let index = start + 1; index < end; index += 1) {
      if (xValue(samples[index]) < xValue(samples[minimumX])) minimumX = index;
      if (xValue(samples[index]) > xValue(samples[maximumX])) maximumX = index;
      if (yValue(samples[index]) < yValue(samples[minimumY])) minimumY = index;
      if (yValue(samples[index]) > yValue(samples[maximumY])) maximumY = index;
    }
    [minimumX, maximumX, minimumY, maximumY].forEach(index => selectedIndices.add(index));
  }
  return [...selectedIndices].sort((a, b) => a - b).map(index => samples[index]);
}

function samplesInTimeView(samples, domain) {
  const selected = samples.filter(sample => sample.t >= domain[0] && sample.t <= domain[1]);
  if (selected.length >= 2) return selected;
  return [...samples].sort((a, b) => Math.abs(a.t - domain[0]) - Math.abs(b.t - domain[0])).slice(0, 2).sort((a, b) => a.t - b.t);
}

function splitSamplesAtTime(samples, time) {
  let splitIndex = samples.findIndex(sample => sample.t > time);
  if (splitIndex < 0) splitIndex = samples.length;
  const elapsed = samples.slice(0, splitIndex);
  const futureStart = Math.max(0, splitIndex - 1);
  const future = samples.slice(futureStart);
  return { elapsed, future };
}

function nearestSampleAtTime(samples, time) {
  if (!samples.length) return null;
  let low = 0;
  let high = samples.length - 1;
  while (low < high) {
    const middle = Math.floor((low + high) / 2);
    if (samples[middle].t < time) low = middle + 1;
    else high = middle;
  }
  if (low > 0 && Math.abs(samples[low - 1].t - time) < Math.abs(samples[low].t - time)) return samples[low - 1];
  return samples[low];
}

function renderTimePanel(svg, samples, panel, xDomain, yOverride, showTimeTitle, options = {}) {
  fitSvgToRenderedAspect(svg, "time");
  const visible = samplesInTimeView(samples, xDomain);
  const yDomain = yOverride || paddedDomain(visible.map(panel.value), panel.id === "stiffness" ? 0.12 : 0.08);
  const xScale = scale(xDomain, [TIME_BOUNDS.left, TIME_BOUNDS.right]);
  const yScale = scale(yDomain, [TIME_BOUNDS.bottom, TIME_BOUNDS.top]);
  const xTicks = ticks(xDomain, 6);
  const yTicks = ticks(yDomain, 5);
  const xSpan = xDomain[1] - xDomain[0];
  const ySpan = yDomain[1] - yDomain[0];
  const xGrid = xTicks.map(value => `
    <line class="manual-grid-line" x1="${xScale(value)}" y1="${TIME_BOUNDS.top}" x2="${xScale(value)}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-tick-label" x="${xScale(value)}" y="214" text-anchor="middle">${formatTick(value, xSpan)}</text>
  `).join("");
  const yGrid = yTicks.map(value => `
    <line class="${value === 0 ? "manual-zero-line" : "manual-grid-line"}" x1="${TIME_BOUNDS.left}" y1="${yScale(value)}" x2="${TIME_BOUNDS.right}" y2="${yScale(value)}"></line>
    <text class="manual-tick-label" x="66" y="${yScale(value) + 4}" text-anchor="end">${formatTick(value, ySpan)}</text>
  `).join("");
  const seriesPath = pathFor(visible, sample => sample.t, panel.value, xScale, yScale);
  const clipId = `${options.clipPrefix || "manualTimeClip"}-${panel.id}`;
  const seriesClass = options.seriesClass || "manual-series";
  const timeAxisLabel = options.timeAxisLabel || "Time (s)";
  svg.innerHTML = `
    <defs><clipPath id="${clipId}"><rect x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect></clipPath></defs>
    ${xGrid}${yGrid}
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.top}" x2="${TIME_BOUNDS.left}" y2="${TIME_BOUNDS.bottom}"></line>
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.bottom}" x2="${TIME_BOUNDS.right}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-panel-label" x="${TIME_BOUNDS.left}" y="19">${panel.label}</text>
    <path class="${seriesClass}" clip-path="url(#${clipId})" d="${seriesPath}"></path>
    ${showTimeTitle ? `<text class="manual-axis-label" x="${(TIME_BOUNDS.left + TIME_BOUNDS.right) / 2}" y="235" text-anchor="middle">${timeAxisLabel}</text>` : ""}
    <rect class="manual-hit-area" x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect>
  `;
  svg._manualPlotState = { xDomain, yDomain, bounds: TIME_BOUNDS, panelId: panel.id };
  svg.setAttribute("aria-label", options.ariaLabel || `${panel.label} from ${xDomain[0].toFixed(2)} to ${xDomain[1].toFixed(2)} seconds on the linked time axis`);
}

function renderHysteresis(svg, samples, view, options = {}) {
  fitSvgToRenderedAspect(svg, "hysteresis");
  const xDomain = view.x || paddedDomain(samples.map(sample => sample.d));
  const yDomain = view.y || paddedDomain(samples.map(sample => sample.f));
  const xScale = scale(xDomain, [HYSTERESIS_BOUNDS.left, HYSTERESIS_BOUNDS.right]);
  const yScale = scale(yDomain, [HYSTERESIS_BOUNDS.bottom, HYSTERESIS_BOUNDS.top]);
  const xTicks = ticks(xDomain, 6);
  const yTicks = ticks(yDomain, 6);
  const xSpan = xDomain[1] - xDomain[0];
  const ySpan = yDomain[1] - yDomain[0];
  const gridX = xTicks.map(value => `
    <line class="manual-grid-line" x1="${xScale(value)}" y1="${HYSTERESIS_BOUNDS.top}" x2="${xScale(value)}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <text class="manual-tick-label" x="${xScale(value)}" y="454" text-anchor="middle">${formatTick(value, xSpan)}</text>
  `).join("");
  const gridY = yTicks.map(value => `
    <line class="${value === 0 ? "manual-zero-line" : "manual-grid-line"}" x1="${HYSTERESIS_BOUNDS.left}" y1="${yScale(value)}" x2="${HYSTERESIS_BOUNDS.right}" y2="${yScale(value)}"></line>
    <text class="manual-tick-label" x="70" y="${yScale(value) + 4}" text-anchor="end">${formatTick(value, ySpan)}</text>
  `).join("");
  const seriesPath = pathFor(samples, sample => sample.d, sample => sample.f, xScale, yScale);
  const clipId = options.clipId || "manualHysteresisClip";
  const seriesClass = options.seriesClass || "manual-series";
  const xAxisLabel = options.xAxisLabel || "Logged displacement, d (mm)";
  const yAxisLabel = options.yAxisLabel || "Logged restoring force, F (kN)";
  svg.innerHTML = `
    <defs>
      <clipPath id="${clipId}"><rect x="${HYSTERESIS_BOUNDS.left}" y="${HYSTERESIS_BOUNDS.top}" width="${HYSTERESIS_BOUNDS.right - HYSTERESIS_BOUNDS.left}" height="${HYSTERESIS_BOUNDS.bottom - HYSTERESIS_BOUNDS.top}"></rect></clipPath>
    </defs>
    ${gridX}${gridY}
    <line class="manual-axis-line" x1="${HYSTERESIS_BOUNDS.left}" y1="${HYSTERESIS_BOUNDS.top}" x2="${HYSTERESIS_BOUNDS.left}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <line class="manual-axis-line" x1="${HYSTERESIS_BOUNDS.left}" y1="${HYSTERESIS_BOUNDS.bottom}" x2="${HYSTERESIS_BOUNDS.right}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <path class="${seriesClass}" clip-path="url(#${clipId})" d="${seriesPath}"></path>
    <text class="manual-axis-label" x="${(HYSTERESIS_BOUNDS.left + HYSTERESIS_BOUNDS.right) / 2}" y="486" text-anchor="middle">${xAxisLabel}</text>
    <text class="manual-axis-label" transform="translate(20 232) rotate(-90)" text-anchor="middle">${yAxisLabel}</text>
    <rect class="manual-hit-area" x="${HYSTERESIS_BOUNDS.left}" y="${HYSTERESIS_BOUNDS.top}" width="${HYSTERESIS_BOUNDS.right - HYSTERESIS_BOUNDS.left}" height="${HYSTERESIS_BOUNDS.bottom - HYSTERESIS_BOUNDS.top}"></rect>
  `;
  svg._manualPlotState = { xDomain, yDomain, bounds: HYSTERESIS_BOUNDS };
  svg.setAttribute("aria-label", options.ariaLabel || "Python-evaluated force-displacement path");
}

function renderComparisonPanel(svg, samples, panel, xDomain, yOverride, calibration, visibility, currentTime, showTimeTitle, variantLabel) {
  fitSvgToRenderedAspect(svg, "time");
  const visible = samplesInTimeView(samples, xDomain);
  const values = visible.flatMap(sample => [panel.oldValue(sample), panel.newValue(sample)]);
  if (panel.counterfactualValue) values.push(...visible.map(panel.counterfactualValue));
  if (panel.id === "ncf") values.push(calibration.ncf_threshold);
  const yDomain = yOverride || paddedDomain(values, panel.id === "stiffness" || panel.id === "ncf" ? 0.12 : 0.08);
  const xScale = scale(xDomain, [TIME_BOUNDS.left, TIME_BOUNDS.right]);
  const yScale = scale(yDomain, [TIME_BOUNDS.bottom, TIME_BOUNDS.top]);
  const xTicks = ticks(xDomain, 6);
  const yTicks = ticks(yDomain, 5);
  const xSpan = xDomain[1] - xDomain[0];
  const ySpan = yDomain[1] - yDomain[0];
  const xGrid = xTicks.map(value => `
    <line class="manual-grid-line" x1="${xScale(value)}" y1="${TIME_BOUNDS.top}" x2="${xScale(value)}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-tick-label" x="${xScale(value)}" y="214" text-anchor="middle">${formatTick(value, xSpan)}</text>
  `).join("");
  const yGrid = yTicks.map(value => `
    <line class="${value === 0 ? "manual-zero-line" : "manual-grid-line"}" x1="${TIME_BOUNDS.left}" y1="${yScale(value)}" x2="${TIME_BOUNDS.right}" y2="${yScale(value)}"></line>
    <text class="manual-tick-label" x="66" y="${yScale(value) + 4}" text-anchor="end">${formatTick(value, ySpan)}</text>
  `).join("");
  const split = splitSamplesAtTime(visible, currentTime);
  const oldPath = pathFor(split.elapsed, sample => sample.t, panel.oldValue, xScale, yScale);
  const newPath = pathFor(split.elapsed, sample => sample.t, panel.newValue, xScale, yScale);
  const oldFuturePath = pathFor(split.future, sample => sample.t, panel.oldValue, xScale, yScale);
  const newFuturePath = pathFor(split.future, sample => sample.t, panel.newValue, xScale, yScale);
  const counterfactualPath = panel.counterfactualValue
    ? pathFor(split.elapsed.filter(sample => Number.isFinite(panel.counterfactualValue(sample))), sample => sample.t, panel.counterfactualValue, xScale, yScale)
    : "";
  const counterfactualFuturePath = panel.counterfactualValue
    ? pathFor(split.future.filter(sample => Number.isFinite(panel.counterfactualValue(sample))), sample => sample.t, panel.counterfactualValue, xScale, yScale)
    : "";
  const currentSample = nearestSampleAtTime(visible, currentTime);
  const cursorVisible = currentTime >= xDomain[0] && currentTime <= xDomain[1] && currentSample;
  const cursorX = cursorVisible ? xScale(currentSample.t) : 0;
  let eventMarkup = "";
  if (panel.id === "ncf") {
    const thresholdY = yScale(calibration.ncf_threshold);
    const marker = (time, type, label, direction) => {
      if (time < xDomain[0] || time > xDomain[1]) return "";
      const x = xScale(time);
      const labelX = x + (direction === "left" ? -5 : 5);
      const futureClass = time > currentTime ? " is-future-event" : "";
      return `
        <line class="comparison-switch ${type}${futureClass}" x1="${x}" y1="${TIME_BOUNDS.top}" x2="${x}" y2="${TIME_BOUNDS.bottom}"></line>
        <text class="comparison-switch-label ${type}${futureClass}" x="${labelX}" y="45" text-anchor="${direction === "left" ? "end" : "start"}">${label}</text>
      `;
    };
    eventMarkup = `
      <line class="comparison-threshold" x1="${TIME_BOUNDS.left}" y1="${thresholdY}" x2="${TIME_BOUNDS.right}" y2="${thresholdY}"></line>
      <text class="comparison-threshold-label" x="${TIME_BOUNDS.right - 4}" y="${thresholdY - 6}" text-anchor="end">critical 0.13</text>
      ${visibility.boucWen ? marker(calibration.new_switch_time_s, "is-bouc-wen", `BW ${calibration.new_switch_time_s.toFixed(4)} s`, "left") : ""}
      ${visibility.baseline ? marker(calibration.old_switch_time_s, "is-baseline", `manual ${calibration.old_switch_time_s.toFixed(4)} s`, "right") : ""}
    `;
  }
  svg.innerHTML = `
    <defs><clipPath id="comparisonClip-${panel.id}"><rect x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect></clipPath></defs>
    ${xGrid}${yGrid}
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.top}" x2="${TIME_BOUNDS.left}" y2="${TIME_BOUNDS.bottom}"></line>
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.bottom}" x2="${TIME_BOUNDS.right}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-panel-label" x="${TIME_BOUNDS.left}" y="19">${panel.label}</text>
    <g clip-path="url(#comparisonClip-${panel.id})">
      ${eventMarkup}
      ${visibility.baseline && split.future.length > 1 ? `<path class="comparison-series is-baseline is-future" d="${oldFuturePath}"></path>` : ""}
      ${visibility.boucWen && panel.counterfactualValue && split.future.length > 1 ? `<path class="comparison-series is-counterfactual is-future" d="${counterfactualFuturePath}"></path>` : ""}
      ${visibility.boucWen && split.future.length > 1 ? `<path class="comparison-series is-bouc-wen is-future" d="${newFuturePath}"></path>` : ""}
      ${visibility.baseline ? `<path class="comparison-series is-baseline" d="${oldPath}"></path>` : ""}
      ${visibility.boucWen && panel.counterfactualValue ? `<path class="comparison-series is-counterfactual" d="${counterfactualPath}"></path>` : ""}
      ${visibility.boucWen ? `<path class="comparison-series is-bouc-wen" d="${newPath}"></path>` : ""}
      ${cursorVisible ? `<line class="time-cursor-line" x1="${cursorX}" y1="${TIME_BOUNDS.top}" x2="${cursorX}" y2="${TIME_BOUNDS.bottom}"></line>` : ""}
      ${cursorVisible && visibility.baseline ? `<circle class="time-cursor-point is-baseline" cx="${cursorX}" cy="${yScale(panel.oldValue(currentSample))}" r="3.2"></circle>` : ""}
      ${cursorVisible && visibility.boucWen ? `<circle class="time-cursor-point is-bouc-wen" cx="${cursorX}" cy="${yScale(panel.newValue(currentSample))}" r="3.2"></circle>` : ""}
    </g>
    ${showTimeTitle ? `<text class="manual-axis-label" x="${(TIME_BOUNDS.left + TIME_BOUNDS.right) / 2}" y="235" text-anchor="middle">Time (s)</text>` : ""}
    <rect class="manual-hit-area" x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect>
  `;
  svg._manualPlotState = { xDomain, yDomain, bounds: TIME_BOUNDS, panelId: panel.id };
  svg.setAttribute("aria-label", `${panel.label}: manual reference and ${variantLabel} Bouc-Wen hybrid run from ${xDomain[0].toFixed(2)} to ${xDomain[1].toFixed(2)} seconds`);
}

function renderNoSwitchDisplacements(svg, samples, caseII, view, visibility) {
  fitSvgToRenderedAspect(svg, "time");
  const visible = samplesInTimeView(samples, view.x);
  const visibleValues = visible.flatMap(sample => [
    ...(visibility.manual ? [sample.manual] : []),
    ...(visibility.boucWen ? [sample.boucWen] : []),
  ]);
  const yDomain = view.y || paddedDomain(visibleValues, 0.08);
  const xScale = scale(view.x, [TIME_BOUNDS.left, TIME_BOUNDS.right]);
  const yScale = scale(yDomain, [TIME_BOUNDS.bottom, TIME_BOUNDS.top]);
  const xTicks = ticks(view.x, 6);
  const yTicks = ticks(yDomain, 5);
  const xSpan = view.x[1] - view.x[0];
  const ySpan = yDomain[1] - yDomain[0];
  const xGrid = xTicks.map(value => `
    <line class="manual-grid-line" x1="${xScale(value)}" y1="${TIME_BOUNDS.top}" x2="${xScale(value)}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-tick-label" x="${xScale(value)}" y="214" text-anchor="middle">${formatTick(value, xSpan)}</text>
  `).join("");
  const yGrid = yTicks.map(value => `
    <line class="${value === 0 ? "manual-zero-line" : "manual-grid-line"}" x1="${TIME_BOUNDS.left}" y1="${yScale(value)}" x2="${TIME_BOUNDS.right}" y2="${yScale(value)}"></line>
    <text class="manual-tick-label" x="66" y="${yScale(value) + 4}" text-anchor="end">${formatTick(value, ySpan)}</text>
  `).join("");
  const manualSamples = visible.filter(sample => Number.isFinite(sample.manual));
  const boucWenSamples = visible.filter(sample => Number.isFinite(sample.boucWen));
  const manualPath = pathFor(manualSamples, sample => sample.t, sample => sample.manual, xScale, yScale);
  const boucWenPath = pathFor(boucWenSamples, sample => sample.t, sample => sample.boucWen, xScale, yScale);

  svg.innerHTML = `
    <defs><clipPath id="noSwitchDisplacementClip"><rect x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect></clipPath></defs>
    ${xGrid}${yGrid}
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.top}" x2="${TIME_BOUNDS.left}" y2="${TIME_BOUNDS.bottom}"></line>
    <line class="manual-axis-line" x1="${TIME_BOUNDS.left}" y1="${TIME_BOUNDS.bottom}" x2="${TIME_BOUNDS.right}" y2="${TIME_BOUNDS.bottom}"></line>
    <text class="manual-panel-label" x="${TIME_BOUNDS.left}" y="19">Case II — Controller A held, x1 (mm)</text>
    <g clip-path="url(#noSwitchDisplacementClip)">
      ${visibility.manual ? `<path class="no-switch-series is-manual" d="${manualPath}"></path>` : ""}
      ${visibility.boucWen ? `<path class="no-switch-series is-bouc-wen" d="${boucWenPath}"></path>` : ""}
    </g>
    <text class="manual-axis-label" x="${(TIME_BOUNDS.left + TIME_BOUNDS.right) / 2}" y="235" text-anchor="middle">Time (s)</text>
    <rect class="manual-hit-area" x="${TIME_BOUNDS.left}" y="${TIME_BOUNDS.top}" width="${TIME_BOUNDS.right - TIME_BOUNDS.left}" height="${TIME_BOUNDS.bottom - TIME_BOUNDS.top}"></rect>
  `;
  svg._manualPlotState = { xDomain: view.x, yDomain, bounds: TIME_BOUNDS, panelId: "no-switch-displacements" };
  svg.setAttribute("aria-label", `Case II Controller-A-held first-floor displacement from ${view.x[0].toFixed(2)} to ${view.x[1].toFixed(2)} seconds using the same fixed non-degrading Bouc-Wen parameters as the switched run`);
}

function initNoSwitchScenario(payload) {
  const svg = document.querySelector("[data-no-switch-displacement-svg]");
  const zoomButton = document.querySelector("[data-no-switch-zoom]");
  const legendButtons = [...document.querySelectorAll("[data-no-switch-series-toggle]")];
  if (!svg || !zoomButton || legendButtons.length !== 2 || !payload.case_ii) return;
  const samples = payload.case_ii.samples.map(([t, manual, boucWen]) => ({ t, manual, boucWen }));
  const limits = [samples[0].t, samples[samples.length - 1].t];
  const defaultYDomain = [...payload.case_ii.display_y_domain_mm];
  const view = { x: [...limits], y: [...defaultYDomain] };
  const visibility = { manual: true, boucWen: true };
  let zoomEnabled = false;
  let frame = 0;

  installVerticalResize(svg);
  installPlotUndock(svg);

  function render() {
    frame = 0;
    renderNoSwitchDisplacements(svg, samples, payload.case_ii, view, visibility);
    svg.classList.toggle("is-zooming", zoomEnabled);
    zoomButton.setAttribute("aria-pressed", String(zoomEnabled));
    legendButtons.forEach(button => {
      button.setAttribute("aria-pressed", String(visibility[button.dataset.noSwitchSeriesToggle]));
    });
  }

  function scheduleRender() {
    if (frame) cancelAnimationFrame(frame);
    frame = requestAnimationFrame(render);
  }

  zoomButton.addEventListener("click", () => {
    zoomEnabled = !zoomEnabled;
    scheduleRender();
  });
  legendButtons.forEach(button => {
    button.addEventListener("click", () => {
      const series = button.dataset.noSwitchSeriesToggle;
      visibility[series] = !visibility[series];
      scheduleRender();
    });
  });
  installBoxZoom(svg, () => zoomEnabled, (rectangle, state) => {
    view.x = [
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
    ];
    view.y = [
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
    ];
    scheduleRender();
  });
  svg.addEventListener("dblclick", event => {
    event.preventDefault();
    view.x = [...limits];
    view.y = [...defaultYDomain];
    scheduleRender();
  });
  const resizeObserver = new ResizeObserver(scheduleRender);
  resizeObserver.observe(svg);
  render();
}

function renderComparisonHysteresis(svg, samples, view, visibility, currentTime, variantLabel) {
  fitSvgToRenderedAspect(svg, "hysteresis");
  const xDomain = view.x || paddedDomain(samples.flatMap(sample => [sample.dOld, sample.dNew]));
  const yDomain = view.y || paddedDomain(samples.flatMap(sample => [sample.fOld, sample.fNew]));
  const xScale = scale(xDomain, [HYSTERESIS_BOUNDS.left, HYSTERESIS_BOUNDS.right]);
  const yScale = scale(yDomain, [HYSTERESIS_BOUNDS.bottom, HYSTERESIS_BOUNDS.top]);
  const xTicks = ticks(xDomain, 6);
  const yTicks = ticks(yDomain, 6);
  const xSpan = xDomain[1] - xDomain[0];
  const ySpan = yDomain[1] - yDomain[0];
  const gridX = xTicks.map(value => `
    <line class="manual-grid-line" x1="${xScale(value)}" y1="${HYSTERESIS_BOUNDS.top}" x2="${xScale(value)}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <text class="manual-tick-label" x="${xScale(value)}" y="454" text-anchor="middle">${formatTick(value, xSpan)}</text>
  `).join("");
  const gridY = yTicks.map(value => `
    <line class="${value === 0 ? "manual-zero-line" : "manual-grid-line"}" x1="${HYSTERESIS_BOUNDS.left}" y1="${yScale(value)}" x2="${HYSTERESIS_BOUNDS.right}" y2="${yScale(value)}"></line>
    <text class="manual-tick-label" x="70" y="${yScale(value) + 4}" text-anchor="end">${formatTick(value, ySpan)}</text>
  `).join("");
  const split = splitSamplesAtTime(samples, currentTime);
  const oldPath = pathFor(split.elapsed, sample => sample.dOld, sample => sample.fOld, xScale, yScale);
  const newPath = pathFor(split.elapsed, sample => sample.dNew, sample => sample.fNew, xScale, yScale);
  const oldFuturePath = pathFor(split.future, sample => sample.dOld, sample => sample.fOld, xScale, yScale);
  const newFuturePath = pathFor(split.future, sample => sample.dNew, sample => sample.fNew, xScale, yScale);
  const currentSample = nearestSampleAtTime(samples, currentTime);
  svg.innerHTML = `
    <defs><clipPath id="comparisonHysteresisClip"><rect x="${HYSTERESIS_BOUNDS.left}" y="${HYSTERESIS_BOUNDS.top}" width="${HYSTERESIS_BOUNDS.right - HYSTERESIS_BOUNDS.left}" height="${HYSTERESIS_BOUNDS.bottom - HYSTERESIS_BOUNDS.top}"></rect></clipPath></defs>
    ${gridX}${gridY}
    <line class="manual-axis-line" x1="${HYSTERESIS_BOUNDS.left}" y1="${HYSTERESIS_BOUNDS.top}" x2="${HYSTERESIS_BOUNDS.left}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <line class="manual-axis-line" x1="${HYSTERESIS_BOUNDS.left}" y1="${HYSTERESIS_BOUNDS.bottom}" x2="${HYSTERESIS_BOUNDS.right}" y2="${HYSTERESIS_BOUNDS.bottom}"></line>
    <text class="manual-panel-label" x="${HYSTERESIS_BOUNDS.left}" y="22">Force-displacement hysteresis</text>
    <g clip-path="url(#comparisonHysteresisClip)">
      ${visibility.baseline && split.future.length > 1 ? `<path class="comparison-series is-baseline is-future" d="${oldFuturePath}"></path>` : ""}
      ${visibility.boucWen && split.future.length > 1 ? `<path class="comparison-series is-bouc-wen is-future" d="${newFuturePath}"></path>` : ""}
      ${visibility.baseline ? `<path class="comparison-series is-baseline" d="${oldPath}"></path>` : ""}
      ${visibility.boucWen ? `<path class="comparison-series is-bouc-wen" d="${newPath}"></path>` : ""}
      ${currentSample && visibility.baseline ? `<circle class="time-cursor-point is-baseline" cx="${xScale(currentSample.dOld)}" cy="${yScale(currentSample.fOld)}" r="4"></circle>` : ""}
      ${currentSample && visibility.boucWen ? `<circle class="time-cursor-point is-bouc-wen" cx="${xScale(currentSample.dNew)}" cy="${yScale(currentSample.fNew)}" r="4"></circle>` : ""}
    </g>
    <text class="manual-axis-label" x="${(HYSTERESIS_BOUNDS.left + HYSTERESIS_BOUNDS.right) / 2}" y="486" text-anchor="middle">Displacement, d (mm)</text>
    <text class="manual-axis-label" transform="translate(20 232) rotate(-90)" text-anchor="middle">Restoring force, F (kN)</text>
    <rect class="manual-hit-area" x="${HYSTERESIS_BOUNDS.left}" y="${HYSTERESIS_BOUNDS.top}" width="${HYSTERESIS_BOUNDS.right - HYSTERESIS_BOUNDS.left}" height="${HYSTERESIS_BOUNDS.bottom - HYSTERESIS_BOUNDS.top}"></rect>
  `;
  svg._manualPlotState = { xDomain, yDomain, bounds: HYSTERESIS_BOUNDS, panelId: "comparison-hysteresis" };
  svg.setAttribute("aria-label", `Scheduled reference and ${variantLabel} non-degrading Bouc-Wen force-displacement hysteresis comparison`);
}

function pointInSvg(svg, event) {
  const rect = svg.getBoundingClientRect();
  const viewBox = svg.viewBox.baseVal;
  return {
    x: viewBox.x + (event.clientX - rect.left) / rect.width * viewBox.width,
    y: viewBox.y + (event.clientY - rect.top) / rect.height * viewBox.height,
  };
}

function clampPoint(point, bounds) {
  return {
    x: Math.min(bounds.right, Math.max(bounds.left, point.x)),
    y: Math.min(bounds.bottom, Math.max(bounds.top, point.y)),
  };
}

function installBoxZoom(svg, enabled, onZoom) {
  let origin = null;
  let selection = null;

  function clearSelection() {
    selection?.remove();
    selection = null;
    origin = null;
  }

  svg.addEventListener("pointerdown", event => {
    if (!enabled()) return;
    const state = svg._manualPlotState;
    const point = pointInSvg(svg, event);
    if (point.x < state.bounds.left || point.x > state.bounds.right || point.y < state.bounds.top || point.y > state.bounds.bottom) return;
    origin = point;
    selection = document.createElementNS(SVG_NS, "rect");
    selection.setAttribute("class", "manual-zoom-selection");
    selection.setAttribute("x", point.x);
    selection.setAttribute("y", point.y);
    selection.setAttribute("width", 0);
    selection.setAttribute("height", 0);
    svg.append(selection);
    svg.setPointerCapture(event.pointerId);
    event.preventDefault();
  });

  svg.addEventListener("pointermove", event => {
    if (!origin || !selection) return;
    const point = clampPoint(pointInSvg(svg, event), svg._manualPlotState.bounds);
    selection.setAttribute("x", Math.min(origin.x, point.x));
    selection.setAttribute("y", Math.min(origin.y, point.y));
    selection.setAttribute("width", Math.abs(point.x - origin.x));
    selection.setAttribute("height", Math.abs(point.y - origin.y));
  });

  svg.addEventListener("pointerup", event => {
    if (!origin || !selection) return;
    const point = clampPoint(pointInSvg(svg, event), svg._manualPlotState.bounds);
    const rectangle = {
      left: Math.min(origin.x, point.x),
      right: Math.max(origin.x, point.x),
      top: Math.min(origin.y, point.y),
      bottom: Math.max(origin.y, point.y),
    };
    clearSelection();
    if (rectangle.right - rectangle.left < 8 || rectangle.bottom - rectangle.top < 8) return;
    onZoom(rectangle, svg._manualPlotState);
  });

  svg.addEventListener("pointercancel", clearSelection);
}

function installVerticalResize(svg) {
  const shell = svg.parentElement;
  if (!shell || shell.querySelector(":scope > .plot-resize-handle")) return;
  const isHysteresis = svg.matches("[data-hysteresis-svg], [data-comparison-hysteresis], [data-cyclic-hysteresis]");
  const minimumHeight = isHysteresis ? 280 : 160;
  const maximumHeight = isHysteresis ? 820 : 620;
  const handle = document.createElement("button");
  handle.type = "button";
  handle.className = "plot-resize-handle";
  handle.setAttribute("aria-label", "Resize plot height; drag vertically or use the up and down arrow keys");

  const applyHeight = height => {
    const nextHeight = Math.min(maximumHeight, Math.max(minimumHeight, height));
    svg.style.height = `${Math.round(nextHeight)}px`;
    handle.setAttribute("aria-valuenow", String(Math.round(nextHeight)));
  };

  let startY = 0;
  let startHeight = 0;
  let resizing = false;
  handle.addEventListener("pointerdown", event => {
    resizing = true;
    startY = event.clientY;
    startHeight = svg.getBoundingClientRect().height;
    handle.setPointerCapture(event.pointerId);
    document.body.classList.add("is-resizing-plot");
    event.preventDefault();
  });
  handle.addEventListener("pointermove", event => {
    if (!resizing) return;
    applyHeight(startHeight + event.clientY - startY);
  });
  const finishResize = event => {
    if (!resizing) return;
    resizing = false;
    if (handle.hasPointerCapture(event.pointerId)) handle.releasePointerCapture(event.pointerId);
    document.body.classList.remove("is-resizing-plot");
  };
  handle.addEventListener("pointerup", finishResize);
  handle.addEventListener("pointercancel", finishResize);
  handle.addEventListener("keydown", event => {
    if (event.key !== "ArrowUp" && event.key !== "ArrowDown") return;
    const direction = event.key === "ArrowUp" ? -1 : 1;
    applyHeight(svg.getBoundingClientRect().height + direction * 16);
    event.preventDefault();
  });
  shell.append(handle);
}

function installPlotUndock(svg) {
  const shell = svg.parentElement;
  if (!shell || shell.querySelector(":scope > .plot-undock-button")) return;
  const undockButton = document.createElement("button");
  undockButton.type = "button";
  undockButton.className = "plot-undock-button";
  undockButton.setAttribute("aria-label", "Undock this plot into a resizable window");
  undockButton.innerHTML = '<span aria-hidden="true">↗</span>';

  undockButton.addEventListener("click", () => {
    if (shell.classList.contains("is-undocked")) return;
    const shellRect = shell.getBoundingClientRect();
    const placeholder = document.createElement("div");
    placeholder.className = "plot-dock-placeholder";
    placeholder.style.height = `${Math.max(shellRect.height, 120)}px`;
    placeholder.setAttribute("aria-hidden", "true");
    shell.before(placeholder);

    floatingPlotIndex += 1;
    floatingPlotZIndex += 1;
    const title = svg.querySelector(".manual-panel-label")?.textContent?.trim()
      || svg.getAttribute("aria-label")
      || "Interactive plot";
    const titleId = `floating-plot-title-${floatingPlotIndex}`;
    const floatingWindow = document.createElement("section");
    floatingWindow.className = "plot-float-window";
    floatingWindow.setAttribute("role", "dialog");
    floatingWindow.setAttribute("aria-modal", "false");
    floatingWindow.setAttribute("aria-labelledby", titleId);
    floatingWindow.style.zIndex = String(floatingPlotZIndex);
    const width = Math.max(420, Math.min(shellRect.width, window.innerWidth - 48));
    const height = Math.max(260, Math.min(shellRect.height + 44, window.innerHeight - 88));
    floatingWindow.style.width = `${Math.round(width)}px`;
    floatingWindow.style.height = `${Math.round(height)}px`;
    floatingWindow.style.left = `${Math.round(Math.max(16, Math.min(shellRect.left, window.innerWidth - width - 16)))}px`;
    floatingWindow.style.top = `${Math.round(Math.max(70, Math.min(shellRect.top, window.innerHeight - height - 16)))}px`;

    const header = document.createElement("header");
    header.className = "plot-float-header";
    header.innerHTML = `<strong id="${titleId}">${title}</strong>`;
    const redockButton = document.createElement("button");
    redockButton.type = "button";
    redockButton.className = "plot-redock-button";
    redockButton.dataset.redockPlot = "";
    redockButton.textContent = "Redock";
    header.append(redockButton);
    const body = document.createElement("div");
    body.className = "plot-float-body";
    body.append(shell);
    floatingWindow.append(header, body);
    document.body.append(floatingWindow);
    shell.classList.add("is-undocked");

    const bringToFront = () => {
      floatingPlotZIndex += 1;
      floatingWindow.style.zIndex = String(floatingPlotZIndex);
    };
    floatingWindow.addEventListener("pointerdown", bringToFront);

    let dragging = false;
    let dragStartX = 0;
    let dragStartY = 0;
    let windowStartLeft = 0;
    let windowStartTop = 0;
    header.addEventListener("pointerdown", event => {
      if (event.target.closest("button")) return;
      dragging = true;
      dragStartX = event.clientX;
      dragStartY = event.clientY;
      windowStartLeft = floatingWindow.offsetLeft;
      windowStartTop = floatingWindow.offsetTop;
      header.setPointerCapture(event.pointerId);
      event.preventDefault();
    });
    header.addEventListener("pointermove", event => {
      if (!dragging) return;
      const nextLeft = Math.max(0, Math.min(window.innerWidth - 80, windowStartLeft + event.clientX - dragStartX));
      const nextTop = Math.max(54, Math.min(window.innerHeight - 44, windowStartTop + event.clientY - dragStartY));
      floatingWindow.style.left = `${Math.round(nextLeft)}px`;
      floatingWindow.style.top = `${Math.round(nextTop)}px`;
    });
    const finishDrag = event => {
      if (!dragging) return;
      dragging = false;
      if (header.hasPointerCapture(event.pointerId)) header.releasePointerCapture(event.pointerId);
    };
    header.addEventListener("pointerup", finishDrag);
    header.addEventListener("pointercancel", finishDrag);

    const redock = () => {
      shell.classList.remove("is-undocked");
      placeholder.replaceWith(shell);
      floatingWindow.remove();
      undockButton.focus();
    };
    redockButton.addEventListener("click", redock);
    floatingWindow.addEventListener("keydown", event => {
      if (event.key === "Escape") redock();
    });
    redockButton.focus();
  });

  shell.append(undockButton);
}

if (!window.__technicalReportRedockBeforePrint) {
  window.__technicalReportRedockBeforePrint = true;
  window.addEventListener("beforeprint", () => {
    document.querySelectorAll("[data-redock-plot]").forEach(button => button.click());
  });
}

export async function initManualDegradationPlots() {
  const timeSvgs = [...document.querySelectorAll("[data-time-panel]")];
  const hysteresisSvg = document.querySelector("[data-hysteresis-svg]");
  if (timeSvgs.length !== 3 || !hysteresisSvg) return;

  const response = await fetch("data/manual-degradation-series.json", { cache: "no-store" });
  if (!response.ok) throw new Error(`Could not load manual degradation series: ${response.status}`);
  const payload = await response.json();
  const samples = payload.samples.map(([t, d, f, k]) => ({ t, d, f, k }));
  const limits = { minimum: samples[0].t, maximum: samples[samples.length - 1].t };
  const historyView = { x: [limits.minimum, limits.maximum], y: {} };
  const hysteresisView = { x: null, y: null };
  let activeTimeZoomPanel = null;
  let hysteresisZoomEnabled = false;
  let frame = 0;

  const panels = {
    displacement: { id: "displacement", label: "Displacement, d (mm)", value: sample => sample.d },
    force: { id: "force", label: "Force, F (kN)", value: sample => sample.f },
    stiffness: { id: "stiffness", label: "Stiffness, k (MN/m)", value: sample => sample.k },
  };
  const timeZoomButtons = [...document.querySelectorAll("[data-time-zoom]")];
  const hysteresisZoomButton = document.querySelector("[data-hysteresis-zoom]");
  [...timeSvgs, hysteresisSvg].forEach(svg => {
    installVerticalResize(svg);
    installPlotUndock(svg);
  });

  function render() {
    frame = 0;
    timeSvgs.forEach((svg, index) => {
      const panel = panels[svg.dataset.timePanel];
      renderTimePanel(svg, samples, panel, historyView.x, historyView.y[panel.id], index === timeSvgs.length - 1);
      svg.classList.toggle("is-zooming", activeTimeZoomPanel === panel.id);
    });
    timeZoomButtons.forEach(button => {
      button.setAttribute("aria-pressed", String(activeTimeZoomPanel === button.dataset.timeZoom));
    });
    renderHysteresis(hysteresisSvg, samples, hysteresisView);
    hysteresisSvg.classList.toggle("is-zooming", hysteresisZoomEnabled);
    hysteresisZoomButton?.setAttribute("aria-pressed", String(hysteresisZoomEnabled));
  }

  function scheduleRender() {
    if (frame) cancelAnimationFrame(frame);
    frame = requestAnimationFrame(render);
  }

  timeZoomButtons.forEach(button => {
    button.addEventListener("click", () => {
      const panelId = button.dataset.timeZoom;
      activeTimeZoomPanel = activeTimeZoomPanel === panelId ? null : panelId;
      scheduleRender();
    });
  });
  hysteresisZoomButton?.addEventListener("click", () => {
    hysteresisZoomEnabled = !hysteresisZoomEnabled;
    scheduleRender();
  });

  timeSvgs.forEach(svg => {
    installBoxZoom(svg, () => activeTimeZoomPanel === svg.dataset.timePanel, (rectangle, state) => {
      historyView.x = [
        invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
        invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
      ];
      historyView.y[state.panelId] = [
        invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
        invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
      ];
      scheduleRender();
    });
    svg.addEventListener("dblclick", event => {
      event.preventDefault();
      historyView.x = [limits.minimum, limits.maximum];
      historyView.y = {};
      scheduleRender();
    });
  });

  installBoxZoom(hysteresisSvg, () => hysteresisZoomEnabled, (rectangle, state) => {
    hysteresisView.x = [
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
    ];
    hysteresisView.y = [
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
    ];
    scheduleRender();
  });
  hysteresisSvg.addEventListener("dblclick", event => {
    event.preventDefault();
    hysteresisView.x = null;
    hysteresisView.y = null;
    scheduleRender();
  });

  const resizeObserver = new ResizeObserver(scheduleRender);
  [...timeSvgs, hysteresisSvg].forEach(svg => resizeObserver.observe(svg));

  render();
}

export async function initCyclicProtocolPlots() {
  const timeSvg = document.querySelector("[data-cyclic-time-svg]");
  const hysteresisSvg = document.querySelector("[data-cyclic-hysteresis]");
  if (!timeSvg || !hysteresisSvg) return;

  const response = await fetch("data/bouc-wen-cyclic-protocol.json", { cache: "no-store" });
  if (!response.ok) throw new Error(`Could not load Bouc-Wen cyclic protocol: ${response.status}`);
  const payload = await response.json();
  const verifiedSamples = payload.samples.map(([t, d, f, energy, stage]) => ({ t, d, f, energy, stage }));
  let hysteresisSamples = verifiedSamples;
  const limits = { minimum: verifiedSamples[0].t, maximum: verifiedSamples[verifiedSamples.length - 1].t };
  const timeView = { x: [limits.minimum, limits.maximum], y: null };
  const hysteresisView = { x: null, y: null };
  const timePanel = { id: "cyclic-displacement", label: "Fixed AISC direct true displacement, d (mm)", value: sample => sample.d };
  const timeZoomButton = document.querySelector("[data-cyclic-time-zoom]");
  const hysteresisZoomButton = document.querySelector("[data-cyclic-hysteresis-zoom]");
  const explorer = document.querySelector("[data-cyclic-explorer]");
  const parameterInputs = [...document.querySelectorAll("[data-cyclic-parameter]")];
  const resetButton = explorer?.querySelector("[data-cyclic-reset]");
  const explorerStatus = explorer?.querySelector("[data-cyclic-status]");
  const model = payload.model || {};
  const calibratedParameters = {
    alpha: Number(model.linear_fraction ?? 0.001),
    beta: Number(model.beta_per_mm_to_n ?? 0.129055507692),
    gamma: Number(model.gamma_per_mm_to_n ?? 0.038716652308),
    n: Number(model.n ?? 8),
    k0: Number(model.k0_kn_per_mm ?? 1.19),
    deltaEta: Number(model.delta_eta_per_mm2 ?? 0),
    deltaBeta: Number(model.delta_beta_per_mm2 ?? 0),
    deltaGamma: Number(model.delta_gamma_per_mm2 ?? 0),
  };
  const nativeRateHz = Number(payload.metrics?.native_rate_hz ?? 4096);
  let previewActive = false;
  let timeZoomEnabled = false;
  let hysteresisZoomEnabled = false;
  let frame = 0;
  let previewTimer = 0;

  [timeSvg, hysteresisSvg].forEach(svg => {
    installVerticalResize(svg);
    installPlotUndock(svg);
  });

  function render() {
    frame = 0;
    renderTimePanel(timeSvg, verifiedSamples, timePanel, timeView.x, timeView.y, true, {
      clipPrefix: "cyclicTimeClip",
      seriesClass: "cyclic-series",
      timeAxisLabel: "Protocol pseudo-time (s; 6 s/cycle)",
      ariaLabel: `Fixed AISC 341 direct true displacement from ${timeView.x[0].toFixed(2)} to ${timeView.x[1].toFixed(2)} seconds of plotting pseudo-time; the force trace uses the one committed non-degrading parameter set`,
    });
    renderHysteresis(hysteresisSvg, hysteresisSamples, hysteresisView, {
      clipId: "cyclicHysteresisClip",
      seriesClass: "cyclic-series",
      xAxisLabel: "Fixed direct true displacement, d (mm)",
      yAxisLabel: "Bouc-Wen restoring force, F (kN)",
      ariaLabel: previewActive
        ? "Exploratory browser-replayed hysteresis under the unchanged AISC 341 direct displacement sequence; not a verified or physically validated result"
        : "Python-evaluated hysteresis of calibrated direct cyclic set B under the AISC 341 direct displacement sequence",
    });
    timeSvg.classList.toggle("is-zooming", timeZoomEnabled);
    hysteresisSvg.classList.toggle("is-zooming", hysteresisZoomEnabled);
    timeZoomButton?.setAttribute("aria-pressed", String(timeZoomEnabled));
    hysteresisZoomButton?.setAttribute("aria-pressed", String(hysteresisZoomEnabled));
  }

  function scheduleRender() {
    if (frame) cancelAnimationFrame(frame);
    frame = requestAnimationFrame(render);
  }

  function parameterValues() {
    return parameterInputs.reduce((values, input) => {
      values[input.dataset.cyclicParameter] = Number(input.value);
      return values;
    }, {});
  }

  function formatParameter(name, value) {
    if (name === "alpha") return `${value.toFixed(4)} (${(100 * value).toFixed(2)}%)`;
    if (name === "n") return value.toFixed(2);
    if (name.startsWith("delta")) return value.toFixed(6);
    if (name === "k0") return value.toFixed(3);
    return value.toFixed(6);
  }

  function formatMargin(value) {
    return Math.abs(value) < 0.01 ? value.toExponential(3) : value.toFixed(6);
  }

  function updateParameterReadouts(parameters) {
    Object.entries(parameters).forEach(([name, value]) => {
      const output = explorer?.querySelector(`[data-cyclic-output="${name}"]`);
      if (output) output.value = formatParameter(name, value);
    });
  }

  function matchesCalibration(parameters) {
    return Object.keys(calibratedParameters).every(name => {
      const input = parameterInputs.find(candidate => candidate.dataset.cyclicParameter === name);
      const inputStep = Number(input?.step);
      const tolerance = Number.isFinite(inputStep) && inputStep > 0
        ? 0.5 * inputStep + 1e-12
        : 1e-12;
      return Math.abs(parameters[name] - calibratedParameters[name]) <= tolerance;
    });
  }

  function replayDirectIncrement(parameters) {
    const replayed = new Array(verifiedSamples.length);
    let z = 0;
    let energy = 0;
    let minimumEffectiveMargin = Infinity;
    replayed[0] = { ...verifiedSamples[0], f: 0, energy: 0 };

    for (let index = 1; index < verifiedSamples.length; index += 1) {
      const source = verifiedSamples[index];
      const previousSource = verifiedSamples[index - 1];
      const displacementIncrement = source.d - previousSource.d;
      const substepCount = Math.max(1, Math.round((source.t - previousSource.t) * nativeRateHz));
      const dx = displacementIncrement / substepCount;

      for (let substep = 0; substep < substepCount; substep += 1) {
        const nuBeta = 1 + parameters.deltaBeta * energy;
        const nuGamma = 1 + parameters.deltaGamma * energy;
        const eta = Math.max(1, 1 + parameters.deltaEta * energy);
        const betaEffective = nuBeta * parameters.beta;
        const gammaEffective = nuGamma * parameters.gamma;
        minimumEffectiveMargin = Math.min(minimumEffectiveMargin, betaEffective - Math.abs(gammaEffective));
        const absoluteZ = Math.abs(z);
        const zNew = z + (
          dx
          - betaEffective * Math.abs(dx) * z * absoluteZ ** (parameters.n - 1)
          - gammaEffective * dx * absoluteZ ** parameters.n
        ) / eta;
        const energyNew = Math.max(0, energy + 0.5 * (z + zNew) * dx);
        if (![nuBeta, nuGamma, eta, betaEffective, gammaEffective, zNew, energyNew].every(Number.isFinite)) {
          return { finite: false, samples: null, minimumEffectiveMargin };
        }
        z = zNew;
        energy = energyNew;
      }

      const force = parameters.k0 * (parameters.alpha * source.d + (1 - parameters.alpha) * z);
      if (!Number.isFinite(force)) return { finite: false, samples: null, minimumEffectiveMargin };
      replayed[index] = { ...source, f: force, energy };
    }

    const finalBetaEffective = (1 + parameters.deltaBeta * energy) * parameters.beta;
    const finalGammaEffective = (1 + parameters.deltaGamma * energy) * parameters.gamma;
    minimumEffectiveMargin = Math.min(minimumEffectiveMargin, finalBetaEffective - Math.abs(finalGammaEffective));
    return {
      finite: Number.isFinite(minimumEffectiveMargin),
      samples: replayed,
      minimumEffectiveMargin,
      finalEnergy: energy,
    };
  }

  function setExplorerStatus(title, detail, warning = false) {
    if (!explorerStatus) return;
    explorerStatus.classList.toggle("is-warning", warning);
    explorerStatus.innerHTML = `<strong>${title}</strong><span>${detail}</span>`;
  }

  function applyExplorerParameters() {
    previewTimer = 0;
    if (!parameterInputs.length) {
      hysteresisSamples = verifiedSamples;
      previewActive = false;
      hysteresisView.x = null;
      hysteresisView.y = null;
      scheduleRender();
      return;
    }
    const parameters = parameterValues();
    updateParameterReadouts(parameters);

    if (matchesCalibration(parameters)) {
      hysteresisSamples = verifiedSamples;
      previewActive = false;
      updateParameterReadouts(calibratedParameters);
      resetButton?.setAttribute("disabled", "");
      const verifiedMargin = Number(payload.metrics?.minimum_beta_gamma_margin);
      setExplorerStatus(
        "Calibrated Python trace",
        `Showing the committed verified samples; α = ${parameters.alpha.toFixed(4)} means ${(100 * parameters.alpha).toFixed(2)}% of k₀${Number.isFinite(verifiedMargin) ? `; minimum βeff - |γeff| = ${formatMargin(verifiedMargin)}` : ""}.`,
      );
    } else {
      previewActive = true;
      resetButton?.removeAttribute("disabled");
      const replay = replayDirectIncrement(parameters);
      if (!replay.finite) {
        setExplorerStatus(
          "Preview is non-finite",
          "The selected direct increment update overflowed. The plot is held at the last finite trace; reduce n, the shape values, or the degradation values.",
          true,
        );
      } else {
        hysteresisSamples = replay.samples;
        const peakForce = Math.max(...hysteresisSamples.map(sample => Math.abs(sample.f)));
        if (replay.minimumEffectiveMargin <= 0) {
          setExplorerStatus(
            "Physical-admissibility warning",
            `Minimum βeff - |γeff| = ${formatMargin(replay.minimumEffectiveMargin)} ≤ 0 during the replay. The preview is drawn, but this set violates the accepted bounded-loop condition and is not validated.`,
            true,
          );
        } else {
          setExplorerStatus(
            "Browser preview — not validation",
            `Peak |F| = ${peakForce.toFixed(3)} kN; final energy = ${replay.finalEnergy.toFixed(3)} mm²; minimum βeff - |γeff| = ${formatMargin(replay.minimumEffectiveMargin)}. The AISC displacement remains fixed.`,
          );
        }
      }
    }
    hysteresisView.x = null;
    hysteresisView.y = null;
    scheduleRender();
  }

  function scheduleExplorerUpdate() {
    updateParameterReadouts(parameterValues());
    if (previewTimer) clearTimeout(previewTimer);
    previewTimer = window.setTimeout(applyExplorerParameters, 90);
  }

  parameterInputs.forEach(input => input.addEventListener("input", scheduleExplorerUpdate));
  resetButton?.addEventListener("click", () => {
    parameterInputs.forEach(input => {
      input.value = String(calibratedParameters[input.dataset.cyclicParameter]);
    });
    if (previewTimer) clearTimeout(previewTimer);
    applyExplorerParameters();
  });

  timeZoomButton?.addEventListener("click", () => {
    timeZoomEnabled = !timeZoomEnabled;
    scheduleRender();
  });
  hysteresisZoomButton?.addEventListener("click", () => {
    hysteresisZoomEnabled = !hysteresisZoomEnabled;
    scheduleRender();
  });

  installBoxZoom(timeSvg, () => timeZoomEnabled, (rectangle, state) => {
    timeView.x = [
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
    ];
    timeView.y = [
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
    ];
    scheduleRender();
  });
  timeSvg.addEventListener("dblclick", event => {
    event.preventDefault();
    timeView.x = [limits.minimum, limits.maximum];
    timeView.y = null;
    scheduleRender();
  });

  installBoxZoom(hysteresisSvg, () => hysteresisZoomEnabled, (rectangle, state) => {
    hysteresisView.x = [
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
    ];
    hysteresisView.y = [
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
    ];
    scheduleRender();
  });
  hysteresisSvg.addEventListener("dblclick", event => {
    event.preventDefault();
    hysteresisView.x = null;
    hysteresisView.y = null;
    scheduleRender();
  });

  const resizeObserver = new ResizeObserver(scheduleRender);
  [timeSvg, hysteresisSvg].forEach(svg => resizeObserver.observe(svg));
  parameterInputs.forEach(input => {
    input.value = String(calibratedParameters[input.dataset.cyclicParameter]);
  });
  updateParameterReadouts(calibratedParameters);
  resetButton?.setAttribute("disabled", "");
  applyExplorerParameters();
}

export async function initBoucWenComparison() {
  const comparisonSvgs = [...document.querySelectorAll("[data-comparison-panel]")];
  const comparisonHysteresisSvg = document.querySelector("[data-comparison-hysteresis]");
  if (comparisonSvgs.length !== 4 || !comparisonHysteresisSvg) return;

  const response = await fetch("data/bouc-wen-comparison.json", { cache: "no-store" });
  if (!response.ok) throw new Error(`Could not load Bouc-Wen comparison: ${response.status}`);
  const payload = await response.json();
  const variantButtons = [...document.querySelectorAll("[data-lse-window]")];
  const variantStatus = document.querySelector("[data-lse-window-status]");
  let activeVariantKey = payload.model.default_variant;
  let activeVariant = payload.variants[activeVariantKey];
  if (!activeVariant) throw new Error(`Unknown default LSE variant: ${activeVariantKey}`);

  function samplesForVariant(variant) {
    if (variant.samples.length !== payload.manual_samples.length) {
      throw new Error(`LSE variant ${variant.label} does not align with the manual time base.`);
    }
    return payload.manual_samples.map(([t, dOld, fOld, kOld, ncfOld], index) => {
      const [dNew, fNew, kNew, ncfNew, ncfHeld] = variant.samples[index];
      return { t, dOld, dNew, fOld, fNew, kOld, kNew, ncfOld, ncfNew, ncfHeld };
    });
  }

  let samples = samplesForVariant(activeVariant);
  const limits = { minimum: samples[0].t, maximum: samples[samples.length - 1].t };
  const view = { x: [limits.minimum, limits.maximum], y: {} };
  const hysteresisView = { x: null, y: null };
  const visibility = { baseline: true, boucWen: true };
  let currentTime = limits.maximum;
  let activeZoomPanel = null;
  let hysteresisZoomEnabled = false;
  let frame = 0;

  const panels = {
    displacement: { id: "displacement", label: "First-floor displacement, x₁ (mm)", oldValue: sample => sample.dOld, newValue: sample => sample.dNew },
    force: { id: "force", label: "Restoring force, F (kN)", oldValue: sample => sample.fOld, newValue: sample => sample.fNew },
    stiffness: { id: "stiffness", label: "Stiffness signal (MN/m): scheduled reference / 0.5 s moving LSE", oldValue: sample => sample.kOld, newValue: sample => sample.kNew },
    ncf: { id: "ncf", label: "NCF margin, b_g", oldValue: sample => sample.ncfOld, newValue: sample => sample.ncfNew, counterfactualValue: sample => sample.ncfHeld },
  };
  const zoomButtons = [...document.querySelectorAll("[data-comparison-zoom]")];
  const legendButtons = [...document.querySelectorAll("[data-comparison-series-toggle]")];
  const hysteresisZoomButton = document.querySelector("[data-comparison-hysteresis-zoom]");
  const cursorSlider = document.querySelector("[data-time-cursor]");
  const cursorEntry = document.querySelector("[data-time-entry]");
  const cursorOutput = document.querySelector("[data-time-cursor-output]");
  [...comparisonSvgs, comparisonHysteresisSvg].forEach(svg => {
    installVerticalResize(svg);
    installPlotUndock(svg);
  });

  [cursorSlider, cursorEntry].forEach(control => {
    if (!control) return;
    control.min = String(limits.minimum);
    control.max = String(limits.maximum);
    control.value = limits.maximum.toFixed(3);
  });

  function setCurrentTime(value, normalizeEntry = true) {
    if (!Number.isFinite(value)) return;
    currentTime = Math.min(limits.maximum, Math.max(limits.minimum, value));
    if (cursorSlider) cursorSlider.value = String(currentTime);
    if (normalizeEntry && cursorEntry) cursorEntry.value = currentTime.toFixed(3);
    if (cursorOutput) cursorOutput.value = `${currentTime.toFixed(3)} s`;
    scheduleRender();
  }

  function updateVariantContent() {
    const calibration = activeVariant.calibration;
    const retuning = activeVariant.closed_loop_retuning;
    const firstMinimumFactor = calibration.first_min_stiffness_factor;
    const values = {
      "window-label": activeVariant.label,
      "switch-time": retuning.switch_time_s.toFixed(4),
      "first-min-time": calibration.first_min_stiffness_time_s.toFixed(4),
      "first-min-detail": `s; minimum ${firstMinimumFactor.toFixed(6)} k₀`,
      "post-switch-ncf": retuning.post_switch_min_ncf.toFixed(6),
      "held-min-ncf": calibration.held_controller_min_ncf_before_safety_stop.toFixed(6),
      "peak-displacement": retuning.switched_peak_abs_displacement_mm.toFixed(4),
      "peak-detail": `mm peak; tail RMS ${retuning.switched_tail_rms_mm.toFixed(4)} mm`,
    };
    Object.entries(values).forEach(([field, value]) => {
      document.querySelectorAll(`[data-variant-field="${field}"]`).forEach(element => {
        element.textContent = value;
      });
    });
    variantButtons.forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.lseWindow === activeVariantKey));
    });
    if (variantStatus) variantStatus.value = `Showing the ${activeVariant.label} Python run`;
  }

  function selectVariant(variantKey) {
    if (!payload.variants[variantKey] || variantKey === activeVariantKey) return;
    activeVariantKey = variantKey;
    activeVariant = payload.variants[activeVariantKey];
    samples = samplesForVariant(activeVariant);
    view.x = [limits.minimum, limits.maximum];
    view.y = {};
    hysteresisView.x = null;
    hysteresisView.y = null;
    activeZoomPanel = null;
    hysteresisZoomEnabled = false;
    updateVariantContent();
    scheduleRender();
  }

  function render() {
    frame = 0;
    comparisonSvgs.forEach((svg, index) => {
      const panel = panels[svg.dataset.comparisonPanel];
      renderComparisonPanel(
        svg,
        samples,
        panel,
        view.x,
        view.y[panel.id],
        activeVariant.calibration,
        visibility,
        currentTime,
        index === comparisonSvgs.length - 1,
        activeVariant.label,
      );
      svg.classList.toggle("is-zooming", activeZoomPanel === panel.id);
    });
    zoomButtons.forEach(button => {
      button.setAttribute("aria-pressed", String(activeZoomPanel === button.dataset.comparisonZoom));
    });
    legendButtons.forEach(button => {
      const series = button.dataset.comparisonSeriesToggle;
      button.setAttribute("aria-pressed", String(series === "baseline" ? visibility.baseline : visibility.boucWen));
    });
    renderComparisonHysteresis(comparisonHysteresisSvg, samples, hysteresisView, visibility, currentTime, activeVariant.label);
    comparisonHysteresisSvg.classList.toggle("is-zooming", hysteresisZoomEnabled);
    hysteresisZoomButton?.setAttribute("aria-pressed", String(hysteresisZoomEnabled));
  }

  function scheduleRender() {
    if (frame) cancelAnimationFrame(frame);
    frame = requestAnimationFrame(render);
  }

  zoomButtons.forEach(button => {
    button.addEventListener("click", () => {
      const panelId = button.dataset.comparisonZoom;
      activeZoomPanel = activeZoomPanel === panelId ? null : panelId;
      scheduleRender();
    });
  });
  legendButtons.forEach(button => {
    button.addEventListener("click", () => {
      if (button.dataset.comparisonSeriesToggle === "baseline") visibility.baseline = !visibility.baseline;
      else visibility.boucWen = !visibility.boucWen;
      scheduleRender();
    });
  });
  variantButtons.forEach(button => {
    button.addEventListener("click", () => selectVariant(button.dataset.lseWindow));
  });
  cursorSlider?.addEventListener("input", () => setCurrentTime(Number(cursorSlider.value)));
  cursorEntry?.addEventListener("input", () => {
    const value = Number(cursorEntry.value);
    if (cursorEntry.value.trim() && Number.isFinite(value)) setCurrentTime(value, false);
  });
  cursorEntry?.addEventListener("change", () => setCurrentTime(Number(cursorEntry.value)));
  hysteresisZoomButton?.addEventListener("click", () => {
    hysteresisZoomEnabled = !hysteresisZoomEnabled;
    scheduleRender();
  });

  comparisonSvgs.forEach(svg => {
    installBoxZoom(svg, () => activeZoomPanel === svg.dataset.comparisonPanel, (rectangle, state) => {
      view.x = [
        invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
        invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
      ];
      view.y[state.panelId] = [
        invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
        invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
      ];
      scheduleRender();
    });
    svg.addEventListener("dblclick", event => {
      event.preventDefault();
      view.x = [limits.minimum, limits.maximum];
      view.y = {};
      scheduleRender();
    });
  });

  installBoxZoom(comparisonHysteresisSvg, () => hysteresisZoomEnabled, (rectangle, state) => {
    hysteresisView.x = [
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.left),
      invert(state.xDomain, [state.bounds.left, state.bounds.right], rectangle.right),
    ];
    hysteresisView.y = [
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.bottom),
      invert(state.yDomain, [state.bounds.bottom, state.bounds.top], rectangle.top),
    ];
    scheduleRender();
  });
  comparisonHysteresisSvg.addEventListener("dblclick", event => {
    event.preventDefault();
    hysteresisView.x = null;
    hysteresisView.y = null;
    scheduleRender();
  });

  const resizeObserver = new ResizeObserver(scheduleRender);
  [...comparisonSvgs, comparisonHysteresisSvg].forEach(svg => resizeObserver.observe(svg));

  updateVariantContent();
  render();
  if (payload.case_ii) initNoSwitchScenario(payload);
}
