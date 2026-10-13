"use strict";

import { MissingData, caseSeed, damageWindow, describeCase, downloadJson, fetchJson, finite, loadRun, loadSignals, runPath, unsafeIntervals, intervals } from "./bench-data.js";
import { axis, baseLayout, line, plotConfig, signalColors, staticConfig, token, withAlpha } from "./interactive-plot.js";

const $ = id => document.getElementById(id);
const fmt = (value, digits) => Number.isFinite(value) ? value.toFixed(digits) : "–";
const fmtRough = value => Number.isFinite(value) ? (Math.abs(value) < 1 ? value.toPrecision(3) : value.toFixed(2)) : "–";
const escape = text => String(text).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" })[c]);

let cfg;
let manifest;
let state;
let current = { run: null, compare: null };
let requestId = 0;
let matrixBound = false;
let detailBound = false;
let signalRequest = 0;
const narrow = window.matchMedia("(max-width: 720px)");

const el = {};

function shortName(id) {
  return cfg.shortNames?.[id] || manifest.methods.find(m => m.id === id)?.label || id;
}
function methodLabel(id) {
  return manifest.methods.find(m => m.id === id)?.label || shortName(id);
}
function scenario() {
  return manifest.scenarios.find(s => s.id === state.scenario) || manifest.scenarios[0];
}
function idleWindow() {
  const s = scenario();
  if (!s?.idle) return null;
  return Array.isArray(s.idle) ? s.idle : cfg.idleWindow;
}
function target(run) { return run?.target ?? manifest.target; }
function threshold(run) { return run?.unsafeThreshold ?? manifest.unsafeThreshold; }
function scoreStart(run) { return run?.scoreStart ?? manifest.scoreStart; }
function caseOf(run, id) { return run?.cases.find(c => Number(c.id) === Number(id)); }

function setStatus(text, kind = "info") {
  el.status.textContent = text;
  el.status.dataset.kind = kind;
}

function writeUrl() {
  const params = new URLSearchParams({ s: state.scenario, m: state.method, k: state.compare, c: state.caseId });
  history.replaceState(null, "", `?${params}${location.hash}`);
}

function readUrl() {
  const params = new URLSearchParams(location.search);
  const has = (list, id) => list.some(item => item.id === id);
  const methodIds = manifest.methods;
  const preferred = has(methodIds, cfg.defaultMethod) ? cfg.defaultMethod : cfg.fallbackMethod;
  state = {
    scenario: has(manifest.scenarios, params.get("s")) ? params.get("s") : cfg.defaultScenario,
    method: has(methodIds, params.get("m")) ? params.get("m") : preferred,
    compare: params.get("k") === "none" || has(methodIds, params.get("k")) ? params.get("k") : cfg.defaultCompare,
    caseId: Math.min(8, Math.max(1, Number(params.get("c")) || 1)),
    window: "full",
    rev: 0
  };
}

/* ---------- controls ---------- */

function methodOptions(includeNone) {
  const known = new Set();
  const groups = cfg.methodGroups.map(group => {
    const ids = group.ids.filter(id => manifest.methods.some(m => m.id === id));
    ids.forEach(id => known.add(id));
    return ids.length ? `<optgroup label="${escape(group.label)}">${ids.map(id => `<option value="${id}">${escape(shortName(id))} · ${escape(methodLabel(id))}</option>`).join("")}</optgroup>` : "";
  });
  const rest = manifest.methods.filter(m => !known.has(m.id));
  if (rest.length) groups.push(`<optgroup label="Other">${rest.map(m => `<option value="${m.id}">${escape(m.label)}</option>`).join("")}</optgroup>`);
  return (includeNone ? `<option value="none">No comparison</option>` : "") + groups.join("");
}

