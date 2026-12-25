# Round 01 — Prof. Dyke, review 1

- Sent: 2026-11-24 (`sent/`). Received: 2026-12-12, email "Paper suggestions" (`received/Paper2_Manuscript sjd.docx`, `received/email_2026-12-12.txt`).
- Tracked word edits (75 ins / 41 del): accept all. Margin comments tracked in `comments.json` (source of truth) and `progress.html`.
- Decisions are recorded here; they are applied to the Word file only when the author says so.
- 2026-12-14: new working version `paper 2/Paper2_Manuscript.docx` = copy of her file; all her tracked changes accepted (Accept All); decisions #1–#8 applied with Track Changes on; comments #1–#8 marked resolved.

## Current text of revised paragraphs

### Abstract (after #1, #2; 299 words)

Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities. Hybrid simulation (HS) addresses this limitation by testing the components that are difficult to model and computing the rest. In HS, a transfer system imposes the computed displacements on the physical specimen, thereby incorporating the specimen dynamics into the control loop. Previous studies show that stiffness loss can reduce the stability margin by effectively amplifying the controller open-loop gain. Specimen degradation therefore makes HS susceptible to instability, a safety hazard for personnel and equipment. Because this mechanism has not been verified experimentally, this study first aims to confirm it on a physical specimen. The second aim is to establish a framework that monitors stability online and updates an adaptive PID controller to complete the test safely while maintaining good tracking performance. For the first aim, a plant that includes a steel column anchored to a concrete foundation is identified before and after anchorage damage is introduced. The tests show that a 25% stiffness loss amplifies the loop gain by a factor of about 2.4. This amplification lowers the normalized coprime factor (NCF) margin from 0.59 to 0.34, below the recommended guideline. For the second aim, an NCF online stability indicator (NCF-OSI) framework is proposed for single-actuator HS to estimate the margin from the reference and measured actuator displacements. This estimate updates the adaptive controller to ensure the margin remains near the predefined target. In a physical HS test with the fixed outer controller, a growing actuator oscillation appears as the specimen degrades, necessitating test termination. In contrast, the proposed adaptive outer controller allows the test to be completed safely for the entire earthquake record as the specimen's tangent stiffness decreases at large displacements and recovers near its initial position.

### 1. Introduction, paragraph 1 (after #3, #4, #5)

Experiments are necessary to evaluate inelastic seismic response when simplified models cannot reliably predict it [1]. Hybrid simulation allows large-scale seismic testing by calculating the dynamic response numerically while actuators load the tested structure [1]. This approach was explored as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam, using the restoring force measured from the beam for the calculations instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators in 1975. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.

### 1. Introduction, paragraph 2 (after #6)

To reduce the size of the physical test, Dermitzakis and Mahin [4] developed substructuring for on-line tests. Only the part of the structure with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] observed that these initial on-line tests load the specimen much more slowly than an earthquake does, so they may disregard strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a time lag due to actuator dynamics acts as negative damping in the system. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in the model of the plant.

## Global changes

