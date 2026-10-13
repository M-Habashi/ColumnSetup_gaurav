"use strict";

// Shared Plotly conventions: theme tokens, axes, scattergl lines and the modebar.
export function token(name) {
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

export function signalColors() {
  return {
    estimate: token("--sig-estimate"),
    truth: token("--sig-true"),
    target: token("--sig-target"),
    unsafe: token("--sig-unsafe"),
    lambda: token("--sig-lambda"),
    command: token("--sig-command"),
    measured: token("--sig-measured"),
    damage: token("--sig-damage"),
    idle: token("--sig-idle")
  };
}

export function withAlpha(hex, alpha) {
  const value = parseInt(hex.replace("#", ""), 16);
  return `rgba(${value >> 16},${(value >> 8) & 255},${value & 255},${alpha})`;
}

export function axis(extra = {}) {
  return {
    gridcolor: token("--border-soft"),
    zerolinecolor: token("--muted"),
    linecolor: token("--muted"),
    tickcolor: token("--muted"),
    tickfont: { family: token("--font-mono"), size: 13, color: token("--muted-strong") },
    mirror: true,
    showline: true,
    ...extra,
    title: { font: { size: 14, color: token("--foreground") }, ...extra.title }
  };
}

export function baseLayout(extra = {}) {
  return {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { color: token("--foreground"), family: token("--font-sans"), size: 14 },
    hoverlabel: { font: { family: token("--font-mono"), size: 13 }, bgcolor: token("--surface-strong"), bordercolor: token("--border") },
    dragmode: "zoom",
    ...extra
  };
}

export function line({ uid, name, x, y, color, dash = "solid", width = 2, xaxis, yaxis, ...rest }) {
  return {
    type: "scattergl",
    mode: "lines",
    uid,
    name,
    x,
    y,
    xaxis,
    yaxis,
    line: { color, dash, width },
    connectgaps: false,
    ...rest
  };
}

export const plotConfig = {
  responsive: true,
  scrollZoom: true,
  displaylogo: false,
  doubleClick: "reset",
  modeBarButtonsToRemove: ["select2d", "lasso2d", "autoScale2d"]
};

export const staticConfig = { responsive: true, displayModeBar: false, scrollZoom: false, doubleClick: false };