function buildControls() {
  el.scenarios.innerHTML = manifest.scenarios.map(s => `
    <label class="segment"><input type="radio" name="benchScenario" value="${s.id}">
      <span><strong>${escape(s.label)}</strong><span class="segment-meta">${s.idle ? `u = 0, ${(Array.isArray(s.idle) ? s.idle : cfg.idleWindow).join("–")} s, seeds 11 12 21 22` : `seeds ${[11, 12, 21, 22].map(k => Number(s.seedOffset || 0) + k).join(" ")}`}</span></span>
    </label>`).join("");
  el.method.innerHTML = methodOptions(false);
  el.compare.innerHTML = methodOptions(true);
  el.shortcuts.innerHTML = cfg.shortcuts.filter(id => manifest.methods.some(m => m.id === id))
    .map(id => `<button type="button" class="chip" data-method="${id}">${escape(shortName(id))}</button>`).join("");
  el.caseSelect.innerHTML = manifest.cases.map(c => `<option value="${c.id}">Case ${c.id} · ${describeCase(c).text}</option>`).join("");

  el.scenarios.addEventListener("change", event => update({ scenario: event.target.value, window: "full" }));
  el.method.addEventListener("change", () => update({ method: el.method.value }));
  el.compare.addEventListener("change", () => update({ compare: el.compare.value }));
  el.shortcuts.addEventListener("click", event => {
    const button = event.target.closest("[data-method]");
    if (button) update({ method: button.dataset.method });
  });
  el.strip.addEventListener("click", event => {
    const button = event.target.closest("[data-case]");
    if (button) selectCase(Number(button.dataset.case), true);
  });
  el.caseSelect.addEventListener("change", () => selectCase(Number(el.caseSelect.value)));
  el.caseSlider.addEventListener("input", () => selectCase(Number(el.caseSlider.value)));
  el.windows.addEventListener("click", event => {
    const button = event.target.closest("[data-window]");
    if (!button || button.disabled) return;
    state.window = button.dataset.window === "reset" ? state.window : button.dataset.window;
    state.rev += 1;
    syncControls();
    renderDetail();
    syncSignalRange();
  });
  el.caseJson.addEventListener("click", () => {
    const item = caseOf(current.run, state.caseId);
    if (item) downloadJson(`${state.scenario}_${state.method}_case-${state.caseId}.json`, { scenarioId: state.scenario, methodId: state.method, target: target(current.run), unsafeThreshold: threshold(current.run), scoreStart: scoreStart(current.run), case: item });
  });
  el.traces.addEventListener("toggle", () => { if (el.traces.open) renderSignals(); });
  document.addEventListener("click", event => {
    const button = event.target.closest("[data-jump]");
    if (button) jump(cfg.jumps[Number(button.dataset.jump)]);
  });
  document.addEventListener("bench:jump", event => jump(event.detail));
  $("jumpRow").insertAdjacentHTML("beforeend", (cfg.jumps || []).map((item, i) => `<button type="button" class="chip" data-jump="${i}">${escape(item.label)}</button>`).join(""));
  document.querySelectorAll("[data-jump]").forEach(button => { button.disabled = false; });
  narrow.addEventListener("change", () => current.run && renderMatrix());
  document.addEventListener("report:article", event => {
    if (event.detail.id === "article-1") [el.matrix, el.detail, el.signalPlot].forEach(host => host.data && Plotly.Plots.resize(host));
  });
}

function syncControls() {
  el.scenarios.querySelectorAll("input").forEach(input => { input.checked = input.value === state.scenario; });
  el.method.value = state.method;
  el.compare.value = state.compare;
  el.shortcuts.querySelectorAll("[data-method]").forEach(button => button.setAttribute("aria-pressed", String(button.dataset.method === state.method)));
  el.caseSelect.value = String(state.caseId);
  el.caseSlider.value = String(state.caseId);
  el.caseValue.textContent = `Case ${state.caseId}`;
  el.strip.querySelectorAll("[data-case]").forEach(button => button.setAttribute("aria-pressed", String(Number(button.dataset.case) === state.caseId)));
  const idle = idleWindow();
  el.windows.querySelectorAll("[data-window]").forEach(button => {
    if (button.dataset.window === "idle") {
      button.disabled = !idle;
      button.title = idle ? `Zoom to ${idle[0] - 5}–${idle[1] + 5} s` : "Only the drive-idle-drive scenario has an idle window";
    }
    if (button.dataset.window !== "reset") button.setAttribute("aria-pressed", String(button.dataset.window === state.window));
  });
}

function update(patch) {
  Object.assign(state, patch);
  if (state.window === "idle" && !idleWindow()) state.window = "full";
  load();
}

