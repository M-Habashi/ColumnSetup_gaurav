# Opening draft v180, revision 3 (motivation added to abstract and introduction)

## Abstract

Experimental testing is essential to develop reliable structural systems, but shake-table size and payload limits often lead to tests of scaled structures. Hybrid simulation addresses this limitation by testing only the hard-to-model components physically and computing the rest numerically. In the displacement-controlled form, the specimen is part of the outer controller loop that imposes the computed displacements. Virtual hybrid simulations showed that specimen stiffness loss amplifies the loop gain and reduces its normalized coprime factor (NCF) margin, which can destabilize the test, but this has not been verified experimentally. This study verifies the mechanism physically and implements the NCF online stability indicator (NCF OSI) from measured signals to drive an adaptive controller. The plant containing an anchored steel column specimen is identified before and after anchorage damage with the same outer controller. A 25% stiffness loss raises the loop gain about 2.4 times with little phase change, confirming gain amplification rather than added delay, and lowers the NCF margin from 0.59 to 0.34, below the 0.4 guideline. During loading, the NCF OSI estimates this margin from the reference and measured actuator displacements without a stiffness estimate, and an adaptive factor continuously scales the controller output to hold it near a target. Physical hybrid simulations of a three-story steel frame compare fixed and adaptive outer controllers. The fixed-controller test was stopped about 4.7 s into the ground motion as an oscillation grew. The adaptive-controller test completed the planned loading, with the adaptive factor reducing the controller output to as little as 24%. Hybrid simulations of degrading specimens can therefore be completed without stopping the test or switching controllers.

## 1 Introduction

{citet:najafi2023} noted that experimental testing is a fundamental step in the development of reliable materials and structural systems. They also pointed out that shake tables have size and payload limits, so complete structures are often tested at reduced scale. Hybrid simulation addresses this limitation by testing part of a structure physically while the rest is computed numerically. Because only the elements of interest are tested, a wider range of experiments becomes possible in a wider range of laboratories {citep:najafi2023}. {citet:ou2020} noted that the components tested physically are those expected to be significantly nonlinear or difficult to model accurately.

In the displacement-controlled arrangement presented by {citet:silva}, a transfer system imposes the computed interface displacement on the specimen, and the measured force returns to the numerical substructure. The transfer system comprises an inner-loop controller, a servo-valve and a hydraulic actuator, and {citet:dyke} showed that its dynamics couple with those of the specimen through control–structure interaction. An outer controller acts on the error between a reference derived from the computed displacement and the measured actuator displacement. It commands the transfer system and specimen, which together form its plant, and feedback of the measured displacement closes this outer controller loop. The specimen is therefore part of the loop, so the behavior that motivates its physical testing also changes the dynamics that the outer controller must stabilize.

## Proposition outline

Abstract
1. Experimental testing matters, and shake tables limit full-scale testing through size and payload (najafi2023).
2. Hybrid simulation addresses this by testing only the hard-to-model components physically and computing the rest numerically (najafi2023, ou2020).
3. In the displacement-controlled form, the specimen sits inside the outer controller loop (bridge to the problem).
4. Virtual studies showed the mechanism (gain amplification, NCF margin loss) but it lacks experimental verification (gap).
5. This study verifies the mechanism physically and implements the NCF OSI from measured signals for adaptation (aim).
6. Plant identified before and after anchorage damage with the same outer controller (method 1).
7. 25% stiffness loss, gain about 2.4, little phase change, NCF margin 0.59 to 0.34 below 0.4 (result 1).
8. NCF OSI from reference and measured displacements, adaptive factor holds the margin near a target (method 2).
9. Physical hybrid simulations of a three-story frame compare fixed and adaptive controllers (method 3).
10. Fixed controller test stopped about 4.7 s after the ground motion began (result 2).
11. Adaptive controller test completed the loading, factor down to 24% (result 3).
12. Degrading-specimen tests can be completed without stopping or switching (conclusion).

Introduction, paragraph 1 (motivation)
1. Experimental testing is fundamental to reliable materials and structural systems (najafi2023).
2. Shake-table size and payload limits often force reduced-scale tests of complete structures (najafi2023).
3. Hybrid simulation addresses this by splitting the structure into physical and numerical parts.
4. Testing only the elements of interest widens the range of experiments and laboratories (najafi2023).
5. The physical components are the significantly nonlinear or hard-to-model ones (ou2020), leading to the specimen in paragraph 2.

Introduction, paragraph 2 (outer controller loop): unchanged from draft_merged.md except that its first sentence ("Hybrid simulation evaluates ...") and the ou2020 sentence moved into paragraph 1 in revised form.

## Word count

Abstract: 267 words (wc -w; the previous abstract was 260). Trims: "hard-to-model components", "loop gain", "about 2.4 times", "hold it near a target", shorter fixed and adaptive test sentences. All numbers and moves kept.
