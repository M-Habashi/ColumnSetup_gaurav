"use strict";

import { MissingData, fetchJson, fetchText, parseCsv, runPath } from "./bench-data.js";

const $ = id => document.getElementById(id);
const escape = text => String(text).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" })[c]);
const digits = name => /^Unsafe|IdleUnsafe|Rough/.test(name) ? 2 : /SeedOffset/.test(name) ? 0 : 4;

function viewerMethod(cfg, name) {
  return Object.entries(cfg.studyNames || {}).find(([, names]) => names.includes(name))?.[0] || null;
}

function scenarioFor(stage, offset) {
  if (stage === "idle") return "idle";
  return Number(offset) > 0 ? `seed-${Number(offset)}` : "original";
}

// Filterable, sortable view of a study CSV. Values are shown as exported.
async function mountStudyTable(cfg, { path, prefix }) {
  const status = $(`${prefix}Status`);
  let data;
  try {
    data = parseCsv(await fetchText(path));
  } catch (error) {
    status.textContent = error instanceof MissingData ? `${path} has not been copied yet.` : `${path} could not be read: ${error.message}`;
    return;
  }
  const { header, rows } = data;
  const stageCol = header.indexOf("Stage"), methodCol = header.indexOf("Method"), offsetCol = header.indexOf("SeedOffset");
  const stage = $(`${prefix}Stage`), filter = $(`${prefix}Filter`), shortlist = $(`${prefix}Shortlist`), offset = $(`${prefix}Offset`);
  const head = $(`${prefix}Head`), body = $(`${prefix}Body`);
  const numeric = header.map((_, i) => i !== stageCol && i !== methodCol);
  let sort = { col: -1, dir: 1 };

  const unique = col => [...new Set(rows.map(r => r[col]))];
  stage.innerHTML = `<option value="">All stages (${rows.length})</option>` + unique(stageCol).map(v => `<option value="${escape(v)}">${escape(v)} (${rows.filter(r => r[stageCol] === v).length})</option>`).join("");
  if (offset && offsetCol >= 0) offset.innerHTML = `<option value="">All offsets</option>` + unique(offsetCol).map(v => `<option value="${escape(v)}">${escape(v)}</option>`).join("");
  head.innerHTML = `<tr>${header.map((name, i) => `<th scope="col" class="${numeric[i] ? "number" : ""}" aria-sort="none"><button type="button" class="sort-button" data-col="${i}">${escape(name)}</button></th>`).join("")}<th scope="col">Viewer</th></tr>`;

  function render() {
    const text = filter.value.trim().toLowerCase();
    let view = rows.filter(r => (!stage.value || r[stageCol] === stage.value)
      && (!text || r[methodCol].toLowerCase().includes(text))
      && (!shortlist.checked || viewerMethod(cfg, r[methodCol]))
      && (!offset?.value || r[offsetCol] === offset.value));
    if (sort.col >= 0) {
      const col = sort.col;
      view = [...view].sort((a, b) => {
        if (!numeric[col]) return sort.dir * a[col].localeCompare(b[col]);
        const x = Number(a[col]), y = Number(b[col]);
        if (Number.isNaN(x)) return 1;
        if (Number.isNaN(y)) return -1;
        return sort.dir * (x - y);
      });
    }
    body.innerHTML = view.map(r => {
      const id = viewerMethod(cfg, r[methodCol]);
      const open = id ? `<button type="button" class="chip" data-open-method="${id}" data-open-scenario="${scenarioFor(r[stageCol], offsetCol >= 0 ? r[offsetCol] : 0)}">${escape(cfg.shortNames?.[id] || id)}</button>` : `<span class="muted-cell">study only</span>`;
      return `<tr>${r.map((v, i) => numeric[i] ? `<td class="number">${v === "NaN" ? "–" : Number(v).toFixed(digits(header[i]))}</td>` : `<td>${escape(v)}</td>`).join("")}<td>${open}</td></tr>`;
    }).join("");
    status.textContent = `Showing ${view.length} of ${rows.length} rows from ${path}.`;
    head.querySelectorAll("th[aria-sort]").forEach((th, i) => th.setAttribute("aria-sort", i === sort.col ? (sort.dir > 0 ? "ascending" : "descending") : "none"));
  }

  head.addEventListener("click", event => {
    const button = event.target.closest("[data-col]");
    if (!button) return;
    const col = Number(button.dataset.col);
    sort = { col, dir: sort.col === col ? -sort.dir : 1 };
    render();
  });
  body.addEventListener("click", event => {
    const button = event.target.closest("[data-open-method]");
    if (!button) return;
    document.dispatchEvent(new CustomEvent("bench:jump", { detail: { scenario: button.dataset.openScenario, method: button.dataset.openMethod } }));
  });
  [stage, filter, shortlist, offset].filter(Boolean).forEach(input => input.addEventListener("input", render));
  [stage, filter, shortlist, offset].filter(Boolean).forEach(input => { input.disabled = false; });
  render();
}