function selectCase(id, scroll = false) {
  if (id === state.caseId && !scroll) return;
  state.caseId = id;
  syncControls();
  writeUrl();
  if (!current.run) return;
  renderMatrix();
  renderDetail();
  renderTable();
  if (el.traces.open) renderSignals();
  if (scroll) $("viewer-detail").scrollIntoView({ behavior: "smooth", block: "start" });
}

function jump(target) {
  if (!target) return;
  document.dispatchEvent(new CustomEvent("report:open", { detail: { id: "article-1", hash: "#viewer-detail" } }));
  Object.assign(state, { scenario: target.scenario, method: target.method, caseId: target.case ?? state.caseId, window: target.window || "full" });
  if (state.window === "idle" && !idleWindow()) state.window = "full";
  state.rev += 1;
  load();
}

/* ---------- data flow ---------- */

async function load() {
  const id = ++requestId;
  syncControls();
  writeUrl();
  setStatus(`Loading ${shortName(state.method)} · ${scenario().label}`, "busy");
  [el.matrix, el.detail].forEach(host => host.setAttribute("aria-busy", "true"));
  const wantCompare = state.compare && state.compare !== "none" && state.compare !== state.method;
  const [primary, other] = await Promise.allSettled([
    loadRun(state.scenario, state.method),
    wantCompare ? loadRun(state.scenario, state.compare) : Promise.resolve(null)
  ]);
  if (id !== requestId) return;
  [el.matrix, el.detail].forEach(host => host.removeAttribute("aria-busy"));
  if (primary.status === "rejected") {
    current = { run: null, compare: null };
    showMissing(primary.reason);
    return;
  }
  current = { run: primary.value, compare: other.status === "fulfilled" ? other.value : null };
  el.empty.hidden = true;
  const note = wantCompare && !current.compare ? ` Comparison run ${runPath(state.scenario, state.compare)} is not available.` : "";
  setStatus(`${methodLabel(state.method)} · ${scenario().label}.${note}`, note ? "warn" : "info");
  try {
    renderAll();
  } catch (error) {
    console.error(error);
    setStatus(`Could not draw ${runPath(state.scenario, state.method)}: ${error.message}`, "warn");
  }
}

function showMissing(error) {
  const path = error instanceof MissingData ? error.path : runPath(state.scenario, state.method);
  setStatus(`No exported run at ${path}. Pick another method or scenario.`, "warn");
  el.empty.hidden = false;
  el.empty.textContent = `${shortName(state.method)} has no ${scenario().label} run in data/runs. The export may still be running, or this combination was not part of the study.`;
  [el.matrix, el.detail].forEach(host => Plotly.purge(host));
  matrixBound = false;
  detailBound = false;
  el.strip.querySelectorAll(".case-metrics").forEach(node => { node.textContent = "no run"; });
  el.metricBody.innerHTML = "";
}

function renderAll() {
  renderStrip();
  renderMatrix();
  renderDetail();
  renderTable();
  renderDownloads();
  if (el.traces.open) renderSignals();
}

/* ---------- case strip ---------- */

function buildStrip() {
  const groups = [false, true].map(adaptive => {
    const cases = manifest.cases.filter(c => Boolean(c.adaptive) === adaptive);
    return `<div class="case-group" role="group" aria-label="λ ${adaptive ? "active" : "fixed"} cases">
      <h3 class="case-group-title">λ ${adaptive ? "active" : "fixed at 1"} · Cases ${cases[0].id}–${cases[cases.length - 1].id}${adaptive ? " · true margin depends on the method" : " · same true margin for every method"}</h3>
      <div class="case-row">${cases.map(c => {
        const d = describeCase(c);
        return `<button type="button" class="case-button" data-case="${c.id}" aria-pressed="false">
          <span class="case-id">Case ${c.id}</span>
          <span class="case-desc">${d.sudden ? "Sudden" : "Gradual"} · ${d.wide ? "wide" : "narrow"}</span>
          <span class="case-seed" data-seed>seed –</span>
          <span class="case-metrics" data-metrics>loading</span>
        </button>`;
      }).join("")}</div></div>`;
  });
  el.strip.innerHTML = groups.join("");
}

