# Council package: Paper 2 v211 comment fixes (Introduction I1 first sentence and I3)

Repository: C:\Users\Victus\Desktop\folder_working\a purdue\aa reasearch\Gaurav Setup\ColumnSetup_gaurav
Read-only task. Do not edit any file except your own output file.

## Your job
Grade the proposed draft below. First read writing/md/council.md (the rating procedure and five criteria) and follow it: read the introduction of every benchmark paper listed in writing/ref_papers/README.md (P01 docx, P02-P11 original.pdf or fulltext) before rating. Rate the five council criteria. Add a sixth criterion:

6. **Author comments.** Does the draft answer each author comment listed below, in intent, without pasting the notes literally? Verdict, score 1-5, and quote any comment not fully answered.

Also check every citation claim in the draft against the evidence files listed below (supported attribution verb? overclaim?). Report unsupported claims as required corrections.

Output format (per writing/md/council.md): for each criterion a verdict ("matches", "partly matches", "does not match"), a score 1-5, the benchmark passages compared (paper ID and section). Quote each departing sentence and suggest the smallest fix. Do not rewrite the whole draft. End with an overall score out of 5 and a list of required corrections separated from optional preferences.

## Proposed draft

### I1 (only the first sentence changes)
OLD first sentence: "Simplified models make analytical predictions of inelastic seismic response uncertain, so experiments remain the most reliable means to evaluate it, as Shing and Mahin [1] noted."
NEW I1: "Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it, as Shing and Mahin [1] noted. They pointed out, however, that the shake tables used for these experiments limit the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was applied as early as 1969, when Hakuno et al. [2] used an analog computer to calculate the dynamic response of a cantilever beam. This calculation used the restoring force measured from the beam instead of an assumed hysteresis law. Takanashi et al. [3] then coupled a digital computer on-line to hydraulic actuators. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step."

### I2 (fixed context, not under review)
"To reduce the size of the physical test, Dermitzakis and Mahin [4] later developed substructuring for on-line tests. Only the part with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. Shing and Mahin [5] had observed that on-line tests load the specimen much more slowly than an earthquake does, so they may miss strain-rate effects. To load the specimen at the actual rate, Nakashima et al. [6] developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet Horiuchi et al. [7] showed that, in such real-time tests, a delay in the actuator response acts as negative damping. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in displacement control."

### I3 OLD (being replaced)
"In the displacement-controlled arrangement presented by Silva et al. [8], a transfer system imposes the computed interface displacement on the specimen. The specimen force is measured and returned to the numerical substructure, which computes the next displacement. The transfer system that imposes this displacement comprises an inner-loop controller, a servo-valve and a hydraulic actuator. However, Dyke et al. [9] showed that the dynamics of the transfer system couple with those of the specimen through control–structure interaction. To improve tracking despite this coupling, an outer controller acts on the tracking error. This error is the difference between a reference derived from the computed displacement and the measured actuator displacement. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. The behavior that motivates the physical testing of the specimen therefore also changes the dynamics that the outer controller must stabilize."

### I3 NEW (under review)
"Dyke et al. [8] showed that the velocity of the loaded structure feeds back into these actuator dynamics, a coupling known as control–structure interaction. Carrion and Spencer [9] included this interaction in a parametric model of the transfer system, which also comprises the inner-loop controller, servo-valve and hydraulic actuator. They used such a model to design an outer controller that improves the tracking of the computed displacement. Building on this work, Silva et al. [10] presented a benchmark problem that provides the community with realistic models and common virtual tests to compare such controllers. In this benchmark, the outer controller acts on the tracking error, the difference between a reference derived from the computed displacement and the measured actuator displacement. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. The behavior that motivates the physical testing of the specimen therefore also changes the dynamics that the outer controller must stabilize."

### I4 (fixed context, opening)
"When the specimen degrades during the experiment, the changed loop dynamics make the hybrid simulation susceptible to instability. Gálmez and Fermandois [11] pointed out that instability produces excessive displacements that can damage the specimen or the laboratory equipment. ..."

### Abstract opening (fixed context)
"Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities. Hybrid simulation (HS) addresses this limitation by testing the components that are difficult to model and computing the rest. In HS, a transfer system imposes the computed displacements on the specimen, thereby incorporating the specimen dynamics into the control loop. ..."

## Author comments being answered (verbatim)
1. On "uncertain" in I1 sentence 1: "strong statement, can be inaccurate, maybe? are not yet trustworthy? maybe?"
2. On old I3 sentences 1-3: "this is redundancy, i like the reference but we can refer to it as a benchmark that has been useful for the community by providing... also we have to mention the dyke work first because silva's work was built on it. also we should have a citation of the work done by spencer here where he provided parametric model of the actuators and servo valve..."
3. On "However" before Dyke: "no the correct connection here, silvas work was built on it"
4. On old I3 sentences 5-8: "think again about this connection. this should be combined with the spencer citation, the oldest that describes parametric dynamics of the actuator"

## References and evidence
- [1] Shing and Mahin (1984), UCB/EERC-84/01. Evidence: writing/.agent/paper2_front_matter/history_research/ledger.md (P1: confidence in analytical predictions is limited because idealizations introduce uncertainty).
- [8] Dyke, Spencer, Quast and Sain (1995), J. Eng. Mech. 121(2), 322-338. [9] Carrion and Spencer (2007), "Model-based strategies for real-time hybrid testing," NSEL-006, UIUC. [10] Silva et al. (2020), "Benchmark control problem for real-time hybrid simulation," MSSP 135, 106381. Evidence: writing/.agent/paper2_front_matter/history_research/spencer_ledger.md, and the Silva preprint writing/ref_papers/P08/fulltext.txt (Sections 1, 3.3, 4.2, 5.2).
- Paper context and terminology: writing/md/paper2.md. Writing rules: writing/md/writing_guide.md, writing/md/connected_paragraphs.md, writing/md/dodo-writing-preferences.md.