async function mountIdleMemory() {
  const body = $("idleMemoryBody");
  try {
    const memory = await fetchJson("data/idle-memory.json");
    body.innerHTML = memory.methods.map((name, i) => `<tr><th scope="row">${escape(name)}</th><td class="number">${Number(memory.evidenceHighPct[i]).toFixed(2)}</td><td class="number">${Number(memory.evidenceLowPct[i]).toFixed(2)}</td></tr>`).join("");
  } catch (error) {
    body.innerHTML = `<tr><td colspan="3">${error instanceof MissingData ? "data/idle-memory.json has not been exported yet." : escape(error.message)}</td></tr>`;
  }
}

async function mountIdleLoop() {
  const body = $("idleLoopBody");
  try {
    const { header, rows } = parseCsv(await fetchText("data/study-summary.csv"));
    const col = name => header.indexOf(name);
    const pct = v => v === "NaN" ? "–" : Number(v).toFixed(2);
    const idle = rows.filter(r => r[col("Stage")] === "idle");
    body.innerHTML = idle.map(r => `<tr><th scope="row">${escape(r[col("Method")])}</th>${["Unsafe5", "Unsafe6", "Unsafe7", "Unsafe8", "IdleUnsafe7"].map(k => `<td class="number">${pct(r[col(k)])}</td>`).join("")}</tr>`).join("");
    $("idleLoopStatus").textContent = `${idle.length} idle-stage rows from data/study-summary.csv, original seeds.`;
  } catch (error) {
    body.innerHTML = `<tr><td colspan="6">${error instanceof MissingData ? "data/study-summary.csv has not been copied yet." : escape(error.message)}</td></tr>`;
  }
}

function sourceItem(source) {
  if (typeof source === "string") return /^data\//.test(source) ? `<a href="${escape(source)}">${escape(source)}</a>` : `<code>${escape(source)}</code>`;
  const label = source.label || source.name || source.path || source.href || JSON.stringify(source);
  const href = source.href || source.url || source.path;
  const linked = href && /^data\//.test(href) ? `<a href="${escape(href)}">${escape(label)}</a>` : `<strong>${escape(label)}</strong>`;
  const detail = source.description || source.detail || (href && !/^data\//.test(href) && href !== label ? href : "");
  return `${linked}${detail ? ` <span class="source-detail">${escape(detail)}</span>` : ""}`;
}

async function mountManifestLists() {
  try {
    const manifest = await fetchJson("data/manifest.json");
    $("sourceList").innerHTML = (manifest.sources || []).map(s => `<li>${sourceItem(s)}</li>`).join("") || "<li>The manifest lists no sources.</li>";
    $("noteList").innerHTML = (manifest.notes || []).map(n => `<li>${escape(typeof n === "string" ? n : n.text || JSON.stringify(n))}</li>`).join("") || "<li>The manifest lists no notes.</li>";
    $("runIndexHead").innerHTML = `<tr><th scope="col">Method</th>${manifest.scenarios.map(s => `<th scope="col">${escape(s.label)}</th>`).join("")}</tr>`;
    $("runIndexBody").innerHTML = manifest.methods.map(m => `<tr><th scope="row">${escape(m.label)}</th>${manifest.scenarios.map(s => `<td><a href="${runPath(s.id, m.id)}" download="${s.id}_${m.id}.json">${s.id}/${m.id}.json</a></td>`).join("")}</tr>`).join("");
  } catch {
    $("sourceList").innerHTML = "<li>Sources load from data/manifest.json once the export has finished.</li>";
    $("noteList").innerHTML = "<li>Notes load from data/manifest.json once the export has finished.</li>";
  }
}

export function initBenchTables(cfg) {
  mountStudyTable(cfg, { path: "data/study-summary.csv", prefix: "study" });
  mountStudyTable(cfg, { path: "data/seed-metrics.csv", prefix: "seed" });
  mountIdleMemory();
  mountIdleLoop();
  mountManifestLists();
}