function renderStrip() {
  const offset = scenario().seedOffset;
  el.strip.querySelectorAll("[data-case]").forEach(button => {
    const item = caseOf(current.run, button.dataset.case);
    button.querySelector("[data-seed]").textContent = item ? `seed ${caseSeed(item, offset)}` : "seed –";
    const metrics = button.querySelector("[data-metrics]");
    if (!item) { metrics.textContent = "no data"; return; }
    const unsafe = item.metrics.unsafe;
    button.classList.toggle("is-fixed", !item.adaptive);
    metrics.innerHTML = `<span class="tape-mark${unsafe > 0 ? " is-hit" : ""}" aria-hidden="true"></span><span>${fmt(unsafe, 1)} % unsafe</span><span>err ${fmt(item.metrics.err, 4)}</span>`;
    button.setAttribute("aria-label", `Case ${item.id}, ${describeCase(item).text}, seed ${caseSeed(item, offset)}, ${fmt(unsafe, 1)} percent unsafe, mean error ${fmt(item.metrics.err, 4)}`);
  });
}

/* ---------- eight-case matrix ---------- */

function marginRange(runs) {
  const values = runs.flatMap(run => run ? run.cases.flatMap(c => finite([...c.b_est, ...c.b_true])) : []);
  let lo = Math.min(...values, threshold(current.run));
  let hi = Math.max(...values, target(current.run));
  const pad = 0.08 * (hi - lo || 0.1);
  return [lo - pad, hi + pad];
}

function damageShapes(item, xref, yref) {
  const c = signalColors();
  const ramp = intervals(item.tc, i => item.delta[i] > 0 && item.delta[i] < 0.999);
  const full = intervals(item.tc, i => item.delta[i] >= 0.999);
  return [
    ...ramp.map(([x0, x1]) => ({ type: "rect", xref, yref, x0, x1, y0: 0, y1: 1, layer: "below", line: { width: 0 }, fillcolor: withAlpha(c.damage, 0.07) })),
    ...full.map(([x0, x1]) => ({ type: "rect", xref, yref, x0, x1, y0: 0, y1: 1, layer: "below", line: { width: 0 }, fillcolor: withAlpha(c.damage, 0.14) }))
  ];
}

function idleShape(xref, yref) {
  const idle = idleWindow();
  if (!idle) return [];
  const c = signalColors();
  return [{ type: "rect", xref, yref, x0: idle[0], x1: idle[1], y0: 0, y1: 1, layer: "below", line: { width: 1, dash: "dot", color: withAlpha(c.idle, 0.7) }, fillcolor: withAlpha(c.idle, 0.12) }];
}

function tapeShapes(item, run, xref, yref, y0, y1, solid) {
  const c = signalColors();
  const color = item.adaptive ? c.unsafe : withAlpha(c.unsafe, 0.5);
  return unsafeIntervals(item, threshold(run), scoreStart(run)).map(([x0, x1]) => ({
    type: "rect", xref, yref, x0, x1, y0, y1, layer: "above",
    line: { width: solid ? 0 : 1.2, color },
    fillcolor: solid ? color : "rgba(0,0,0,0)"
  }));
}

