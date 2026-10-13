"use strict";

// Local data access for the benchmark viewer. Files are produced by the MATLAB export.
const jsonCache = new Map();

export class MissingData extends Error {
  constructor(path, status) {
    super(`${path} is not available (HTTP ${status}).`);
    this.path = path;
    this.status = status;
  }
}

export function fetchJson(path) {
  if (!jsonCache.has(path)) {
    const request = fetch(path, { cache: "no-cache" }).then(response => {
      if (!response.ok) throw new MissingData(path, response.status);
      return response.json();
    });
    request.catch(() => jsonCache.delete(path));
    jsonCache.set(path, request);
  }
  return jsonCache.get(path);
}

export async function fetchText(path) {
  const response = await fetch(path, { cache: "no-cache" });
  if (!response.ok) throw new MissingData(path, response.status);
  return response.text();
}

export const runPath = (scenarioId, methodId) => `data/runs/${scenarioId}/${methodId}.json`;
export const loadRun = (scenarioId, methodId) => fetchJson(runPath(scenarioId, methodId));

// Signal files are gzip JSON. Decode in the browser unless the server already did.
const signalCache = new Map();
export function loadSignals(path) {
  if (!signalCache.has(path)) {
    if (signalCache.size >= 6) signalCache.delete(signalCache.keys().next().value);
    const request = decodeSignals(path);
    request.catch(() => signalCache.delete(path));
    signalCache.set(path, request);
  }
  return signalCache.get(path);
}

async function decodeSignals(path) {
  const response = await fetch(path, { cache: "no-cache" });
  if (!response.ok) throw new MissingData(path, response.status);
  const bytes = new Uint8Array(await response.arrayBuffer());
  const gzip = bytes[0] === 0x1f && bytes[1] === 0x8b;
  const stream = gzip ? new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip")) : new Blob([bytes]).stream();
  return new Response(stream).json();
}

export function parseCsv(text) {
  const lines = text.trim().split(/\r?\n/);
  const header = lines[0].split(",");
  return { header, rows: lines.slice(1).map(line => line.split(",")) };
}

// Case descriptors follow run_code_bridge_benchmark: rng(offset + 10*band + history).
export function describeCase(item) {
  const sudden = /^s/i.test(item.history);
  const wide = /^w/i.test(item.band);
  return {
    sudden,
    wide,
    adaptive: Boolean(item.adaptive),
    seedSuffix: 10 * (wide ? 1 : 2) + (sudden ? 1 : 2),
    text: `${sudden ? "sudden" : "gradual"} · ${wide ? "wide" : "narrow"} · λ ${item.adaptive ? "active" : "fixed"}`
  };
}

export const caseSeed = (item, offset) => Number(offset || 0) + describeCase(item).seedSuffix;

// Contiguous index runs where mask is true, returned as time intervals.
export function intervals(tc, mask) {
  const out = [];
  const half = tc.length > 1 ? (tc[1] - tc[0]) / 2 : 0;
  let start = -1;
  for (let i = 0; i <= tc.length; i += 1) {
    if (i < tc.length && mask(i)) {
      if (start < 0) start = i;
    } else if (start >= 0) {
      out.push([tc[start] - half, tc[i - 1] + half]);
      start = -1;
    }
  }
  return out;
}

export function unsafeIntervals(item, threshold, scoreStart) {
  return intervals(item.tc, i => item.tc[i] >= scoreStart && Number.isFinite(item.b_est[i]) && Number.isFinite(item.b_true[i]) && item.b_true[i] < threshold);
}

export function damageWindow(item) {
  const hit = intervals(item.tc, i => item.delta[i] > 0);
  if (!hit.length) return null;
  return [Math.max(0, Math.floor(hit[0][0] - 5)), Math.ceil(hit[hit.length - 1][1] + 5)];
}

export const finite = values => values.filter(Number.isFinite);

export function downloadJson(name, value) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(value)], { type: "application/json" }));
  const link = Object.assign(document.createElement("a"), { href: url, download: name });
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
