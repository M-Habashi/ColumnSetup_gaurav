# Paper 1 tracked manuscript: equation audit (Opus 5.5 independent review)

Date: 2026-11-17. Scope: Eqs 1–82 of `SCHM_Main_Manuscript_Rev2_tracked.docx`, CURRENT (SHA256 `eaf0a674…f732`) vs BEFORE (`before.docx`, SHA256 `ef4977b4…0fa0`), checked against the journal conversion PDF (tracked section, absolute PDF pages 80–107). All inputs were opened read-only. Nothing in the manuscript, PDF, or response DOCX was edited. Working files are in `_equation_review_temp\opus55_work\`.

## Method

- **Source.** I extracted every `SEQ Equation` paragraph from both DOCX packages and linearized its OMML structurally: fractions, scripts, accents, delimiters with begin and end characters, n-ary limits, matrices with dimensions, and `m:sty` bold. I read tracked `w:ins` and `w:del` runs in both final and markup views. Before this, I fixed one extractor bug. It had missed revisions nested as `m:r > w:ins > m:t`, which affected Eqs 17–18.
- **Journal.** I visually inspected all 28 journal PNGs. Text extraction was used only to locate equations. Manuscript printed page = absolute PDF page − 72.
- **Mechanism.** In Eqs 1–48 and 51–82, the number sits inside an `m:eqArr` row as `formula#(SEQ)`. Every visible loss in the journal PDF occurs in the OMML run that also contains `#`, which I call the **#-run**. The converter drops the identifier or number token that touches `#`, plus any trailing punctuation. Operator glyphs such as `=`, `≻`, and `≺` survive. In Eqs 32–36 it also drops the literal `(` that shares the `#` run. Three equations work as controls because the same final characters sit in a separate run from a lone `#`: Eq22 (`=0`), Eq65 (`≺ 0`), and Eq17 (`=0`). All three render intact.

## Repair codes used in the table

| Code | Minimal formatting-only action | Mathematical content |
|---|---|---|
| R0 | None required. Label crowding is cosmetic. Optional uniform label spacing. | Unchanged |
| R1 | **Isolate `#`.** Split the #-run so `#` is alone in its own `m:r`, copying identical `w:rPr`/`m:rPr`. All other characters, nodes, the eqArr, and the SEQ field stay untouched. | **Preserved exactly.** Same characters, same OMML semantic nodes. Word display is identical. |
| R2 | Same as R1, and also move the literal `(` into its own run. Better: rebuild the number as an `m:d` delimiter around the SEQ field, as the other 77 equations already do. | Preserved exactly |
| R3 | Replace literal Unicode subscript characters with native OMML scripts: `xₘ` (U+2098) → `sSub(x, m)`, and optionally `xᵣ^((k))` (U+1D63) → `sSubSup(x, r, (k))`. | Same symbol x_m / x_r^(k). Only the glyph source changes: the upright Unicode letter becomes the italic math letter used for the same symbol in J5–J9. |
| L | Layout only. Center the paragraph or wrap the bare `m:oMath` in `m:oMathPara`. | Unchanged |
| SRC | **Source-mathematics concern.** Not a rendering defect. No change is made under the formatting repair; it needs the author's decision. | n/a |

"Parent" refers to the parent agent's latest findings. **Confirmed** means I agree as stated. **Corrected** means I agree with a correction. **Additional** means the parent did not list it.

## 82-row equation table