function renderMatrix() {
  const run = current.run;
  if (!run) return;
  const c = signalColors();
  const cols = narrow.matches ? 1 : 2;
  const rows = Math.ceil(run.cases.length / cols);
  const header = 48, panel = narrow.matches ? 140 : 124, gap = 30, mt = 8, mb = 46;
  const height = mt + rows * (header + panel + gap) - gap + mb;
  const yr = marginRange([run]);
  const tmax = Math.max(...run.cases[0].tc);
  const layout = baseLayout({
    height,
    margin: { l: 56, r: 12, t: mt, b: mb },
    showlegend: false,
    hovermode: "x",
    dragmode: false,
    uirevision: `matrix|${cols}`,
    shapes: [],
    annotations: []
  });
  const traces = [];
  run.cases.forEach((item, k) => {
    const row = Math.floor(k / cols), col = k % cols;
    const top = mt + row * (header + panel + gap) + header;
    const domainY = [1 - (top + panel) / height, 1 - top / height];
    const domainX = cols === 1 ? [0, 1] : col === 0 ? [0, 0.46] : [0.54, 1];
    const n = k === 0 ? "" : String(k + 1);
    const xa = `x${n}`, ya = `y${n}`;
    const d = describeCase(item);
    layout[`xaxis${n}`] = axis({ domain: domainX, anchor: ya, range: [0, tmax], fixedrange: true, dtick: 20, showgrid: false, title: { text: row === rows - 1 ? "Time (s)" : "" } });
    layout[`yaxis${n}`] = axis({ domain: domainY, anchor: xa, range: yr, fixedrange: true, dtick: 0.1, tickformat: ".1f", title: { text: col === 0 ? "b" : "" } });
    traces.push(
      line({ uid: `m${k}-thr`, name: "0.38", x: [0, tmax], y: [threshold(run), threshold(run)], color: c.unsafe, dash: "dot", width: 1.4, xaxis: xa, yaxis: ya, hoverinfo: "skip", meta: item.id }),
      line({ uid: `m${k}-tar`, name: "target", x: [0, tmax], y: [target(run), target(run)], color: c.target, dash: "dash", width: 1.2, xaxis: xa, yaxis: ya, hoverinfo: "skip", meta: item.id }),
      line({ uid: `m${k}-true`, name: "true b", x: item.tc, y: item.b_true, color: c.truth, width: 1.5, xaxis: xa, yaxis: ya, meta: item.id, hovertemplate: `Case ${item.id} true %{y:.3f}<extra></extra>` }),
      line({ uid: `m${k}-est`, name: "estimate", x: item.tc, y: item.b_est, color: c.estimate, width: 1.8, xaxis: xa, yaxis: ya, meta: item.id, hovertemplate: `Case ${item.id} est %{y:.3f} · t %{x:.2f} s<extra></extra>` })
    );
    layout.shapes.push(
      ...damageShapes(item, xa, `${ya} domain`),
      ...idleShape(xa, `${ya} domain`),
      ...tapeShapes(item, run, xa, `${ya} domain`, 0, 0.07, true)
    );
    const selected = item.id === state.caseId;
    if (selected) {
      layout.shapes.push({ type: "rect", xref: "paper", yref: "paper", x0: domainX[0] - 0.004, x1: domainX[1] + 0.004, y0: domainY[0] - 2 / height, y1: 1 - (top - header + 2) / height, line: { color: token("--accent"), width: 1.5 }, fillcolor: "rgba(0,0,0,0)", layer: "above" });
    }
    layout.annotations.push({
      xref: "paper", yref: "paper", x: domainX[0] + 0.004, y: 1 - (top - 4) / height, xanchor: "left", yanchor: "bottom", align: "left", showarrow: false,
      font: { size: 13, color: selected ? c.truth : c.target },
      text: `<b>Case ${item.id}</b> · ${d.text}<br>${fmt(item.metrics.unsafe, 1)} % unsafe · err ${fmt(item.metrics.err, 4)} · seed ${caseSeed(item, scenario().seedOffset)}`
    });
  });
  el.matrix.style.minHeight = `${height}px`;
  Plotly.react(el.matrix, traces, layout, staticConfig);
  if (!matrixBound) {
    matrixBound = true;
    el.matrix.on("plotly_click", event => {
      const id = event.points?.[0]?.data?.meta;
      if (id) selectCase(Number(id), true);
    });
  }
  el.matrixCaption.textContent = `${methodLabel(state.method)}, ${scenario().label}. Each panel uses this method's own true margin.`;
  el.matrix.setAttribute("aria-label", `Eight-case margin matrix for ${methodLabel(state.method)}, ${scenario().label}. Per-case values are listed in the case buttons above.`);
}

/* ---------- case detail ---------- */

function windowRange(item) {
  const tmax = Math.max(...item.tc);
  if (state.window === "damage") return damageWindow(item) || [0, tmax];
  if (state.window === "idle" && idleWindow()) return [idleWindow()[0] - 5, idleWindow()[1] + 5];
  return [0, tmax];
}

