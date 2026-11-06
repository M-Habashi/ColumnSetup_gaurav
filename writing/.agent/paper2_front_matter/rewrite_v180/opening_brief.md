# Brief: rewrite the opening of the abstract and the introduction (v180 draft, revision 3)

## Author instruction (2026-11-03)
"The starting of abstract or introduction is the importance and motivation of hybrid simulation.
First we start with the importance of experimental testing then its limitation when it comes to full scale test then how hybrid simulation resolves that."

## Task
1. Replace the first sentence of the abstract in draft_merged.md with a 2-3 sentence opening that follows:
   importance of experimental testing -> limitation of full-scale (shake-table) testing -> how hybrid simulation resolves it,
   then connect smoothly into the existing second idea (the specimen is part of the outer controller loop) and the rest of the abstract.
   Keep the abstract at or below about 270 words in total. Trim elsewhere in the abstract if needed without losing any key number or move.
2. Rewrite introduction paragraph 1 in the same order. The new motivation may form its own short paragraph, followed by the existing
   description of the displacement-controlled arrangement (Silva et al., Dyke et al., outer controller loop). Keep that existing
   content and its final sentence ("The specimen is therefore part of the loop, so the behavior that motivates its physical testing
   also changes the dynamics that the outer controller must stabilize."), which must still lead into paragraph 2.
3. Change nothing else.

## Verified sources (use only these, cite as {citet:key} or {citep:key})
- najafi2023 (NEW key, Najafi et al. 2023, "Hybrid simulation with multiple actuators: A state-of-the-art review", Engineering Structures, DOI 10.1016/j.engstruct.2022.115284). Author manuscript p.3, Section 1:
  - "Experimental testing is a fundamental step in the development of innovative, sustainable, and reliable materials and structural systems."
  - "shake table testing is limited by the equipment available to test an entire floor plan with a base excitation. Shake tables have size and payload limitations, and often the consequence is testing of scaled structures."
  - "With HS, only the structural elements of interest are experimentally tested and the excitation can be applied with more flexibility through different actuator configurations. Although size and capacity limitations continue to exist with HS, a wider range of experiments are possible in a wider range of labs."
  - "hybrid simulation ... where the behavior of a complete structure is simulated via the interaction of numerical modeling and experimental testing"
  - "quasi-static testing often employs simplistic cyclic trajectories which are not entirely representative of the behaviors experienced by a structural element under environmental loading."
- ou2020 (Ou et al. 2020, Frontiers in Built Environment 6:103), p.1-2 Introduction:
  - "is typically viewed as a cost-effective method for dynamic analysis of infrastructures. In a hybrid simulation, structural components are (1) expected to experience significant nonlinearity or (2) difficult to model accurately and are thus tested physically and are known as the experimental substructure. The rest of the structure is included in a numerical model"
  - "hybrid simulation is known to preserve both global and local observations for structural performance assessment."
- silva (Silva et al. 2020, Benchmark control problem for RTHS), author preprint Introduction:
  - "Despite past efforts to establish computational models of complex structural systems subjected to extreme loading conditions, simulation alone is often insufficient to understand these systems. Experimental testing is essential, and when the system under consideration is too large to fit in a laboratory, more creative testing methods need to be exploited. Hybrid simulation methods provide a critical bridge between physical experimentation and new developments in computational modeling"
  Note: preprint wording. Prefer najafi2023/ou2020 for the motivation claims. silva is already cited for the displacement-controlled arrangement.
Do not cite anything else. Do not claim anything the quotes do not support (for example, no claim about dollar costs, no claim of "first").
The tests in this paper are NOT real time (the record is slowed by a time scale factor of 10). Say "hybrid simulation", never "real-time hybrid simulation".

## Rules (from writing_guide.md, paper2.md, dodo-writing-preferences.md)
- Open at a high level and narrow to the specific problem. Each sentence connects to the previous one, each paragraph to the next.
- Every citation sits beside the author name with an attribution verb matching the quote ("Najafi et al. [n] noted that ...", "pointed out", "presented"). Never a bare number attached to a claim without a name, except a repeat citep of an already named source in the same paragraph.
- Lead each citation sentence with the part of the source this work uses.
- Impersonal engineering voice, no first person, no semicolons, no "whose", few commas, about 15-20 words per sentence.
- Plain, varied words. Measured tone for the literature, positive tone for this work. No "Moreover", "It should be noted", "describe".
- Established terms only: hybrid simulation, numerical substructure, specimen, transfer system, outer controller loop.
- Do not pad. Simple ideas in simple words.

## Output
Write the abstract and the new introduction opening (through the end of the outer-loop paragraph) to opening_draft.md in this folder.
Below them, give a short proposition outline (one line per sentence: what it adds) and the word count of the full abstract.
