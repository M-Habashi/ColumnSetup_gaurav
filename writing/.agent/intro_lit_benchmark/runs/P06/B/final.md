# Paragraph outline

1. Why test a component within a larger dynamic structure? Explain real-time substructuring and interface compatibility, then introduce transfer-system error as the practical obstacle.
2. Why are multiple actuators harder? Explain coupled plant dynamics and the relation between actuator and structural coordinates. Introduce the experimentally grounded maRTHS benchmark as a shared virtual test.
3. How have controllers addressed the benchmark? Compare the benchmark LQG example and the CATS-based decoupled and coupled designs, their information needs and virtual results. Explain the remaining engineering need without claiming adaptive multi-axis control is new.
4. Why distinguish tracking from stability? Relate compensation to an independent monitoring question and the limited evidence for both.
5. What does this study do and how is it evaluated? Introduce decentralized RLS compensation, uncertain plant models and virtual earthquake cases, with the scope of the evidence explicit.

# Introduction and integrated literature review

Understanding the response of a structure to an earthquake can require detailed testing of a component that is difficult to represent reliably in a numerical model. Real-time hybrid simulation (RTHS) combines that physical component with a numerical representation of the rest of the structure. The numerical and physical substructures exchange responses throughout the test, while actuators impose the computed interface motion on the specimen. The timing matters when the component response depends on loading rate. Silva et al. [1] describe a benchmark in which the transfer system is designed to track a displacement command while the numerical model advances in real time. A discrepancy between imposed and calculated motion changes the interaction between the substructures, so achieving accurate interface motion is part of reproducing the intended dynamic response.

Transfer-system dynamics make this task more demanding when several actuators act on the same specimen. Motion in each actuator can affect more than one measured response, and structural translation and rotation must be related to actuator displacements. Condori Uribe et al. [2] developed a multi-axial RTHS benchmark in which two hydraulic actuators and a stiff coupler impose translation and rotation on a steel frame. They characterized the physical setup and provided models and data for virtual control studies. The benchmark includes a three-story reference frame and a partition with a central frame as the experimental substructure. Its plant model and uncertainty descriptions offer a common setting for examining whether a controller can track the interface motion when the coupled transfer system differs from its nominal description.

A controller must address both the coupled dynamics and the delay between the desired and realized motion. Condori Uribe et al. [2] provided a linear quadratic Gaussian (LQG) design as a baseline for the benchmark, making the tradeoff between tracking performance and robustness available for comparison. Aguila et al. [3] subsequently studied conditional adaptive time series (CATS) compensation for the same virtual problem. Their first design combined feedforward CATS with feedback proportional-integral-derivative controllers and a model-based inverse decoupler. Added dynamics made the decoupler realizable for their plant. Their second design combined CATS with a coupled model predictive controller and a Kalman filter using a nominal state-space model. The approaches therefore use adaptive compensation but differ in how plant interaction is handled and what plant information the controller requires.

Aguila et al. [3] reported that CATS-based designs reduced actuator delay in their virtual cases, but the best design depended on the performance criterion. Their results also showed unequal tracking performance across the two actuators and differences between local tracking and global structural response. These observations matter because matching one actuator well does not by itself establish that all interface motions or structural responses are reproduced equally well. They also show that adaptive compensation and multi-actuator control had already been investigated on this benchmark. These results motivate examining how a decentralized adaptive compensator tracks both actuators under the benchmark's coupled plant uncertainty.

Tracking accuracy and stability are related but distinct concerns. In a virtual single-actuator benchmark, Gálmez and Fermandois [4] developed an energy-based online indicator to warn of developing instability under different compensation conditions. Their indicator addresses monitoring of the evolving hybrid test, while a displacement compensator aims to improve the commanded motion delivered by the transfer system. The indicator and compensation address different aspects of test performance. Tracking results under a specified plant uncertainty characterize the tested conditions, while stability monitoring requires its own analysis.

This study develops a robust decentralized adaptive compensator, RoDeAC, for displacement tracking in the multi-axial benchmark. The numerical interface translation and rotation are transformed into two actuator displacement targets, and a recursive least squares adaptive compensator is applied in decentralized actuator coordinates. The method is evaluated through virtual benchmark simulations using a family of frequency-response plant models with random parameters and three earthquake ground motions. Tracking in actuator and interface coordinates is examined under the modeled uncertainty. The resulting tracking performance is compared with the benchmark controller within those virtual cases.

# References

[1] Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. “Benchmark control problem for real-time hybrid simulation.” Author preprint, 6 February 2019. Published article DOI: https://doi.org/10.1016/j.ymssp.2019.106381.

