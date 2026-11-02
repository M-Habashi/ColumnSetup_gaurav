// Comments are stored per version. Through review_server.py they live on disk in
// writing/comments/v<N>.json; opened as a plain file, they fall back to the browser.
import type { Highlight, ReviewComment } from "@/lib/anchor"

const local = (v: number) => `manuscript2_journal:comments:v${v}`

export async function hasDisk() {
  if (!location.protocol.startsWith("http")) return false
  try {
    return (await fetch("api/ping")).ok
  } catch {
    return false
  }
}

export async function loadComments(v: number, disk: boolean): Promise<ReviewComment[]> {
  if (!disk) return JSON.parse(localStorage.getItem(local(v)) ?? "[]")
  const r = await fetch(`api/comments/${v}`)
  return r.ok ? ((await r.json()).comments ?? []) : []
}

export async function saveComments(v: number, comments: ReviewComment[], disk: boolean) {
  if (!disk) return localStorage.setItem(local(v), JSON.stringify(comments))
  await fetch(`api/comments/${v}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ page: "manuscript2_journal.html", version: v, saved: new Date().toISOString(), comments }),
  })
}

// Highlights are one list for all versions, in writing/.agent/comments/highlights.json.
export async function loadHighlights(disk: boolean): Promise<Highlight[]> {
  if (!disk) return JSON.parse(localStorage.getItem("manuscript2_journal:highlights") ?? "[]")
  const r = await fetch("api/highlights", { cache: "no-store" })
  return r.ok ? ((await r.json()).highlights ?? []) : []
}

export async function saveHighlights(highlights: Highlight[], disk: boolean) {
  if (!disk) return localStorage.setItem("manuscript2_journal:highlights", JSON.stringify(highlights))
  await fetch("api/highlights", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ page: "manuscript2_journal.html", saved: new Date().toISOString(), highlights }),
  })
}

export type WorkingDraft = { base: number; html: string; revision: string }

export async function loadDraft(): Promise<WorkingDraft> {
  const r = await fetch("api/draft", { cache: "no-store" })
  if (!r.ok) throw new Error("Could not load the working copy. Reload to try again.")
  return r.json()
}

export async function writeManuscript(action: "draft" | "versions" | "restore", revision: string, content: { html: string } | { v: number }) {
  const r = await fetch(`api/${action}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...content, revision }),
  })
  const result = await r.json()
  if (!r.ok) throw new Error(result.error || "Saving failed. Try again.")
  return result
}

// New versions appear while the page is open: poll the content file when served.
export async function fetchVersions(): Promise<string | null> {
  if (!location.protocol.startsWith("http")) return null
  try {
    const r = await fetch(".agent/manuscript2_journal_versions.js", { cache: "no-store" })
    return r.ok ? r.text() : null
  } catch {
    return null
  }
}

// Deletes one saved version (and its comments). The working copy is unaffected.
export async function deleteVersion(v: number) {
  const r = await fetch(`api/versions/${v}`, { method: "DELETE" })
  const result = await r.json()
  if (!r.ok) throw new Error(result.error || "Deleting failed. Try again.")
  return result
}

// An agent applies one comment to a copy of the manuscript; the page shows the diff before Apply.
export type Suggestion = { id: string; status: "running" | "done" | "error"; html?: string; summary?: string; error?: string }

async function suggestCall(path: string, method: string, body?: object) {
  const r = await fetch(`api/suggest${path}`, {
    method,
    headers: { "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined,
  })
  const result = await r.json()
  if (!r.ok) throw new Error(result.error || "The suggestion request failed. Try again.")
  return result
}
export const startSuggestion = (c: { section: string; quote: string; prefix: string; suffix: string; text: string }) =>
  suggestCall("", "POST", c) as Promise<{ id: string }>
export const pollSuggestion = (id: string) => suggestCall(`/${id}`, "GET") as Promise<Suggestion>
export const applySuggestion = (id: string, comment: string, version: number) =>
  suggestCall(`/${id}/apply`, "POST", { comment, version })
export const discardSuggestion = (id: string) => suggestCall(`/${id}`, "DELETE")