| Eq | PDF abs / ms page | Source formula (final view) | Journal rendering (old conversion) | Parent finding | Repair and meaning verdict |
|---|---|---|---|---|---|
| 1 | 80 / 8 | M_r ẍ(t) + C_r ẋ(t) + K_r x(t) = −M_r Γ a_g(t) | Complete. Label touches formula. #-run `#` alone. | — (general crowding) | R0. Meaning unaffected. |
| 2 | 80 / 8 | M_r = M_n + M_e, C_r = C_n + C_e, K_r = K_n + K_e | Complete. Crowding only. | — | R0. Unaffected. |
| 3 | 80 / 8 | M_n ẍ + C_n ẋ + K_n x = −M_r Γ a_g − (M_e ẍ + C_e ẋ + K_e x) | Complete. Crowding only. | — | R0. Unaffected. |
| 4 | 81 / 9 | M_n ẍ_n + C_n ẋ_n + K_n x_n = −M_r Γ a_g + f_e | Complete. Crowding only. | — | R0. Unaffected. |
| 5 | 81 / 9 | G_a1(s) = a_1 β_0 / (s² + β_1 s + β_2). | Formula complete. Trailing period lost (#-run `.#`). | Additional (punctuation only) | R1, optional. Restores the period. Math preserved exactly. |
| 6 | 81 / 9 | G_a3(s) = 1 / (s + a_3) | Complete. Crowding only. | — | R0. Unaffected. |
| 7 | 81 / 9 | G_a2(s) = a_2 s | **Final `s` lost.** Shows "G_a2(s) = a_2(7)" (#-run `s#`). | **Confirmed. Substantive.** | **R1**: `s#` → `s` + `#`. Preserves a_2 s exactly. |
| 8 | 82 / 10 | G_s(s) = 1 / (m s² + c s + k) | Complete. Crowding only. | — | R0. Unaffected. |
| 9 | 82 / 10 | G_s(s,α) = 1 / (m s² + 2ζ√(m(αk)) s + αk) | Complete. Crowding only. | — | R0. Unaffected. |
| 10 | 86 / 14 | H_{y_m,y_6}(s,α) = G_s(s,α) G_{a_3}(s) | Complete, rendered as authored. | Additional (SRC, minor) | R0. SRC note: the comma in the subscript and G_{a_3} differ from the "y_m y_6" and G_a3 used in Eqs 11–14. Notation only. Do not change under the repair. |
| 11 | 86 / 14 | H_{y_m y_5} = H_{y_m y_6} / (1 + H_{y_m y_6} G_{a_2}(s)) | Complete. Crowding only. | — | R0. Unaffected. |
| 12 | 86 / 14 | H_{y_m y_5} = G_s G_a3 / (1 + G_s G_a3 G_a2) | Complete. Crowding only. | — | R0. Unaffected. |
| 13 | 86 / 14 | H_{y_m y_3} = H_{y_m y_5} G_a1(s) C_in(s) | Complete. Crowding only. | — | R0. Unaffected. |
| 14 | 87 / 15 | H_{y_m y_3} = C_in G_a1 G_s G_a3 / (1 + G_s G_a3 G_a2) | Complete. Crowding only. | — | R0. Unaffected. |
| 15 | 87 / 15 | T(s,α) ≔ H_{y_m y_2} = H_{y_m y_3} / (1 + H_{y_m y_3}) | Complete. Crowding only. | — | R0. Unaffected. |
| 16 | 87 / 15 | T = C_in G_a1 G_s G_a3 / (1 + G_s G_a3 G_a2 + C_in G_a1 G_s G_a3) | Complete. Crowding only. Upright "in" here and italic "in" elsewhere both come from the source style. | — | R0. Unaffected. |
| 17 | 87 / 15 | 1 + L(s,α) = 0. Markup: inserted `=0` and deleted `=0` in separate runs. | Tracked view shows "= 0 = 0". This is the normal ins+del markup, and the final view has a single "= 0". The `=0` runs are separate from a lone `#`, so they survive (control case). | Confirmed caution (not a doubled formula) | R0. Unaffected. The revision deletes and re-inserts identical text, so it is a no-op the author could clean up. Not required. |
| 18 | 87 / 15 | Two-row array: 1 + L(s,α) = [1 + G_sG_a3G_a2 + C_inG_a1G_sG_a3 + C_outC_inG_a1G_sG_a3] / [1 + G_sG_a3G_a2 + C_inG_a1G_sG_a3] | Final content complete. In markup, the deleted old line 371 and the inserted row 1 sit tightly above the numerator. Markup only. | Confirmed (normal markup) | R0. Optional spacing. Unaffected. |
| 19 | 87 / 15 | 1 + G_s(s,α)[G_a3G_a2 + C_inG_a1G_a3 + C_outC_inG_a1G_a3] = 0 | **`0` lost.** Shows "… ] = (19)" (#-run `=0#`). | **Confirmed. Substantive.** | **R1** → `=0` + `#`. Exact. |
| 20 | 88 / 16 | Y(s) ≔ G_a3(s)[G_a2(s) + C_in(s) G_a1(s)(C_out(s) + 1)] | Complete. Crowding only. Algebra consistent with Eq 19. | — | R0. Unaffected. |
| 21 | 88 / 16 | 1 + G_s(s,α) Y(s) = 0 | **`0` lost** (#-run `=0#`). | **Confirmed. Substantive.** | **R1**. Exact. |
| 22 | 88 / 16 | 1 + Y(s) / (m s² + 2ζ√(m(αk)) s + αk) = 0 | Complete. `=0` is in a separate run (control). | — | R0. Unaffected. |
| 23 | 88 / 16 | CE(s,α) = m s² + 2ζ√(m(αk)) s + αk + Y(s) = 0 | **`0` lost** (#-run `=0#`). | **Confirmed. Substantive.** | **R1**. Exact. |
| 24 | 88 / 16 | α_cr = max{α ∈ (0,1] ∣ ∃ω ∈ ℝ: CE(jω,α) = 0}. | Formula complete. Trailing period lost (`.#`). The converter italicizes "max" (cosmetic). | Additional (punctuation) | R1, optional. Exact. |
| 25 | 88 / 16 | CE(jω_cr,α) = −m ω_cr² + j(2ζ ω_cr √(mαk)) + αk + Y(jω_cr) = 0. | **`0.` lost.** Shows "… = (25)" (#-run `=0.#`). | **Corrected**: the zero and the period are both lost | **R1**. Exact. |
| 26 | 89 / 17 | −m ω_cr² + αk + Re{Y(jω_cr)} = 0. | **`0.` lost** (#-run `=0.#`). | **Corrected** (zero and period) | **R1**. Exact. |
| 27 | 89 / 17 | α = (m ω_cr² − Re{Y(jω_cr)}) / k | Complete. Crowding only. | — | R0. Unaffected. |
| 28 | 89 / 17 | 2ζ ω_cr √(mαk) + Im{Y(jω_cr)} = 0. | **`0.` lost** (#-run `=0.#`). | **Corrected** (zero and period) | **R1**. Exact. |
| 29 | 89 / 17 | α = (Im{Y(jω_cr)})² / (4ζ² ω_cr² m k) | Complete. Algebra verified from Eq 28. | — | R0. Unaffected. |
| 30 | 89 / 17 | (m ω_cr² − Re{Y}) / k = (Im{Y})² / (4ζ² m k ω_cr²) | Complete. Crowding only. | — | R0. Unaffected. |
| 31 | 89 / 17 | 4ζ² m ω_cr² (m ω_cr² − Re{Y(jω_cr)}) = (Im(Y(jω_cr)})² | Complete as authored. **Visible mismatched delimiter "Im( … }"**: the inner `m:d` has the default begChr `(` with endChr `}`. Present in the source and in native Word, so this is not a conversion error. Algebra verified (Eq 30 × 4ζ²mkω_cr²). | **Additional: SRC** | No formatting repair. A probable typo fix would set begChr `{` to match Eqs 26–30. The intended meaning is clear, but this is a visible notation edit, so it needs the author's approval and should stay separate from the formatting repair. |
| 32 | 94 / 22 | b_g(C_out,T) = ‖[C_out; I](I + T C_out)^(−1)[I T]‖_∞^(−1) | Formula complete. **Label reads "32)".** `(` lost and the label merges with the ∞^(−1) script (#-run `#(` with a literal `(`, not `m:d`). | **Confirmed** (label damage, formula intact) | **R2**. Exact. Re-conversion still needed to verify. |
| 33 | 95 / 23 | H = 1/(1 + T C_out) · [C_out, T C_out; 1, T] (2×2) | Formula complete. **"33)"**. | **Confirmed** | **R2**. Exact. |
| 34 | 95 / 23 | H H* = 1/\|1+TC_out\|² [C_out, TC_out; 1, T][C_out*, 1; (TC_out)*, T*] = (1+\|T\|²)/\|1+TC_out\|² [\|C_out\|², C_out; C_out*, 1] | Formula complete (all three 2×2 matrices). **"34)"**. Product verified algebraically. | **Confirmed** | **R2**. Exact. |
| 35 | 95 / 23 | (\|C_out\|² − λ)(1 – λ) − \|C_out\|² = 0 | **` 0` and `(` lost.** Shows "… = 35)" (#-run `= 0#(`). | **Confirmed. Substantive.** | **R2**: `= 0` + `#` + `(`, or `m:d`. Exact. Additional cosmetic note: "1 – λ" uses EN DASH U+2013, not minus U+2212. Optional glyph swap preserves meaning. |
| 36 | 95 / 23 | σ_max²(H) = (1 + \|T\|²)(1 + \|C_out\|²) / \|1 + T C_out\|² | Formula complete. **"36)"**. | **Confirmed** | **R2**. Exact. |
| 37 | 95 / 23 | b_g(C_out,T) = inf_ω (\|1 + T(jω)C_out(jω)\|) / (√(1 + \|T(jω)\|²) √(1 + \|C_out(jω)\|²)) | Complete. The label touches the fraction bar. The redundant outer parentheses in the numerator come from the source and are harmless. | **Confirmed: cosmetic only** | R0, optional spacing. Unaffected. |
| 38 | 96 / 24 | b_s(L) = inf_ω \|1 + L(jω)\| / (1 + \|L(jω)\|) | Complete. Crowding only. | — | R0. Unaffected. |
| 39 | 97 / 25 | GM ≥ (1 + b_s) / (1 − b_s) | Complete. Crowding only. | — | R0. Unaffected. |
| 40 | 97 / 25 | PM ≥ 2 sin^(−1)(b_s) | Complete. Crowding only. | — | R0. Unaffected. |
| 41 | 98 / 26 | ẋ(t) = A x(t) + B u(t) | Complete. Crowding only. | — | R0. Unaffected. |
| 42 | 98 / 26 | ẋ(t) = A x(t) | Complete. Crowding only. | — | R0. Unaffected. |
| 43 | 98 / 26 | V(x) = xᵀ P x, P = Pᵀ ≻ 0 | **`0` lost.** Shows "≻ (43)" (#-run ` ≻ 0#`). Also **left-aligned**: bare `m:oMath` with no `oMathPara`. The literal ᵀ (U+1D40) renders correctly. | **Confirmed**, plus additional layout | **R1** (` ≻ 0` + `#`). Exact. L optional. |
| 44 | 98 / 26 | V̇(x) = ẋᵀ P x + xᵀ P ẋ | Complete. Crowding only. | — | R0. Unaffected. |
| 45 | 98 / 26 | V̇(x) = xᵀ(Aᵀ P + P A) x | Complete. Crowding only. | — | R0. Unaffected. |
| 46 | 98 / 26 | Aᵀ P + P A ≺ 0 | **`0` lost.** Shows "≺ (46)" (#-run ` ≺ 0 #`). | **Confirmed. Substantive.** | **R1**. Exact. |
| 47 | 98 / 26 | ẋ_T = A_T x_T + B_T y_C | Complete. Crowding only. | — | R0. Unaffected. |
| 48 | 98 / 26 | y_T = C_T x_T | Complete. Crowding only. | — | R0. Unaffected. |
| 49 | 99 / 27 | ẋ_C = A_C x_C + B_C e | **Old journal: final `e` lost** (BEFORE #-run `e #`). | **Confirmed.** Applied locally. | **Applied** (see section B). Formula nodes are byte-identical, the `e` is kept, and only `#` was removed. **Meaning preserved exactly.** The native Word render shows `e`. Journal re-conversion is unverified. |
| 50 | 99 / 27 | y_C = C_C x_C + D_C e | **Old journal: final `e` lost.** The BEFORE paragraph had `jc=right` and no `oMathPara`, which shifted it right. | **Confirmed.** Applied locally. | **Applied.** Formula nodes are byte-identical. **Meaning preserved exactly.** Re-conversion is unverified. |
| 51 | 99 / 27 | e = −C_T x_T | Complete, but **left-aligned** in the journal: bare `m:oMath` with no `oMathPara`. Native Word centers it. | Additional (layout) | L, optional. Unaffected. |
| 52 | 99 / 27 | ẋ_T = A_T x_T + B_T(C_C x_C + D_C e) = (A_T − B_T D_C C_T) x_T + B_T C_C x_C | Complete. Algebra verified with Eqs 47, 50, 51. | — | R0. Unaffected. |
| 53 | 99 / 27 | ẋ_C = A_C x_C + B_C e = −B_C C_T x_T + A_C x_C | Complete. Algebra verified. | — | R0. Unaffected. |
| 54 | 99 / 27 | [ẋ_T; ẋ_C] = A_cl [x_T; x_C] (2×1 blocks) | Complete. Crowding only. | — | R0. Unaffected. |
| 55 | 99 / 27 | A_cl = [A_T − B_T D_C C_T, B_T C_C; −B_C C_T, A_C] (2×2 blocks) | Complete. Consistent with Eqs 52–53. | — | R0. Unaffected. |
| 56 | 99 / 27 | A_comb = γ A_C1 + (1 − γ) A_C2 | Complete. Crowding only. | — | R0. Unaffected. |
| 57 | 99 / 27 | B_comb = γ B_C1 + (1 − γ) B_C2 | Complete. Crowding only. | — | R0. Unaffected. |
| 58 | 99 / 27 | C_comb = γ C_C1 + (1 − γ) C_C2 | Complete. Crowding only. | — | R0. Unaffected. |
| 59 | 99 / 27 | D_comb = γ D_C1 + (1 − γ) D_C2 | Complete. Crowding only. | — | R0. Unaffected. |
| 60 | 100 / 28 | A_cl,comb = [A_T − B_T D_Comb C_T, B_T C_Comb; −B_Comb C_T, A_Comb] | Complete. | Additional (SRC, minor) | R0. SRC note: the subscript "Comb" is capitalized here but "comb" in Eqs 56–59. Notation only. Do not change. |
| 61 | 100 / 28 | A_cl,comb = γ[…C1 blocks…] + (1 − γ)[…C2 blocks…] | Complete. Equality with Eq 60 holds because every block is affine in the controller matrices. | — | R0. Unaffected. |
| 62 | 100 / 28 | A_cl,comb = γ A_cl1 + (1 − γ) A_cl2 | Complete. Crowding only. | — | R0. Unaffected. |
| 63 | 100 / 28 | A_cl,combᵀ P + P A_cl,comb = γ(A_cl1ᵀ P + P A_cl1) + (1 − γ)(A_cl2ᵀ P + P A_cl2) | Complete. Crowding only. | — | R0. Unaffected. |
| 64 | 100 / 28 | A_cl1ᵀ P + P A_cl1 ≺ 0, A_cl2ᵀ P + P A_cl2 ≺ 0 | **The second `0` is lost.** Shows "≺ (64)" (#-run `≺ 0#`). The first inequality is intact. | **Confirmed. Substantive.** | **R1** (`≺ 0` + `#`). Exact. |
| 65 | 100 / 28 | A_cl,combᵀ P + P A_cl,comb ≺ 0 | Complete. `≺ 0` is in its own run (control). | — | R0. Unaffected. |
| 66 | 100 / 28 | γ(t) = {0, t < t*; (t − t*)/T_s, t* < t < T_s; 1, t > T_s}, | Cases complete. The trailing comma is lost (`,#`). The label sits on the middle row as "T_s(66)", which could be misread as a product (cosmetic, but confusing). | Additional | R1, optional. Spacing L. Exact. **SRC concern**: the ramp (t − t*)/T_s reaches 1 at t = t* + T_s, not at T_s, and t = t*, t = T_s are unassigned. Flag only. Do not change. |
| 67 | 102 / 30 | G_T(s) = 31.64 (s + 49.35)/(s + 1658) | Complete. Crowding only. | — | R0. Unaffected. |
| 68 | 103 / 31 | Y(s) = (4.23×10⁶ s⁴ + 1.798×10⁹ s³ + 4.229×10¹¹ s² + 5.046×10¹³ s + 1.536×10¹⁵) / (s⁴ + 428.3 s³ + 1.014×10⁵ s² + 3.299×10⁵ s). | Formula complete. The period is lost (`.#`). The label protrudes past the right text margin. | Additional | R1, optional. L spacing. Exact. |
| 69 | 103 / 31 | A_cl,a = 6×6. Row 1: −431.7, −443.6, −408.4, −370.8, −311.2, 1154. Sub-diagonal 512.0, 256.0, 256.0, 128.0, −8.2. Zeros elsewhere. | Complete. All 36 entries match the source. | — | R0. Unaffected. |
| 70 | 104 / 32 | A_cl,b = the same as Eq 69 except (1,5) = −232.8 and (1,6) = 1339 | Complete. All 36 entries match. | — | R0. Unaffected. |
| 71 | 104 / 32 | P = symmetric 6×6 (diagonal 0.0069, 0.0067, 0.0139, 0.0118, 0.0150, 0.9457) | Complete. Symmetry verified for all 15 pairs. **Left-aligned** (bare `m:oMath`). | Additional (layout) | L, optional. Unaffected. |
| 72 | 105 / 33 | F_BW = k_0[ρ d_m + (1 − ρ) z], | Formula complete. The comma is lost (`,#`). The source contains invisible ZWSP U+200B characters, which are harmless. | Additional (punctuation) | R1, optional. Exact. |
| 73 | 105 / 33 | ż = (ḋ_m − ν(E) β_b \|ḋ\| z \|z\|^(n−1) − ν(E) γ_b ḋ \|z\|^n) / η(E) | Complete. The dot over d_m sits high and left because the accent spans the subscripted group (cosmetic). | Additional (SRC note) | R0. SRC note: \|ḋ\| and ḋ lack the subscript m used in the leading ḋ_m. Possible notation slip. Flag only. |
| 74 | 105 / 33 | Ė = z ḋ_m, | Formula complete. The comma is lost (`, #`). | Additional (punctuation) | R1, optional. Exact. |
| 75 | 105 / 33 | ν(E) = 1 + δ_ν E, | **`E,` lost.** Shows "1 + δ_ν(75)", which reads as a function of 75 (#-run `E, #`). | **Corrected**: E and the comma are lost | **R1** (`E, ` + `#`). Exact. |
| 76 | 105 / 33 | η(E) = 1 + δ_η E. | **`E.` lost.** Shows "1 + δ_η(76)". | **Corrected**: E and the period are lost | **R1**. Exact. |
| 77 | 106 / 34 | k̂(t) = Σ_{i∈𝒲(t)}[d_m(t_i) − d̄_m(t)][F_BW(t_i) − F̄_BW(t)] / Σ_{i∈𝒲(t)}[d_m(t_i) − d̄_m(t)]² | Complete. Overbars and the hat are correct. The sum limits render as side subscripts, which is equivalent. | — | R0. Unaffected. |
| 78 | 106 / 34 | α(t) = k̂(t) / k_0 | Complete. Crowding only. | — | R0. Unaffected. |
| 79 | 107 / 35 | J_1 = arg max_k (Σ_i y_n^1(i) x_m(i − k)). | Formula complete. The period is lost (`.#`). | Additional (punctuation) | R1, optional. Exact. |
| 80 | 107 / 35 | J_2 = √(Σ_{i=1}^N [x_m(i) − y_n^1(i)]² / Σ_{i=1}^N [y_n^1(i)]²), J_3 = max_i\|x_m(i) − y_n^1(i)\| / max_i\|y_n^1(i)\| | Complete. Crowding only. | — | R0. Unaffected. |
| 81 | 107 / 35 | J_4 = √(Σ_i^N [xₘ(i) − xᵣ^(1)(i)]² / Σ_i^N [xᵣ^(1)(i)]²), J_5 = √(Σ_i^N [x_n^(2) − x_r^(2)(i)]² / Σ_i^N [xᵣ^(2)(i)]²), J_6 the same with (3) | **J_4 numerator shows "x☐(i)"**: the literal U+2098 `ₘ` has no glyph in the journal font. The literal `ᵣ` (U+1D63) does render, but as upright text with the (k) superscript offset. | **Confirmed**, plus additional | **R3** on `xₘ`, and optionally `xᵣ`. Same symbol, so meaning is preserved. Only the glyph source changes. **SRC notes (do not change)**: the J_5 and J_6 numerators x_n^(2) and x_n^(3) lack "(i)", and the lower limit "i" differs from "i=1" in Eq 80. |
| 82 | 107 / 35 | J_7 = max_i\|x_{m(i)} − x_r^{(1)(i)}\| / max_i\|x_r^{(1)(i)}\|. J_8 and J_9 are the same with x_n^{(2)(i)}, x_r^{(2)(i)}, x_n^{(3)(i)}, x_r^{(3)(i)} | Formula rendered as authored. The trailing period is lost (`. #`). **The sample index (i) sits inside the subscripts and superscripts** in the source OMML, so it is also wrong in native Word. | Additional: **SRC** | R1, optional (period). Moving "(i)" to the baseline (x_m(i), x_r^(1)(i)) would match Eqs 80–81, but it is a structural notation change. It needs the author's decision and must not be bundled with the formatting repair. |

## B. Eq 49–50: BEFORE vs CURRENT equivalence (independently verified)

- **Package.** All 50 ZIP members are present in both files. Only `word/document.xml` differs. Among the 508 body paragraphs, only indices 187 and 188 (Eqs 49 and 50) differ. With those two paragraphs blanked, the two documents serialize byte-identically. The CURRENT SHA256 matches the parent's claim.
- **Formula nodes.**
  - BEFORE Eq49: `oMathPara > oMath > eqArr > e` = [sSub(acc(˙, x), C), `=`, sSub(**A**, **C**), ` `, sSub(x, C), `+`, sSub(**B**, **C**), ` `, run `e #`, d(SEQ 49)].
  - CURRENT Eq49: tab, `oMath` = the same first eight nodes, **byte-identical**, followed by run `e`. Then tab, `(`, SEQ field `49`, `)`.
  - Eq50 is the same: run ` e #` became ` e`, and the seven preceding nodes are byte-identical.
  - Intended formulas: **ẋ_C = A_C x_C + B_C e** and **y_C = C_C x_C + D_C e**. Bold and run properties are unchanged.
  - **Verdict: mathematically equivalent. No symbol, script, accent, or style changed.**
- **Numbering.** The SEQ field moved from math text (`m:t` instruction) to an ordinary `w:instrText` field. The bookmarks `eq_49` (id 137) and `eq_50` (id 138) still wrap only the cached digits. The single `REF eq_49` cross-reference resolves to the same "49". No `REF eq_50` exists. Sequence order is unchanged.
- **Revisions.** BEFORE 49/50 had no ins/del revisions. All 62 pre-existing revisions by the author are untouched, because every other paragraph is byte-identical. The new `pPrChange` ids 205 and 206 are unique. Neither the old nor the new journal render is affected by these changes.
- **Native render** (`repaired-27.png`): both equations show the final italic *e*, ẋ_C, bold A_C/B_C/C_C/D_C, and right-aligned (49)/(50) level with (47)/(48).

**Objections and risks with the 49–50 fix.** None of these change the mathematics.
1. The labels "(49)" and "(50)" are Times New Roman runs. Every other label is a Cambria Math run inside the equation. The difference is visible in the native render: different digit shapes. This is cosmetic, and the fix is to give these runs the Cambria Math font.
2. Each `pPrChange` contains a `w:rPr`. ECMA-376 `CT_PPrBase` does not allow `rPr` there. Word tolerates it, but a strict journal converter might not. Suggest removing the inner `w:rPr`.
3. The tracked-format revisions carry the author name "Codex", which will be visible to reviewers in the tracked PDF. The structural change (removed `#`, eqArr, and oMathPara; new tab, `(`, field, `)`) is not tracked as ins/del. That is acceptable because the visible content is identical. Consider dropping the `pPrChange` entirely, since a formatting-only repair does not need tracking, or re-authoring it under the manuscript author's name.
4. Eq49 lost its `oMathPara`, so the math is now inline-mode inside a tabbed paragraph. There is no visual effect because it has no fractions or limits.
5. **Consistency.** 49–50 now use a different numbering mechanism from the other 80 equations. Evidence from the control equations (22, 65, 17) indicates that R1, isolating `#`, is a smaller, uniform fix for every affected equation. If the author prefers one mechanism throughout, 49–50 could be reverted to eqArr with `e` and `#` in separate runs. **Both approaches preserve meaning.** Neither has been proven in a journal re-conversion.

## C. Repair proposals and meaning verdict

- **R1, isolate `#`** (Eqs 7, 19, 21, 23, 25, 26, 28, 43, 46, 64, 75, 76, plus optional punctuation-only 5, 24, 66, 68, 72, 74, 79, 82). The text and OMML node tree stay the same, and only the run boundary moves. **Meaning preserved exactly.** None of these paragraphs contains tracked revisions (only 17 and 18 do), so no revision is touched.
- **R2** (Eqs 32–36): isolate `#` and `(`, or rebuild the number as `m:d`. **Meaning preserved exactly.**
- **R3** (Eq 81 J_4 `ₘ`, optional `ᵣ`): replace the Unicode subscript letter with a native OMML script of the same letter. **Same symbol, meaning preserved.** This is a glyph-level change, upright to italic, which matches J_5–J_9. If the author wants zero visual change in Word, keep the upright style with `m:sty p` on the script.
- **L** (Eqs 43, 51, 71, and spacing for 37, 66, 68): layout only.
- **Not to be done under formatting**: the SRC items for Eqs 31, 66, 73, 81 (J_5/J_6 "(i)"), and 82 ("(i)" inside scripts), plus minor notation in Eqs 10 and 60. The bold inconsistencies are also left alone: A_cl,a, A_cl,b, and P in Eqs 69–71 are non-bold, and Γ in Eq 1 is non-bold although the prose calls it bold.

## E. Summary

- **Formula content lost in the journal conversion, needing a substantive repair:** 7, 19, 21, 23, 25, 26, 28, 35, 43, 46, 64, 75, 76, 81, plus 49 and 50, which are already repaired locally.
- **Equation number damaged, formula intact:** 32, 33, 34, 36 (35 also loses `0`).
- **Punctuation only** (period or comma lost; mathematics intact): 5, 24, 66, 68, 72, 74, 79, 82. Eqs 25, 26, 28, 75, and 76 lose punctuation together with their substantive loss.
- **Spacing and layout only:** label crowding on essentially all equations, with 37, 66, and 68 most visible. Left alignment on 43, 51, 71. The right-shift of 50 is fixed locally. Eq 18's inserted row crowds in markup view only.
- **Corrections to the parent's findings:**
  - Eqs 25, 26, 28 lose "0." (zero and period), not only the zero.
  - Eqs 75 and 76 lose "E," and "E.".
  - The cause is a single mechanism: characters sharing the `#` run are dropped. That explains all the losses and the 32–36 label damage.
- **Additions to the parent's findings:**
  - Eight punctuation-only losses.
  - Left alignment of 43, 51, 71.
  - Source issues in 31, 66, 73, 81, and 82.
- **Eq 49–50 verdict:** mathematically equivalent to BEFORE and correctly scoped. Minor objections: label font, `rPr` inside `pPrChange`, the "Codex" author name, and a numbering mechanism inconsistent with the other equations.
- **Outside equation scope** (prose, for awareness only):
  - Journal line 658 says "substituting Equations (56–59) into Equation (56)". (55) seems intended.
  - Line 786 says "α determines the residual post-yield stiffness", but Eq 72 uses ρ.

**Not fully verified:**
- No new journal conversion was run. The R1 and R2 fixes, and the parent's 49–50 tab layout, remain **unproven in the journal pipeline**. R1 is strongly supported by three in-document controls.
- I did not generate native Word renders myself, as instructed. The absence of a native Word glyph for `ₘ` (Eq 81) and the native appearance of all equations other than 47–57 rest on the parent's renders.