function methodTraces(item, role, name) {
  const c = signalColors();
  const primary = role === "p";
  const rank = primary ? 0 : 10;
  const dash = primary ? "solid" : "dot";
  const fade = (color, alpha) => primary ? color : withAlpha(color, alpha);
  const err = item.b_est.map((v, i) => Number.isFinite(v) && Number.isFinite(item.b_true[i]) ? v - item.b_true[i] : null);
  return [
    line({ uid: `${role}-true`, name: `${name} b true`, legendgroup: `${role}-true`, legendrank: rank + 1, x: item.tc, y: item.b_true, color: fade(c.truth, 0.75), dash, width: primary ? 1.8 : 1.6, xaxis: "x", yaxis: "y", hovertemplate: `%{y:.3f}<extra>${name} true</extra>` }),
    line({ uid: `${role}-est`, name: `${name} b̂`, legendgroup: `${role}-est`, legendrank: rank + 2, x: item.tc, y: item.b_est, color: fade(c.estimate, 0.8), dash, width: 2, xaxis: "x", yaxis: "y", hovertemplate: `%{y:.3f}<extra>${name} est</extra>` }),
    line({ uid: `${role}-err`, name: `${name} b̂ − b`, legendgroup: `${role}-est`, showlegend: false, x: item.tc, y: err, color: fade(c.estimate, 0.8), dash, width: 1.6, xaxis: "x", yaxis: "y2", hovertemplate: `%{y:+.3f}<extra>${name} err</extra>` }),
    line({ uid: `${role}-lam`, name: `${name} λ`, legendgroup: `${role}-lam`, legendrank: rank + 3, x: item.tc, y: item.lambda, color: primary ? c.lambda : withAlpha(c.lambda, 0.9), dash, width: primary ? 2.2 : 1.8, xaxis: "x", yaxis: "y3", hovertemplate: `%{y:.3f}<extra>${name} λ</extra>` })
  ];
}

function renderDetail() {
  const run = current.run;
  const item = caseOf(run, state.caseId);
  if (!item) return;
  const other = caseOf(current.compare, state.caseId);
  const c = signalColors();
  const d = describeCase(item);
  const range = windowRange(item);
  const tmax = Math.max(...item.tc);
  const P = shortName(state.method);
  const traces = [
    line({ uid: "tar", name: `target ${fmt(target(run), 2)}`, legendgroup: "tar", legendrank: 30, x: [0, tmax], y: [target(run), target(run)], color: c.target, dash: "dash", width: 1.4, xaxis: "x", yaxis: "y", hoverinfo: "skip" }),
    line({ uid: "thr", name: `unsafe < ${fmt(threshold(run), 2)}`, legendgroup: "thr", legendrank: 31, x: [0, tmax], y: [threshold(run), threshold(run)], color: c.unsafe, dash: "dot", width: 1.6, xaxis: "x", yaxis: "y", hoverinfo: "skip" }),
    ...(other ? methodTraces(other, "k", shortName(state.compare)) : []),
    ...methodTraces(item, "p", P),
    line({ uid: "delta", name: "damage δ", showlegend: false, x: item.tc, y: item.delta, color: withAlpha(c.damage, 0.8), width: 1.4, xaxis: "x", yaxis: "y4", fill: "tozeroy", fillcolor: withAlpha(c.damage, 0.16), hovertemplate: "δ %{y:.2f}<extra></extra>" })
  ];
  const yr = marginRange([{ cases: [item] }, other ? { cases: [other] } : null]);
  const shapes = [
    ...idleShape("x", "paper"),
    ...tapeShapes(item, run, "x", "y domain", 0, 0.05, true),
    ...(other ? tapeShapes(other, current.compare, "x", "y domain", 0.065, 0.115, false) : [])
  ];
  const annotations = [];
  if (!d.adaptive) annotations.push({ xref: "x domain", yref: "y3 domain", x: 0.01, y: 0.92, xanchor: "left", yanchor: "top", showarrow: false, font: { size: 13, color: c.target }, text: "λ fixed at 1 in Cases 1–4" });
  const idle = idleWindow();
  if (idle) annotations.push({ xref: "x", yref: "paper", x: (idle[0] + idle[1]) / 2, y: 1, yanchor: "bottom", showarrow: false, font: { size: 13, color: c.target }, text: "u = 0" });
  const tall = narrow.matches ? 700 : 780;
  Plotly.react(el.detail, traces, baseLayout({
    height: tall,
    margin: { l: 64, r: 16, t: narrow.matches ? 110 : 84, b: 54 },
    hovermode: "x unified",
    uirevision: `${state.scenario}|${state.caseId}|${state.window}|${state.rev}`,
    legend: { orientation: "h", x: 0, y: 1.01, yanchor: "bottom", font: { size: 13 }, itemclick: "toggle", itemdoubleclick: "toggleothers", groupclick: "togglegroup", uirevision: "detail-legend" },
    xaxis: axis({ domain: [0, 1], anchor: "y4", range, autorange: false, showticklabels: true, title: { text: "Time (s)" } }),
    yaxis: axis({ domain: [0.55, 1], anchor: "x", range: yr, title: { text: "margin b" }, tickformat: ".2f" }),
    yaxis2: axis({ domain: [0.375, 0.505], anchor: "x", autorange: true, title: { text: "b̂ − b" }, tickformat: "+.2f", zerolinewidth: 1.5 }),
    yaxis3: axis({ domain: [0.195, 0.325], anchor: "x", autorange: true, title: { text: "λ" }, tickformat: ".2f" }),
    yaxis4: axis({ domain: [0, 0.13], anchor: "x", range: [-0.05, 1.1], title: { text: "δ" }, dtick: 0.5 }),
    shapes,
    annotations
  }), plotConfig);
  if (!detailBound) {
    detailBound = true;
    el.detail.on("plotly_relayout", event => {
      if ("xaxis.range[0]" in event) syncSignalRange([event["xaxis.range[0]"], event["xaxis.range[1]"]]);
      else if (Array.isArray(event["xaxis.range"])) syncSignalRange(event["xaxis.range"]);
      else if (event["xaxis.autorange"]) syncSignalRange();
    });
  }
  el.detailTitle.textContent = `Case ${item.id} · ${d.text}`;
  el.detailCaption.textContent = `Seed ${caseSeed(item, scenario().seedOffset)}, ${scenario().label}. Solid = ${P}${other ? `, dotted = ${shortName(state.compare)}` : ""}. Each method is drawn against its own true margin.`;
  el.detail.setAttribute("aria-label", `Case ${item.id} detail: margin, estimation error, adaptive factor and damage against time for ${P}${other ? ` and ${shortName(state.compare)}` : ""}.`);
}