- "NCF OSI" -> "NCF-OSI" in all 25 remaining occurrences (#7).

## Decisions

| # | Section | Comment | Decision | Status |
|---|---|---|---|---|
| 1 | Abstract | Is the framework limited in some way, for instance, SDOF? | Abstract: added "for single-actuator HS" after "framework is proposed" (first "for single-degree-of-freedom (SDOF) HS"; changed after the independent review, since the reference structure is a three-story frame); to stay at 300 words, "through a mechanism that is equivalent to amplifying" -> "by effectively amplifying" (Astra trim). Applied in Word (tracked), resolved. | done |
| 2 | Abstract | Regains stiffness, this is going to cause some confusion. Clarify. | Abstract: deleted "HS often considers testing to examine damage or failure."; last sentence "specimen loses and regains stiffness" -> "specimen's tangent stiffness decreases at large displacements and recovers near its initial position" (Gemini wording). Abstract now 299 words. Applied in Word (tracked), resolved. | done |
| 3 | 1. Introduction | Flip this sentence around... experiments are necessary... | Intro P1: first sentence flipped to "Experiments are necessary to evaluate inelastic seismic response when simplified models cannot reliably predict it [1]." (Astra). Applied in Word (tracked), resolved. | done |
| 4 | 1. Introduction | Do you mean seismic? | Resolved with #3/#5: "these experiments" removed; sentence now says "large-scale seismic testing" (Astra). Applied in Word (tracked), resolved. | done |
| 5 | 1. Introduction | Avoid this start and just start with the advantages of HS with a citation. It seems repetitive from so many past papers. | Intro P1: both shake-table sentences + "addresses this limitation" sentence replaced by "Hybrid simulation allows large-scale seismic testing by calculating the dynamic response numerically while actuators load the tested structure [1]."; also 19XX -> 1975 (Astra). Check [1] supports "large-scale". Applied in Word (tracked), resolved. | done |
| 6 | 1. Introduction | Are we sure this was the actuator response, not the communication delay? If so, call it a time lag due to actuator dynamics. | Intro P2: "a delay in the actuator response" -> "a time lag due to actuator dynamics" (Astra = Gemini; Horiuchi 1995 attributes the lag to hydraulic actuator dynamics). Applied in Word (tracked), resolved. | done |
| 7 | 1. Introduction | You can adjust. It just seems like one acronym this way. | Global: follow her two tracked edits and write "NCF-OSI" (hyphen) everywhere; 25 remaining "NCF OSI" replaced in Word; figure labels (Figs. 4, 10, 11) updated after the independent review. Applied in Word (tracked), resolved. | done |
| 8 | 1.1 Literature review | For some this is the numerical substructure loop. Clarify your assumed architecture somehow. | Intro P3: added "In this architecture, the outer controller loop is nested inside the numerical substructure loop, which is closed by measured force feedback." after "...which together form its plant."; 1.1 P1 last sentence: "numerical substructure loop closed by force feedback, the nested outer controller loop closed by displacement feedback remains" (Gemini + author "nested"). | done |
| 9 | 1.1 Literature review | Which paper is this in? | 1.1 P2: "In linear virtual studies," -> "In the linear virtual studies of the latter work," (Gemini v2; refers to Gálmez and Fermandois [20] without repeating the citation). Applied in Word (tracked), comment resolved. | done |
| 10 | 1.2 Scope and objectives | Maybe "gaps", which are what you discuss above. | 1.2: kept "objectives" (Section 1.1 defines two objectives); "To address these objectives" -> "To achieve these objectives" (Gemini). Applied in Word (tracked), comment resolved. | done |
| 11 | 1.2 Scope and objectives | verification | 1.2 contribution 2: "Experimental implementation of the NCF-OSI" -> "Experimental verification of the NCF-OSI" (Astra, one-word change). Applied in Word (tracked), comment resolved. | done |
| 12 | 2.1 Experimental setup | This is the experimental setup, are there tests? | 2.1: "tests of this section" -> "tests of Section 2.2" (author). Applied in Word (tracked), resolved. | done |
| 13 | 2.1 Experimental setup | Find a way to define this before you use it, and explain what the "inner" controller is too. | 2.1 setup paragraph: added "The MTS inner-loop controller regulates the actuator displacement to follow the command from the user-designed outer controller."; "serves as the feedback signal of" -> "is fed back to the outer controller to close"; "to the actuator" -> "to the inner-loop controller"; loop paragraph "so only the outer controller loop is closed" -> "and the outer controller loop is closed" (Astra). Applied in Word (tracked), resolved. | done |
| 14 | 2.1 Experimental setup | Move this to the top of this section, and then provide Figure 1. | 2.1: setup paragraph + photo moved to the top (tracked move); Figures 1<->2 renumbered in captions and text, incl. Section 2.2 "loop of Figure 2" (Astra). Applied in Word (tracked), resolved. | done |
| 15 | 3.1.1 Direct identification branch | Usually this is a "frame", and the Hanning is a window, which is a function. (window -> frame, windows -> frames, 4 places) | 3.1, 3.1.1, 3.1.2, Table 1, 3.2: "window(s)" -> "frame(s)" for the sample block (20 places in the Word file); kept "Hann-windowed", "Hann window w[r]", "Windowed FFT" (Fig. 5) and symbol T_w (Astra = Gemini). Applied in Word (tracked), resolved. | done |
| 16 | 3.1.1 Direct identification branch | Or Hanning? | Kept "Hann" (no text change). Reply added in Word (not resolved): "I used \"Hann,\" as in the textbook Window Functions and Their Applications in Signal Processing (Prabhu, 2014)." | done |
| 17 | 3.1.2 Output-power inference branch | Not a complete sentence. Is this small "w"? | 3.1.2 after Eq. (30): kept capital "With" (Eq. 30 ends the previous sentence); "g~n = gn" -> "g~n equals gn" (upright text inside the equation) (Astra = Gemini). Applied in Word (tracked), resolved. | done |
| 18 | 3.1.3 Per-frequency fusion | Good. I was going to ask for this. | Praise, no change needed. | done |
| 19 | 3.1.3 Per-frequency fusion | The reviewer will ask how you know this is general enough to apply to various experiments. Clarify when this is applicable and when it does not work. | End of 3.1.3: added "The proposed framework is intended for single-actuator HS experiments in which the specimen degrades slowly enough for the adaptive controller to respond as the NCF-OSI margin is updated every 0.125 s using 0.5 s frames. To allow sufficient time for adaptation, the earthquake record used in Section 4 is slowed by a factor of 10." (Astra v2 from author idea). Applied in Word (tracked), resolved. After the independent review: "SDOF HS" -> "single-actuator HS". | done |
| 20 | 3.2 Calibration | Are there units for this value? | No text change. Reply added in Word (not resolved): "No, the estimation error is dimensionless because it is the difference between two NCF margins, which are dimensionless." Separate open item: benchmark code counts unsafe below b_tar - 0.02, manuscript says below b_tar. | done |
| 21 | 4.1 Reference structure and substructuring | Add that this is a limitation of the hydraulics? They will ask if you can do all of this calculation in real time. | 4.1: after "slowed by a time scale factor of 10" added "so that the NCF-OSI, which uses 0.5 s frames, can update as the specimen degrades, while all hybrid simulation and NCF-OSI calculations run in real time on the Speedgoat target at 2048 Hz" (Gemini base + author reason). Applied in Word (tracked), resolved. | done |
| 22 | 4.2 Test 1: fixed outer controller | 15 mm will seem small to some. Share the expected deformation when describing the building? Can you provide a zoom to the right of the large-amplitude region? | 4.1: added "For comparison, the desired displacement at this interface reaches 12.2 mm in the completed hybrid simulation (Test 2)."; 4.2: "an oscillation grows in d, reaching about 15 mm, as shown in the zoomed view on the right" (Astra). Figure 9 rebuilt (worktree temp/make_fig9.m): zoom 4.2-4.8 s on the right, switch-off line removed; caption adds "The right subplots enlarge the interval from 4.2 s to 4.8 s." Applied in Word (tracked), resolved. d peak 15.6 mm, y peak 1.45 mm (fig9_data.mat). | done |
| 23 | 4.3 Test 2: adaptive outer controller | Either "anchor cracks" or "anchor's cracks"? | 4.3: "the concrete around the anchor's cracks" -> "the concrete around the anchors cracks" (stray apostrophe removed; Astra = Gemini). Applied in Word (tracked), resolved. | done |
| 24 | 4.3 Test 2: adaptive outer controller | Good. | Praise, no change needed. | done |
| 25 | 4.3 Test 2: adaptive outer controller | Consider this. Maybe it is not a good way. | 4.3: kept her inserted "of the original" ("regains some of the original stiffness"); no further change. Resolved. | done |
| 26 | 4.4 Comparison with the reference structure | The dots in the above equation seem faint to me? | Eq. (47): the four dots were typed as upper limits (script size); replaced with proper dot accents (\dot) so they render full size on z and x_b. Equation number field kept. Applied in Word (tracked as equation replacement), resolved. After the independent review, the same fix was applied to Eq. (49) (y double dot and y dot) and to every g tilde (Eqs. 30-31 and inline text). | done |
| 27 | 4.4 Comparison with the reference structure | Is this right? | 4.4: kept her inserted "model" ("In the reference structure model"); correct, matches Section 4.1 linear frame model. Resolved. | done |
| 28 | Data Availability Statement | Consider posting it in DesignSafe when the paper is published. Gaurav will need to be involved in that decision and have his papers submitted. | No text change. Reply added in Word (not resolved): "Thank you. I will talk to Gaurav about it." | done |
| 29 | Funding | Post this submitted version on arXiv if Gaurav agrees, so it is available and you get credit. The other paper took a long time to get reviewed. | No text change. Reply added in Word (not resolved): "Thank you. I will talk to Gaurav about it." | done |

## Fixes after the independent review (2026-12-14)

All tracked in Word.
- "SDOF HS" -> "single-actuator HS" (abstract, end of 3.1.3).
- Faint stacked marks rebuilt as proper accents: Eq. (49) y double dot and y dot; every g tilde (Eqs. 30-31 and inline).
- Figures 4, 10, 11: "NCF OSI" -> "NCF-OSI" (Fig. 4 label redrawn, `figures/fig_osi_loop.png`; Figs. 10-11 regenerated in the worktree).
- Conclusions: "experimentally implemented" -> "experimentally verified".
- 1.1: "due to the unintentional instability" -> "due to an unintentional instability".
- 2.1: "and the outer controller loop is closed" -> "and only the outer controller loop is closed".
- Double space before "equals" (Eq. 30 sentence) removed.

## Prof. Dyke tracked changes (accepted in the new version)

All accepted with Accept All. Listed for context: `…before` **[change]** `after…`.

| # | Section | Type | Deleted | Inserted | Context |
|---|---|---|---|---|---|
| 1 | Abstract | insert |  | physical  | … the computed displacements on the  ▮ specimen, thereby incorporating the… |
| 2 | Abstract | insert |  | HS  | …en dynamics into the control loop.  ▮ often considers testing to examine … |
| 3 | Abstract | insert |  | often considers | …dynamics into the control loop. HS  ▮  testing to examine damage or failu… |
| 4 | Abstract | insert |  |  testing to  | …he control loop. HS often considers ▮ examine damage or failure. Previous… |
| 5 | Abstract | insert |  | examine  | …oop. HS often considers testing to  ▮ damage or failure. Previous studies… |
| 6 | Abstract | insert |  | damage or failure.  | …often considers testing to examine  ▮ Previous studies show that stiffnes… |
| 7 | Abstract | replace | keeping  | maintaining  | … to complete the test safely while  ▮ good tracking performance. For the … |
| 8 | Abstract | delete | performed  |  | …nchorage damage is introduced. The  ▮ tests show that a 25% stiffness los… |
| 9 | Abstract | replace | multiplies  | amplifies  | …sts show that a 25% stiffness loss  ▮ the loop gain by a factor of about … |
| 10 | Abstract | replace | about  | a factor of about  | …ss loss amplifies the loop gain by  ▮ 2.4. This amplification lowers the … |
| 11 | Abstract | insert |  | - | …NCF online stability indicator (NCF ▮ OSI) framework is proposed to estim… |
| 12 | Abstract | delete |   |  | …CF online stability indicator (NCF- ▮ OSI) framework is proposed to estim… |
| 13 | Abstract | replace | keep  | ensure  | …updates the adaptive controller to  ▮ the margin remains near the predefi… |
| 14 | Abstract | insert |  | remains  | …ve controller to ensure the margin  ▮ near the predefined target. In a ph… |
| 15 | Abstract | replace | whole  | entire  | …est to be completed safely for the  ▮ earthquake record as the specimen l… |
| 16 | 1. Introduction | delete | However,  |  | …reliable means to evaluate it [1].  ▮ While shake tables are often used f… |
| 17 | 1. Introduction | delete | the  |  | …reliable means to evaluate it [1].  ▮ While shake tables are often used f… |
| 18 | 1. Introduction | replace | s | While s | …reliable means to evaluate it [1].  ▮ hake tables are often used for thes… |
| 19 | 1. Introduction | insert |  | are often  | …valuate it [1]. While shake tables  ▮ used for these experiments impose l… |
| 20 | 1. Introduction | insert |  |   | …re often used for these experiments ▮ impose limits on the size, weight a… |
| 21 | 1. Introduction | insert |  | impose | …e often used for these experiments  ▮  limits on the size, weight and str… |
| 22 | 1. Introduction | insert |  | s | … for these experiments impose limit ▮  on the size, weight and strength o… |
| 23 | 1. Introduction | insert |  | on  | …or these experiments impose limits  ▮ the size, weight and strength of th… |
| 24 | 1. Introduction | replace | applied  | explored  | …ested structure. This approach was  ▮ as early as 1969, when Hakuno et al… |
| 25 | 1. Introduction | insert |  | , | …namic response of a cantilever beam ▮  using the restoring force measured… |
| 26 | 1. Introduction | delete | . |  | …amic response of a cantilever beam, ▮  using the restoring force measured… |
| 27 | 1. Introduction | delete | This calculation  |  | …mic response of a cantilever beam,  ▮ using the restoring force measured … |
| 28 | 1. Introduction | insert |  | ing | …c response of a cantilever beam, us ▮  the restoring force measured from … |
| 29 | 1. Introduction | delete | ed |  | …esponse of a cantilever beam, using ▮  the restoring force measured from … |
| 30 | 1. Introduction | insert |  |  for the calculations | …toring force measured from the beam ▮  instead of an assumed hysteresis l… |
| 31 | 1. Introduction | insert |  |  in 19XX | …uter on-line to hydraulic actuators ▮ . At each time step, the actuators … |
| 32 | 1. Introduction | delete | later  |  | …al test, Dermitzakis and Mahin [4]  ▮ developed substructuring for on-lin… |
| 33 | 1. Introduction | insert |  | of the structure  | …g for on-line tests. Only the part  ▮ with less reliable models, such as … |
| 34 | 1. Introduction | delete | had  |  | … a limitation. Shing and Mahin [5]  ▮ observed that these initial on-line… |
| 35 | 1. Introduction | insert |  | these initial  | … Shing and Mahin [5] observed that  ▮ on-line tests load the specimen muc… |
| 36 | 1. Introduction | replace | miss  | disregard  | …an an earthquake does, so they may  ▮ strain-rate effects. To load the sp… |
| 37 | 1. Introduction | insert |  |  in the system | …r response acts as negative damping ▮ . The dynamics of the actuator that… |
| 38 | 1. Introduction | replace | displacement control | the model of the plant | …must therefore be accounted for in  ▮ .… |
| 39 | 1. Introduction | insert |  | introduced a model to capture the actuator dynamics and  | …Dyke et al. [8]  ▮ showed that a factored feedback of … |
| 40 | 1. Introduction | delete | modeling  |  | … actuator dynamics and showed that  ▮ a factored feedback of the structur… |
| 41 | 1. Introduction | insert |  | d | …ed a benchmark problem that provide ▮  the community with realistic model… |
| 42 | 1. Introduction | delete | s |  | …d a benchmark problem that provided ▮  the community with realistic model… |
| 43 | 1. Introduction | replace | tests  | framework  | …ealistic models and common virtual  ▮ to compare and contrast such contro… |
| 44 | 1. Introduction | insert |  |  and contrast | …common virtual framework to compare ▮  such controllers.… |
| 45 | 1. Introduction | replace | the  | a given  | …nd may reduce the effectiveness of  ▮ controller, leading to instability … |
| 46 | 1. Introduction | delete |  tuning |  | …effectiveness of a given controller ▮ , leading to instability [11]. If t… |
| 47 | 1. Introduction | insert |  | , either as part of the test profile or  | …ental substructure has been damaged ▮ due to the unintentional instabilit… |
| 48 | 1. Introduction | insert |  | due to the unintentional instability | …her as part of the test profile or  ▮ , repeating the hybrid simulation c… |
| 49 | 1. Introduction | insert |  | the | …intentional instability, repeating  ▮  hybrid simulation can be costly [1… |
| 50 | 1. Introduction | delete | a |  | …entional instability, repeating the ▮  hybrid simulation can be costly [1… |
| 51 | 1. Introduction | insert |  | numerically  | … be costly [12]. Gomaa et al. [11]  ▮ demonstrated one possible mechanism… |
| 52 | 1. Introduction | replace | numerically  | one | … al. [11] numerically demonstrated  ▮  possible mechanism by which degrad… |
| 53 | 1. Introduction | delete | a |  | …. [11] numerically demonstrated one ▮  possible mechanism by which degrad… |
| 54 | 1. Introduction | insert |  | - | …tor online stability indicator (NCF ▮ OSI). This indicator evaluates the … |
| 55 | 1. Introduction | delete |   |  | …or online stability indicator (NCF- ▮ OSI). This indicator evaluates the … |
| 56 | 1.1 Literature review | replace | whereas  | however  | … from instability caused by delay,  ▮ instability arising from gain ampli… |
| 57 | 1.1 Literature review | replace | from  | based on | …Updating the controller  ▮  measured signals is instead the fo… |
| 58 | 1.1 Literature review | insert |  |   | …Updating the controller based on ▮ measured signals is instead the foc… |
| 59 | 1.1 Literature review | insert |  | only  | …tation. Most of these methods were  ▮ evaluated virtually, but Chen et al… |
| 60 | 1.1 Literature review | insert |  | approach  | … numerical substructure loop. This  ▮ requires a high-fidelity transfer-s… |
| 61 | 1.1 Literature review | insert |  |  of the plant | …lity transfer-system representation ▮  rather than the common lumped time… |
| 62 | 1.1 Literature review | delete | lead  |  | …unexpected events early, providing  ▮ time for controller intervention in… |
| 63 | 2.1 Experimental setup | replace | The goal of the tests is to | To | … ▮  compare the outer controller loop … |
| 64 | 2.1 Experimental setup | insert |  | , t | …roller loop before and after damage ▮ he plant is first identified in the… |
| 65 | 2.1 Experimental setup | delete | . T |  | …ler loop before and after damage, t ▮ he plant is first identified in the… |
| 66 | 2.1 Experimental setup | replace | has  | exhibits  | …rage is undamaged and the specimen  ▮ its initial stiffness. The specimen… |
| 67 | 2.1 Experimental setup | replace | of  | with  | …onal stiffness. Finally, the plant  ▮ the degraded specimen is identified… |
| 68 | 2.2 Effect of degradation on stability | insert |  |  a | …e actuator control point dropped by ▮ pproximately 25%.… |
| 69 | 2.2 Effect of degradation on stability | insert |  | pproximately | …actuator control point dropped by a ▮  25%.… |
| 70 | 2.2 Effect of degradation on stability | replace | on  | in  | …With the same controller  acting  ▮ both states, the open-loop transfer… |
| 71 | 2.2 Effect of degradation on stability | insert |  | . Therefore, | …eline proposed by Gomaa et al. [11] ▮  the mechanism also appears in a ph… |
| 72 | 2.2 Effect of degradation on stability | delete | , so |  | …ed by Gomaa et al. [11]. Therefore, ▮  the mechanism also appears in a ph… |
| 73 | 2.3 Problem statement | insert |  | s | …cimen degrades, as Section 2.2 show ▮ . Conversely, a controller tuned fo… |
| 74 | 2.3 Problem statement | delete | ed |  | …imen degrades, as Section 2.2 shows ▮ . Conversely, a controller tuned fo… |
| 75 | 3.1 Framework Architecture | replace | combines  | incorporates  | …and  sent to the plant . The plant  ▮ the transfer system, including cont… |
| 76 | 3.1.1 Direct identification branch, | insert |  | to reduce spectral leakage,  | …w are weighted by the Hann window   ▮ presented by Blackman and Tukey [36… |
| 77 | 3.1.1 Direct identification branch, | insert |  | the  | …measured response remains close to  ▮ sensor noise. Each frequency bin th… |
| 78 | 3.1.2 Output-power inference branch | replace | there | in those regions | … detect a loss of stability margin  ▮ . Yet the outer controller loop sti… |
| 79 | 4.3 Test 2: Using the adaptive outer con | insert |  | ’ | …e as the concrete around the anchor ▮ s cracks. When the NCF OSI estimate… |
| 80 | 4.3 Test 2: Using the adaptive outer con | replace | keeps  | ensures  | …daptive outer controller therefore  ▮ the test remains stable as the spec… |
| 81 | 4.3 Test 2: Using the adaptive outer con | insert |  | remains  | …troller therefore ensures the test  ▮ stable as the specimen stiffness ch… |
| 82 | 4.3 Test 2: Using the adaptive outer con | replace | while  | as  | …re ensures the test remains stable  ▮ the specimen stiffness changes, so … |
| 83 | 4.3 Test 2: Using the adaptive outer con | insert |  | of the original  | …However, the specimen regains some  ▮ stiffness when it returns near its … |
| 84 | 4.4 Comparison with the reference struct | insert |  |  model | …In the reference structure ▮ , the Bouc–Wen spring replaces the … |
| 85 | 5. Conclusions | insert |  | In structural engineering it is common to  | … ▮ examine the behavior of specimens t… |
| 86 | 5. Conclusions | insert |  | examine the behavior of | …ctural engineering it is common to  ▮  specimens that have been damaged, … |
| 87 | 5. Conclusions | insert |  |  specimens  | …s common to examine the behavior of ▮ that have been damaged, and realist… |
| 88 | 5. Conclusions | insert |  | that have been damaged, and realistic testing  | … examine the behavior of specimens  ▮ is essential to understand both com… |
| 89 | 5. Conclusions | insert |  | is essential  | …een damaged, and realistic testing  ▮ to understand both component behavi… |
| 90 | 5. Conclusions | insert |  | to understand bo | …and realistic testing is essential  ▮ th component behavior and structura… |
| 91 | 5. Conclusions | insert |  | th component behavior and structural system behavior | …sting is essential to understand bo ▮ . This study verified degradation-i… |
| 92 | 5. Conclusions | insert |  | .  | …vior and structural system behavior ▮ This study verified degradation-ind… |