[2] Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. “Experimental benchmark control problem for multi-axial real-time hybrid simulation.” Frontiers in Built Environment 9 (2023): 1270996. https://doi.org/10.3389/fbuil.2023.1270996.

[3] Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. “Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation.” Frontiers in Built Environment 10 (2024): 1384235. https://doi.org/10.3389/fbuil.2024.1384235.

[4] Gálmez, C., and Fermandois, G. “Online Stability Analysis for Real-Time Hybrid Simulation Testing.” Frontiers in Built Environment 6 (2020): 134. https://doi.org/10.3389/fbuil.2020.00134.

# Sentence repairs

- Opening: “Hybrid simulation combines a physical specimen with a numerical model to study the response of a larger structural system.” Relation added: establishes the parent technique and its physical–numerical partition before the real-time variant.
- Middle: “Multiple actuators can impose motion in more than one direction, but their interactions complicate control of the interface.” Relation added: connects the need for multidimensional tests to the increasing number of controlled interface degrees of freedom.
- Closing: “The preceding sections formulate the benchmark problem, describe the compensator, and evaluate its performance in virtual tests.” Relation added: connects the study's technical development and evaluation to the concluding discussion without inventing section numbers.

# Repaired weak paragraph

Real-time hybrid simulation couples a physical specimen to a numerical structural model, making the fidelity of the test dependent on the transfer of interface motions and forces. Silva et al. [1] describe a displacement-tracking benchmark that represents actuator dynamics and uncertainty, while Condori Uribe et al. [2] extend the benchmark setting to coupled multi-axial motion with two actuators. Aguila et al. [3] investigated adaptive compensation and coupled or decoupled control for this multi-axial benchmark in virtual tests. Their results motivate further study of tracking across both actuators under uncertain coupled dynamics. This study examines a decentralized recursive least squares compensator on the virtual benchmark with uncertain plant models and earthquake inputs.

The original paragraph's universal guarantees, claim that all earlier work considered delay alone, claim of a first complete solution, full-scale physical validation, and assertion that no uncertainty or further validation remains were unsupported or false. The supplied study evidence is virtual and does not establish universal performance across nonlinear specimens.

# Evidence ledger and access audit

- [1] Silva et al., author preprint dated 6 February 2019, abstract and selected passages from sections 2–3, including 3.1 and 3.3–3.5. Original describes the physical frame, numerical/experimental partition, transfer-system dynamics, virtual benchmark and controller assessment. Short excerpt: “de-synchronization at the interface”. The DOI identifies the later published article, not the inspected author-preprint version. The original describes a single-actuator benchmark, not a multi-actuator physical test.
- [2] Condori Uribe et al., 2023 version of record, overview and selected passages and headings from sections 3 and 4. The frame partition, two-actuator coupler, virtual model and uncertainties are described. Short excerpt: “translation and rotation”. Physical characterization supports the virtual benchmark but does not turn the present work into a physical experiment.
- [3] Aguila et al., 2024 version of record, sections 2.3.1–2.3.3, 2.4.2, 3 and 4. The inverse decoupler is plant-model-based and needs added dynamics for realizability. CATS–MPC uses a nominal state-space model and state estimator. Virtual results differ by actuator and metric. Short excerpt: “the best performance per criterion was not uniform”. This is an explicit close competitor, not evidence that adaptive maRTHS control was absent.
- [4] Gálmez and Fermandois, 2020 version of record, overview and selected passages and headings from sections 2–4. Energy-based online stability warning is evaluated in virtual RTHS cases. Short excerpt: “stability warning indicator”. This is a monitoring result rather than a claim about the present controller.
- Present study: supplied brief and body/closing excerpts only. RoDeAC, decentralized RLS, coordinate transformation, random-parameter FRF plant family, three earthquake motions and virtual evaluation are supplied facts. No target original or introduction was opened.

# Material revisions

Reframed the competing-method gap as a direct tracking question and removed repetitive contrast. Tightened the distinction between tracking and stability monitoring. Stated the benchmark-controller comparison in the final objective without implying an unreported physical experiment.

# Unresolved evidence

New Scite discovery and editorial-status rechecks were unavailable due to the shared quota. Targeted web discovery found additional leads, but their publication dates and original methods were not established for use here. No claim of an exhaustive historical gap is made. Detailed source verification is limited to the sections actually inspected, and the investigation of neighboring methods in other disciplines remains incomplete. The final review is therefore not fully verified as a complete map of the historical literature.