function renderTable() {
  const rows = [[state.method, caseOf(current.run, state.caseId)], [state.compare, caseOf(current.compare, state.caseId)]].filter(([, item]) => item);
  if (!rows.length) return;
  const fixed = !describeCase(rows[0][1]).adaptive;
  const cell = (value, digits, cls = "") => `<td class="number ${cls}">${fmt(value, digits)}</td>`;
  const body = rows.map(([id, item], index) => `<tr><th scope="row">${index ? "Compare" : "Primary"} · ${escape(shortName(id))}</th>${cell(item.metrics.err, 4)}<td class="number">${fmtRough(item.metrics.rough)}</td>${cell(item.metrics.travel, 3)}${cell(item.metrics.unsafe, 2, item.metrics.unsafe > 0 ? "state-stop" : "")}</tr>`);
  if (rows.length === 2) {
    const [a, b] = rows.map(([, item]) => item.metrics);
    body.push(`<tr class="delta-row"><th scope="row">Primary − compare</th>${["err", "rough", "travel", "unsafe"].map((key, i) => `<td class="number">${Number.isFinite(a[key] - b[key]) ? (a[key] - b[key] >= 0 ? "+" : "") + (key === "rough" ? fmtRough(a[key] - b[key]) : (a[key] - b[key]).toFixed([4, 2, 3, 2][i])) : "–"}</td>`).join("")}</tr>`);
  }
  el.metricBody.innerHTML = body.join("");
  el.metricNote.textContent = fixed ? "λ is fixed at 1 in this case. Its unsafe time belongs to the plant, so every method shows the same true margin here." : "λ is active in this case. Unsafe time depends on the method because λ changes the loop.";
}

function renderDownloads() {
  const item = caseOf(current.run, state.caseId);
  el.runLink.href = runPath(state.scenario, state.method);
  el.runLink.download = `${state.scenario}_${state.method}.json`;
  const hasCompare = current.compare && state.compare !== "none";
  el.compareLink.hidden = !hasCompare;
  if (hasCompare) { el.compareLink.href = runPath(state.scenario, state.compare); el.compareLink.textContent = `${shortName(state.compare)} run JSON`; }
  el.signalLink.hidden = !item?.signals;
  if (item?.signals) el.signalLink.href = item.signals;
}

/* ---------- 256 Hz traces ---------- */

