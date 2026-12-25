# 02_Dyke_R2_2026-12-14: margin comments

Text shown with tracked changes accepted. <mark>Highlighted</mark> = commented span.


---

## #1 (open) · 2. Problem formulation > 2.1 Experimental setup

**Comment:** They might view this as advertising a product. Better to just say “four typical anchors”

**Paragraph before:**

> This study focuses on single-actuator hybrid simulations of a three-story steel moment frame, with the column specimen forming the physical substructure under a time-scaled earthquake record. The NCF-OSI framework is first calibrated in numerical cases with known stability margins. It is then verified experimentally in physical hybrid simulations comparing a fixed outer controller with the adaptive outer controller. To assess global response accuracy, the floor responses from the adaptive experiment are compared against a numerical model of the complete reference frame. The remainder of the paper is organized as follows. Section 2 formulates the problem and presents the experimental effect of specimen degradation on the stability of the outer controller loop. Section 3 develops the online NCF-OSI estimation and adaptive control framework together with its numerical calibration. Section 4 reports the physical hybrid simulations and compares the adaptive response with the reference structure.

**Commented paragraph:**

> Figure 1 shows the experimental setup, in which the specimen is a steel column representing the physical substructure. Its base is anchored to a concrete block with four <mark>Hilti </mark>anchors, and its top is connected to the actuator. An MTS hydraulic actuator with a capacity of 10 kip imposes the lateral displacement at the top of the column. The inner-loop controller regulates the actuator displacement to follow the command from the user-designed outer controller. The internal LVDT of the actuator measures this displacement, which is fed back to the outer controller to close the outer controller loop. A Speedgoat real-time target runs the outer controller and sends the command to the inner-loop controller at 2048 Hz.

**Paragraph after:**

> Figure 1. Experimental setup: steel column specimen anchored to a concrete block and loaded laterally by a hydraulic actuator.