async function renderSignals() {
  renderDownloads();
  const item = caseOf(current.run, state.caseId);
  const id = ++signalRequest;
  if (!item?.signals) { el.signalStatus.textContent = "This run lists no signal file."; return; }
  el.signalStatus.textContent = `Loading ${item.signals}`;
  el.signalPlot.setAttribute("aria-busy", "true");
  try {
    const s = await loadSignals(item.signals);
    if (id !== signalRequest) return;
    const c = signalColors();
    Plotly.react(el.signalPlot, [
      line({ uid: "dc", name: "dc command", x: s.t, y: s.dc, color: c.command, width: 1.1, hovertemplate: "%{y:.3f} mm<extra>dc</extra>" }),
      line({ uid: "dm", name: "dm measured", x: s.t, y: s.dm, color: c.measured, width: 1.3, hovertemplate: "%{y:.3f} mm<extra>dm</extra>" })
    ], baseLayout({
      height: 340,
      margin: { l: 64, r: 16, t: 44, b: 54 },
      hovermode: "x unified",
      uirevision: `sig|${state.scenario}|${state.caseId}|${state.window}|${state.rev}`,
      legend: { orientation: "h", x: 0, y: 1.02, yanchor: "bottom", itemclick: "toggle", itemdoubleclick: "toggleothers", uirevision: "signal-legend" },
      xaxis: axis({ range: windowRange(item), autorange: false, title: { text: "Time (s)" } }),
      yaxis: axis({ autorange: true, title: { text: "Displacement (mm)" } }),
      shapes: idleShape("x", "y domain")
    }), plotConfig);
    el.signalStatus.textContent = `${shortName(state.method)}, Case ${item.id}, seed ${caseSeed(item, scenario().seedOffset)}. ${s.t.length.toLocaleString()} samples at 256 Hz.`;
  } catch (error) {
    if (id === signalRequest) el.signalStatus.textContent = error instanceof MissingData ? `${item.signals} is not exported yet.` : `Could not decode ${item.signals}: ${error.message}`;
  } finally {
    el.signalPlot.removeAttribute("aria-busy");
  }
}

function syncSignalRange(range) {
  const item = caseOf(current.run, state.caseId);
  if (el.signalPlot.data && item) Plotly.relayout(el.signalPlot, { "xaxis.range": range || windowRange(item), "yaxis.autorange": true });
}

/* ---------- boot ---------- */

export async function initBenchViewer(viewerConfig) {
  cfg = viewerConfig;
  Object.assign(el, {
    status: $("benchStatus"), scenarios: $("scenarioOptions"), method: $("methodSelect"), compare: $("compareSelect"),
    shortcuts: $("methodShortcuts"), strip: $("caseStrip"), matrix: $("matrixPlot"), matrixCaption: $("matrixCaption"),
    empty: $("matrixEmpty"), detail: $("detailPlot"), detailTitle: $("detailTitle"), detailCaption: $("detailCaption"),
    caseSelect: $("caseSelect"), caseSlider: $("caseSlider"), caseValue: $("caseValue"), windows: $("windowControls"),
    metricBody: $("metricBody"), metricNote: $("metricNote"), caseJson: $("caseJsonButton"), runLink: $("runJsonLink"),
    compareLink: $("compareJsonLink"), signalLink: $("signalLink"), traces: $("traceDetails"), signalPlot: $("signalPlot"),
    signalStatus: $("signalStatus"), retry: $("benchRetry")
  });
  el.retry.addEventListener("click", () => location.reload());
  const bar = document.querySelector(".bench-bar");
  new ResizeObserver(() => document.documentElement.style.setProperty("--bench-bar-h", `${getComputedStyle(bar).position === "sticky" ? bar.offsetHeight : 0}px`)).observe(bar);
  try {
    manifest = await fetchJson("data/manifest.json");
  } catch (error) {
    setStatus(error instanceof MissingData ? "Waiting for data/manifest.json from the MATLAB export. Reload when the export has finished." : `Manifest could not be read: ${error.message}`, "warn");
    el.retry.hidden = false;
    return;
  }
  readUrl();
  buildControls();
  buildStrip();
  [el.method, el.compare, el.caseSelect, el.caseSlider].forEach(input => { input.disabled = false; });
  el.scenarios.closest("fieldset").disabled = false;
  load();
}
