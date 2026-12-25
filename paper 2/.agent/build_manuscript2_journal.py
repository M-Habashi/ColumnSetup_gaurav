import re, json, html, os, sys, datetime
from urllib.parse import quote_plus
from latex2mathml.converter import convert


ARGMIN_BAD = '<mo /><mrow><mi>a</mi><mi>r</mi><mi>g</mi><mspace width="0.167em" /><mi>m</mi><mi>i</mi><mi>n</mi></mrow>'

def mml(tex, block=False):
    m = convert(tex, display="block" if block else "inline")
    return m.replace(ARGMIN_BAD, '<mo>arg&#x2009;min</mo>')

EQ = {}      # key -> number
WORD = {}    # "eqN" -> UnicodeMath
def eq(key, tex, word):
    n = len(EQ) + 1
    EQ[key] = n
    WORD[f"eq{n}"] = word
    return (f'<div class="equation" id="eq{n}"><div class="expression">{mml(tex, True)}</div>'
            f'<span class="eqno">({n})</span></div>')

def ref(k):
    return f'Equation <a href="#eq{EQ[k]}">({EQ[k]})</a>'

def inline(text):
    text = re.sub(r"\$(.+?)\$", lambda m: mml(m.group(1)), text)
    return text

def eqs_range(a, b):
    return f'<a href="#eq{EQ[a]}">({EQ[a]})</a>–<a href="#eq{EQ[b]}">({EQ[b]})</a>'

parts = []
P = lambda t: parts.append(f"<p>{inline(t)}</p>")
H2 = lambda num, t, id_: parts.append(f'<h2 id="{id_}"><span class="secno">{num}</span>{t}</h2>')
E = lambda *a: parts.append(eq(*a))
RAW = parts.append
H1 = lambda num, t, id_: parts.append(f'<h1 id="{id_}"><span class="secno">{num}</span>{t}</h1>')

def trow(cells, tag="td"):
    return "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>"

# ---------------------------------------------------------------- content

# Abstract and introduction: v180 rewrite (motivation of hybrid simulation, reviewed gap).
RAW('<h1 id="abstract">Abstract</h1>')
P('Experimental testing is essential to develop reliable structural systems, yet full-scale tests often exceed the capabilities of laboratory facilities. Hybrid simulation (HS) addresses this limitation by testing the components that are difficult to model and computing the rest. In HS, a transfer system imposes the computed displacements on the specimen, thereby incorporating the specimen dynamics into the control loop. Previous studies show that stiffness loss can reduce the stability margin through a mechanism that is equivalent to amplifying the controller open-loop gain. Specimen degradation therefore makes HS susceptible to instability, a safety hazard for personnel and equipment. Because this mechanism has not been verified experimentally, this study first aims to confirm it on a physical specimen. The second aim is to establish a framework that monitors stability online and updates an adaptive PID controller to complete the test safely while keeping good tracking performance. For the first aim, a plant that includes a steel column anchored to a concrete foundation is identified before and after anchorage damage is introduced. The performed tests show that a 25% stiffness loss multiplies the loop gain by about 2.4. This amplification lowers the normalized coprime factor (NCF) margin from 0.59 to 0.34, below the recommended guideline. For the second aim, an NCF online stability indicator (NCF OSI) framework is proposed to estimate the margin from the reference and measured actuator displacements. This estimate updates the adaptive controller to keep the margin near the predefined target. In a physical HS test with the fixed outer controller, a growing actuator oscillation appears as the specimen degrades, necessitating test termination. In contrast, the proposed adaptive outer controller allows the test to be completed safely for the whole earthquake record as the specimen loses and regains stiffness.')
H1("1", "Introduction", "sec1")
P('Simplified models reduce confidence in predictions of inelastic seismic response, so experiments remain the most reliable means to evaluate it {citep:shing1984}. However, the shake tables used for these experiments limit the size, weight and strength of the tested structure. Such tests are therefore often run at significantly reduced scales. Hybrid simulation addresses this limitation by calculating the dynamic response numerically while actuators, instead of a shake table, load the tested structure. This approach was applied as early as 1969, when {citet:hakuno1969} used an analog computer to calculate the dynamic response of a cantilever beam. This calculation used the restoring force measured from the beam instead of an assumed hysteresis law. {citet:takanashi1975} then coupled a digital computer on-line to hydraulic actuators. At each time step, the actuators imposed the computed displacement, and the measured response returned to the calculation of the next step.')
P('To reduce the size of the physical test, {citet:dermitzakis1985} later developed substructuring for on-line tests. Only the part with less reliable models, such as a shear wall, is then tested. This tested part is the specimen, which forms the physical substructure, while the rest of the structure is computed as the numerical substructure. The loading rate, however, remained a limitation. {citet:shing1983} had observed that on-line tests load the specimen much more slowly than an earthquake does, so they may miss strain-rate effects. To load the specimen at the actual rate, {citet:nakashima1992} developed a real-time form of these tests with a dynamic actuator and digital servo-mechanism. This form is now called real-time hybrid simulation. Yet {citet:horiuchi1995} showed that, in such real-time tests, a delay in the actuator response acts as negative damping. The dynamics of the actuator that imposes the computed displacement must therefore be accounted for in displacement control.')
P('{citet:dyke} showed that modeling a factored feedback of the structural velocity can represent the interaction between the actuator and the specimen, known as control–structure interaction. {citet:carrion2007} included this interaction, together with the inner-loop controller, servo-valve and hydraulic actuator, in a parametric model of the transfer system. From a fitted model of this coupled system, they designed an outer controller that improves tracking by acting on the tracking error. Feedback of the measured displacement closes the outer controller loop around the transfer system and specimen, which together form its plant. Building on these studies, {citet:silva} presented a benchmark problem that provides the community with realistic models and common virtual tests to compare such controllers.')
P('Specimen degradation changes the plant dynamics and may reduce the effectiveness of the controller tuning, leading to instability {citep:gomaa}. If the experimental substructure has been damaged, repeating a hybrid simulation can be costly {citep:ahmadizadeh2009eei}. {citet:gomaa} demonstrated numerically a possible mechanism by which degradation makes the outer controller loop more susceptible to instability. As the specimen loses stiffness, the same control action produces a larger response, which amplifies the loop gain and reduces its robustness. In their example, however, the delay margin of the loop did not indicate this low robustness against gain amplification. They therefore proposed the normalized coprime factor online stability indicator (NCF OSI). This indicator evaluates the NCF margin, a robustness margin that keeps the plant and controller separate. To compute this margin as the specimen degrades, they updated a parametric plant model with an online stiffness estimate. The resulting margin guided switching from a high-performance to a high-robustness controller in virtual hybrid simulations.')
P('When the degrading specimen is physical, the stability concerns identified in virtual simulations become a matter of laboratory safety. Maintaining stability as the specimen response evolves helps protect both the specimen and laboratory equipment during loading. Keeping the hybrid simulation stable under these conditions would also enable more complex experiments involving highly nonlinear specimen behavior. The following review examines what existing analyses, indicators and controllers provide toward these needs.')
H2("1.1", "Literature review", "s11")
P('One step toward a stable experiment is to predict whether the chosen configuration will be stable. Toward this goal, {citet:wallace2005stability} modeled delayed force feedback with delay differential equations to determine critical delays and assessed compensation experimentally. To relate that critical delay to the properties of the partitioned structure, {citet:maghareh2014switch} developed numerically and physically verified stability-boundary conditions. {citet:maghareh2017psi} then extended this predictive stability assessment to linear systems with multiple degrees of freedom. For such systems, {citet:gao2019stability} proposed a hybrid-system equation of motion that accounts for both amplitude and delay errors. Beyond linear systems, {citet:huang2022} performed a delay-margin stability analysis of hybrid simulation under coupled actuator delay and nonlinear behavior. Across these studies, the transfer system dynamics were represented by a lumped pure time delay. However, {citet:tang2018} showed that this pure-delay assumption has a low-frequency validity limit and presented a gain-margin predictor for high-order servo-hydraulic transfer systems. Pairing critical gain with critical delay, {citet:zhou2023} defined a relative stability indicator validated by numerical and physical single-degree-of-freedom tests. Both methods still rely on a pre-identified loop model without online updates, even though specimen parameters are not constant during an experiment. Because all these analyses assess the numerical substructure loop, the outer controller loop remains unaddressed as the specimen stiffness degrades.')
P('As the specimen response evolves, online indicators can be used to monitor its dynamics. {citet:ahmadizadeh2009eei} introduced an energy error indicator that combines measured specimen work with numerical energy terms. They evaluated this indicator in nonlinear virtual studies and using records from physical tests. A similar energy comparison underlies the stability warning indicator proposed by {citet:galmez}. This indicator compares the work of the feedback force with the energy dissipated by the numerical substructure. Both indicators are evaluated online from the measured force and displacement signals. In linear virtual studies, the stability warning indicator issued warnings before large displacements developed. These displacements resulted from instability caused by delay, whereas instability arising from gain amplification was not examined. In addition, the role of warnings was limited to informing the decision to stop the test instead of updating the controller.')
P('Updating the controller from measured signals is instead the focus of adaptive compensation. For example, {citet:chae2013} developed an adaptive time-series compensator that updates the coefficients of the system transfer function during the test. {citet:calayir} updated discrete feedforward coefficients by online least squares. {citet:ning2020}, by contrast, used a Kalman filter for discrete plant coefficients. Extended and unscented forms of this filter were combined with inverse-dynamics compensation by {citet:ruiz2024}. {citet:tsokanas2022} adapted a model-predictive controller through online plant identification. Because measurement noise can disturb these online estimates, {citet:aguila} restricted the updates when the noise-to-signal ratio is high. This restriction applies the conditional adaptation proposed by {citet:palacio2019} to coupled translation and rotation. Most of these methods were evaluated virtually, but {citet:chen2015} demonstrated adaptive compensation in physical hybrid tests with a full-scale magnetorheological damper. However, none of these approaches monitors the stability margin or adapts to regulate it online.')
P('Methods that intervene on the stability of the hybrid simulation itself come closer to such regulation. For instance, {citet:maghareh2020srcsys} proposed a self-tuning robust control system combining a nonlinear sliding-mode robustness layer with an online adaptation layer. Building on sliding-mode control, {citet:li2022asmc} combined least-squares plant estimation with online updates of the controller gain and boundary-layer thickness. These updates acted on plant parameters and tracking error in virtual hybrid simulations with a 90% loss of specimen stiffness and damping. Turning to power-based stabilization, {citet:peiris} added variable virtual damping to the numerical substructure, alongside adaptive feedforward filtering for synchronization. This damping dissipated spurious power detected from the measured force and displacement-derived velocity, maintaining stability in physical tests with a stiffening specimen. With power-flow supervision, {citet:bartl2020} adjusted the adaptive feedforward filters themselves. This supervision stabilized physical tests with a nonlinear spring while the adaptation continued. {citet:chen}, in contrast, designed a fixed $H_\\infty$ controller offline from frequency-domain delay and amplitude criteria. This controller was then tested physically with nonlinear viscous dampers. The physical tests in these studies, however, did not include degrading specimens.')
P('This omission reflects a broader gap in the literature on maintaining stability as a physical specimen degrades. Due to its nature, degradation specifically requires addressing the outer controller loop, not only the numerical substructure loop. This requires a high-fidelity transfer-system representation rather than the common lumped time-delay representation. In addition, pretest predictive analyses rely on prior knowledge of the system dynamics, so they cannot account for instabilities that arise during the experiment. In contrast, adaptive controllers such as phase-lead or delay compensators update control parameters online. However, they mainly target tracking of the numerical substructure displacement rather than internal instabilities arising from unmodeled dynamics or unexpected events. This limitation matters especially when the numerical or physical substructure is nonlinear, because the structural modes change as material nonlinearity evolves. The NCF OSI proposed by {citet:gomaa} addresses this gap because the NCF margin does not rely only on knowledge of system dynamics. This indicator can therefore detect instabilities from unmodeled dynamics or unexpected events early, providing lead time for controller intervention instead of termination. Yet their study demonstrated it only in virtual hybrid simulations, noting that experimental validation was in progress. This paper therefore extends these virtual findings to physical hybrid simulation with two objectives. The first is to verify experimentally that stiffness loss in a physical specimen amplifies the gain of the outer controller loop, as the virtual tests predicted. The second is to estimate the NCF margin online from measured signals and adapt the outer controller so that the experiment completes safely with good tracking.')
H2("1.2", "Scope and objectives", "s12")
P('To address these objectives, this study investigates degradation-induced instability experimentally using a steel column specimen that loses lateral stiffness through anchorage damage. The paper makes three main contributions:')
RAW('<ol>' + "".join(f"<li>{inline(t)}</li>" for t in ['<b>Experimental verification of gain amplification.</b> The plant formed by the transfer system and specimen is identified before and after anchorage damage under the same outer controller, confirming in a physical setup that stiffness loss amplifies the open-loop gain and reduces the NCF margin.', '<b>Experimental implementation of the NCF OSI.</b> An online estimation framework is developed to evaluate the NCF OSI during physical hybrid simulation, addressing practical experimental challenges such as limited excitation bandwidth, measurement noise, and evolving specimen dynamics without relying on an online stiffness estimate.', '<b>Continuous adaptive outer controller.</b> The estimated NCF margin continuously updates the adaptive factor $\\lambda$ to scale the outer controller output in real time, maintaining stability near a target margin while preserving tracking performance as the specimen stiffness degrades and recovers.']) + '</ol>')
P('This study focuses on single-actuator hybrid simulations of a three-story steel moment frame, with the column specimen forming the physical substructure under a time-scaled earthquake record. The NCF OSI framework is first calibrated in numerical cases with known stability margins. It is then verified experimentally in physical hybrid simulations comparing a fixed outer controller with the adaptive outer controller. To assess global response accuracy, the floor responses from the adaptive experiment are compared against a numerical model of the complete reference frame. The remainder of the paper is organized as follows. Section 2 formulates the problem and presents the experimental effect of specimen degradation on the stability of the outer controller loop. Section 3 develops the online NCF OSI estimation and adaptive control framework together with its numerical calibration. Section 4 reports the physical hybrid simulations and compares the adaptive response with the reference structure.')

H1("2", "Problem formulation", "sec2")
H2("2.1", "Experimental setup", "s21")
P("The goal of the tests is to compare the outer controller loop before and after damage. The plant is first "
  "identified in the initial state, while the anchorage is undamaged and the specimen has its initial stiffness. The "
  "specimen is then pushed laterally until the concrete around the anchors cracks and the base loses part of its "
  "rotational stiffness. Finally, the plant of the degraded specimen is identified, and Section 2.2 compares "
  "the two states.")
P("No numerical substructure is involved in the tests of this section, and the measured force is therefore not fed "
  "back. The reference $u(t)$ is a prescribed displacement, so only the outer controller loop is closed. As Figure 1 "
  "shows, the outer controller $C(s)$ acts on the tracking error $u(t)-y(t)$ and sends the command $v(t)$ to the "
  "plant $H(s)$. The measured displacement $y(t)$ is then fed back to the controller, which closes the loop with "
  "unity feedback.")
RAW('''<figure id="fig_loop"><svg role="img" aria-labelledby="flt fld" viewBox="0 0 560 130">
<title id="flt">Outer controller loop with a prescribed reference u(t), used to identify the plant H(s) in the initial and damaged states</title>
<desc id="fld">The reference u enters a summing junction, where the measured displacement y is subtracted. The tracking error enters the controller C(s), which sends the command v to the transfer system and specimen H(s). The output y is fed back to the summing junction.</desc>
<style>#fig_loop svg text{font-size:13px}#fig_loop svg .lb{font-size:14px}</style>
<defs><marker id="fla000" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#000"/></marker><marker id="fla1689BA" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#1689BA"/></marker><marker id="fla404040" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#404040"/></marker></defs>
<g fill="#CCCCCC" stroke="#000" stroke-width="0.8"><rect x="170" y="30" width="90" height="46"/><rect x="320" y="30" width="130" height="46"/></g>
<circle cx="115" cy="53" r="9" fill="#fff" stroke="#000" stroke-width="0.8"/>
<g fill="none" stroke-width="1.1">
<path d="M30 53 H104" stroke="#404040" marker-end="url(#fla404040)"/>
<path d="M124 53 H168" stroke="#404040" marker-end="url(#fla404040)"/>
<path d="M260 53 H318" stroke="#000" stroke-width="1.4" marker-end="url(#fla000)"/>
<path d="M450 53 H540" stroke="#1689BA" marker-end="url(#fla1689BA)"/>
<path d="M495 53 V110 H115 V64" stroke="#1689BA" marker-end="url(#fla1689BA)"/>
</g>
<circle cx="495" cy="53" r="2.4" fill="#1689BA"/>
<g text-anchor="middle" fill="#000">
<text x="215" y="50" class="it lb">C(s)</text><text x="215" y="66">Controller</text>
<text x="385" y="45" class="it lb">H(s)</text><text x="385" y="60">Transfer system</text><text x="385" y="73">and specimen</text>
<text x="60" y="45" class="it lb">u(t)</text><text x="102" y="42">+</text><text x="106" y="80">−</text>
<text x="289" y="45" class="it lb">v(t)</text><text x="525" y="45" class="it lb">y(t)</text>
</g></svg>
<figcaption><b>Figure 1.</b> Outer controller loop with a prescribed reference <i>u</i>(<i>t</i>), used to identify the plant <i>H</i>(<i>s</i>) in the initial and damaged states.</figcaption></figure>''')
P("Figure 2 shows the experimental setup, in which the specimen is a steel column representing the physical "
  "substructure. Its base is anchored to a concrete block "
  "with four Hilti anchors, and its top is connected to the actuator. An MTS hydraulic actuator with a capacity of "
  "10 kip imposes the lateral displacement at the top of the column. The internal LVDT of the actuator measures this "
  "displacement, which serves as the feedback signal of the outer controller loop. A Speedgoat real-time target runs "
  "the outer controller and sends the command to the actuator at 2048 Hz.")
RAW('<figure id="fig_setup"><img src="figures/fig_setup.jpg" alt="Steel column specimen anchored to a concrete block and loaded laterally by an MTS actuator" style="width:60%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 2.</b> Experimental setup: steel column specimen anchored to a concrete block and loaded laterally by a hydraulic actuator.</figcaption></figure>')
H2("2.2", "Effect of degradation on stability", "s22")
P("The plant $H(s)$ was experimentally identified before and after the anchorage damage, and the two identified plants are denoted "
  "$H_0$ and $H_d$. In each state, band-limited white noise up to 80 Hz was applied through the loop of Figure 1 with "
  "the same PID controller $C(s)$. A parametric model was then fitted to the transfer function from the command $v(t)$ "
  "to the measured displacement $y(t)$. After the anchorage was damaged, the lateral stiffness of the specimen at the actuator "
  "control point dropped by 25%.")
P("With the same controller $C(s)$ acting on both states, the open-loop transfer function is $L_0=CH_0$ in the initial "
  "state and $L_d=CH_d$ in the damaged state. The chordal distance between $L(j\\omega)$ and the critical point $-1$ is")
E("chi", r"\chi(\omega)=\frac{|1+L(j\omega)|}{\sqrt{2\big(1+|L(j\omega)|^{2}\big)}},",
  "χ(ω)=(|1+L(jω)|)/√(2(1+|L(jω)|^2)),")
P("and its minimum over frequency is the NCF margin, presented by {citet:vinnicombe} as the generalized stability margin. Figure 3 compares the experimentally "
  "identified frequency responses of the two states and their chordal distances.")
RAW('<figure id="fig_ol"><img src="figures/fig_open_loop.png" alt="Open-loop magnitude, phase and chordal distance for the initial and damaged systems" style="width:70%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 3.</b> Experimentally identified open-loop frequency response of the outer controller loop and its chordal distance for the initial and damaged systems. Markers show the measured points, lines show the fitted models, blue dots show the NCF margins, and the dotted line shows the 0.4 guideline.</figcaption></figure>')
P("The 25% loss of lateral stiffness raised the loop gain by a factor of about 2.4. However, the "
  "phase of the loop changed only slightly, as Figure 3 shows. The loss of stiffness therefore mainly amplifies the loop "
  "gain rather than adding phase lag. Consequently, the NCF margin fell from 0.59 at 35 Hz in the initial state to "
  "0.34 at 39 Hz in the damaged state, below the 0.4 guideline. These trends agree with the gain-amplification "
  "mechanism and the guideline proposed by {citet:gomaa}, so the mechanism also appears in a physical experiment.")
H2("2.3", "Problem statement", "s23")
P("These results expose a dilemma for a fixed outer controller, which must be tuned before the experiment begins. "
  "A controller tuned for the initial state becomes too aggressive once the specimen degrades, as Section 2.2 "
  "showed. Conversely, a controller tuned for the damaged state can remain stable but compromises tracking performance "
  "in the initial state. The specimen state is also highly uncertain during the experiment, so the appropriate tuning cannot "
  "be chosen in advance. The stability of the outer controller loop must therefore be quantified online based on the "
  "observed measurements. Updating the controller accordingly is then required so the experiment is completed safely and "
  "successfully. Section 3 presents a framework that meets both requirements by combining an online stability "
  "indicator with an adaptive controller.")

H1("3", "Online NCF stability indicator framework for adaptive control", "sec3")
RAW('<p class="lead">' + inline(
    "To maintain stability as the physical plant degrades, this section develops an online NCF OSI framework and its "
    "numerical calibration. The framework combines an online stability estimator with an adaptive controller that "
    "scales the outer controller output by an adaptive factor $\\lambda$. Using the reference $u(t)$ and measured "
    "actuator displacement $y(t)$, the estimator evaluates the NCF margin in real time, and the adaptive controller "
    "adjusts $\\lambda$ to keep this margin near a predefined target while preserving tracking performance. Section "
    "3.1 presents the architecture and estimator branches, and Section 3.2 presents the numerical calibration.") + '</p>')

H2("3.1", "Framework Architecture", "s1")
P("Figure 4 shows the hybrid simulation loop with the NCF OSI framework applied. The numerical substructure computes "
  "the desired displacement $d(t)$ from the ground acceleration and measured force $f_m(t)$, and a phase-lead "
  "compensator maps $d(t)$ to the reference $u(t)$ to compensate for transfer-system lag. The outer controller $C(s)$ "
  "acts on the tracking error $u(t)-y(t)$, where $y(t)$ is the measured actuator displacement. Its output is scaled by "
  "the adaptive factor $\\lambda\\in(0,1]$ to form the command $v(t)$ sent to the plant $H(s)$. The plant combines the "
  "transfer system, including control–structure interaction {citep:dyke}, and the specimen. Feeding back $f_m(t)$ "
  "closes the numerical substructure loop, while feeding back $y(t)$ closes the outer controller loop.")
P("The NCF OSI block operates alongside the outer controller loop without altering its signals. At each update, it "
  "collects $u(t)$ and $y(t)$ over a moving window to estimate the loop NCF margin. Comparing this estimate with a "
  "predefined target margin updates $\\lambda$, lowering $\\lambda$ when the margin drops to restore stability and "
  "letting $\\lambda$ recover toward one when the margin is sufficient.")
RAW('''<figure id="fig1"><svg role="img" aria-labelledby="f1t f1d" viewBox="0 0 602 200" data-units="px">
<title id="f1t">Hybrid simulation loop with the NCF OSI framework setup</title>
<desc id="f1d">The numerical substructure computes the desired displacement d, which the phase-lead compensator turns into the reference u. The tracking error u minus d_m enters the controller C(s). The adaptive factor lambda scales its output to give the command v applied to the transfer system and specimen H(s), whose output is y. The measured displacement d_m returns to the summing junction. The measured force f_m returns to the numerical substructure. The NCF OSI collects the reference u and the measured displacement d_m and updates lambda.</desc>
<defs><marker id="f1a000" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#000"/></marker><marker id="f1a1689BA" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#1689BA"/></marker><marker id="f1a278A42" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#278A42"/></marker><marker id="f1a404040" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#404040"/></marker><marker id="f1aA518AD" markerWidth="7" markerHeight="7" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#A518AD"/></marker></defs>
<g fill="#CCCCCC" stroke="#000" stroke-width="0.8">
<rect x="4" y="89" width="82" height="52"/><rect x="110" y="89" width="78" height="52"/><rect x="270" y="89" width="58" height="52"/>
<rect x="352" y="89" width="58" height="52"/><rect x="442" y="89" width="94" height="52"/>
<rect x="440" y="6" width="96" height="34" fill="#BEDCC6"/>
</g>
<circle cx="238" cy="115" r="8" fill="#fff" stroke="#000" stroke-width="0.8"/>
<g fill="none" stroke-width="1">
<path d="M86 115 H108" stroke="#404040" marker-end="url(#f1a404040)"/>
<path d="M188 115 H228" stroke="#404040" marker-end="url(#f1a404040)"/>
<path d="M246 115 H268" stroke="#404040" marker-end="url(#f1a404040)"/>
<path d="M328 115 H350" stroke="#404040" marker-end="url(#f1a404040)"/>
<path d="M410 115 H440" stroke="#000" stroke-width="1.3" marker-end="url(#f1a000)"/>
<path d="M536 111 H600" stroke="#1689BA" marker-end="url(#f1a1689BA)"/>
<path d="M556 111 V168 H238 V125" stroke="#1689BA" marker-end="url(#f1a1689BA)"/>
<path d="M536 124 H574 V190 H45 V143" stroke="#A518AD" marker-end="url(#f1aA518AD)"/>
<path d="M216 115 V23 H438" stroke="#278A42" marker-end="url(#f1a278A42)"/>
<path d="M556 111 V23 H538" stroke="#278A42" marker-end="url(#f1a278A42)"/>
<path d="M470 40 V62 H381 V86.5" stroke="#278A42"/><circle cx="381" cy="89" r="2.5" fill="#fff" stroke="#278A42" stroke-width="1.2"/>
</g>
<circle cx="556" cy="111" r="2.2" fill="#1689BA"/><circle cx="216" cy="115" r="2.2" fill="#278A42"/>
<g text-anchor="middle" fill="#000">
<text x="45" y="112">Numerical</text><text x="45" y="125">substructure</text>
<text x="149" y="112">Phase-lead</text><text x="149" y="125">compensator</text>
<text x="299" y="112" class="it">C(s)</text><text x="299" y="125">Controller</text>
<text x="381" y="106" class="it">λ</text><text x="381" y="119">Adaptive</text><text x="381" y="131">factor</text>
<text x="489" y="106" class="it">H(s)</text><text x="489" y="119">Transfer system</text><text x="489" y="131">and specimen</text>
<text x="488" y="27">NCF OSI</text>
</g>
<g fill="currentColor">
<text x="98" y="108" text-anchor="middle" class="it">d(t)</text>
<text x="200" y="108" text-anchor="middle" class="it">u(t)</text>
<text x="225" y="104" text-anchor="middle">+</text><text x="229" y="137" text-anchor="middle">−</text>
<text x="426" y="108" text-anchor="middle" class="it" font-weight="700">v(t)</text>
<text x="589" y="104" text-anchor="middle" class="it">y(t)</text>
<text x="394" y="163" text-anchor="middle" class="it">d<tspan dy="3" font-size="9">m</tspan></text>
<text x="300" y="185" text-anchor="middle" class="it">f<tspan dy="3" font-size="9">m</tspan></text>
</g>
<text x="426" y="57" text-anchor="middle" fill="#278A42" class="sm">update</text>
</svg>
<figcaption><b>Figure 4.</b> Hybrid simulation loop with the NCF OSI framework setup.</figcaption></figure>''')
P('The plant in Figure 4 is represented by the transfer function $H(s)=Y(s)/V(s)$ from command $v(t)$ to measured '
  'displacement $y(t)$. The open-loop transfer function $L(s,\\lambda)$ and closed-loop transfer function '
  '$T(s,\\lambda)$ of the outer controller loop are')
E("L", r"L(s,\lambda)=\lambda\,C(s)\,H(s),", "L(s,λ)=λ C(s) H(s)")
E("T", r"T(s,\lambda)=\frac{Y(s)}{U(s)}=\frac{L(s,\lambda)}{1+L(s,\lambda)},",
  "T(s,λ)=(Y(s))/(U(s))=(L(s,λ))/(1+L(s,λ))")
P('where $U(s)$, $Y(s)$ and $V(s)$ are the Laplace transforms of $u(t)$, $y(t)$ and $v(t)$, respectively. Following '
  '{citet:glover}, the NCF stability margin of the loop $L$ under unity feedback is')
E("bncf", r"b_{\mathrm{NCF}}(L)=\inf_{\omega}\chi(\omega).",
  "b_(\"NCF\") (L)=\"inf\"┬ω  χ(ω).")
P('As the specimen degrades during hybrid simulation, both $L(j\\omega)$ and $b_{\\mathrm{NCF}}(L)$ evolve. Applying '
  '{eq:bncf} directly requires identifying $L(j\\omega)$ accurately at every frequency, which online measurements '
  'rarely support because excitation is band-limited and noisy. The NCF OSI therefore fuses three complementary '
  'branches at each frequency. Direct identification $b_{\\mathrm{id}}$ estimates $L$ from $u(t)$ and $y(t)$ where '
  'excitation is strong. Output-power inference $b_{\\mathrm{pow}}$ detects gain amplification at weakly excited '
  'frequencies, and the initial-state prior $b_0$ provides a fallback when neither branch has sufficient evidence. '
  'The following subsections develop these branches and the adaptive controller in turn.')

H2("3.1.1", "Direct identification branch, " + inline("$b_{\\mathrm{id}}$"), "s2")
P('At each update $n$, separated by the interval $\\Delta t$, a moving window of duration $T_w$ collects $N=f_sT_w$ '
  'samples of the reference $u(t)$ and measured displacement $y(t)$ at sampling frequency $f_s$. Using a moving window '
  'keeps the spectral estimates local in time as the specimen evolves. With sample index $r=0,\\dots,N-1$ within each '
  'window, the Hann-windowed discrete Fourier transforms $U_n(\\omega_m)$ and $Y_n(\\omega_m)$ are')
E("dftu", r"U_n(\omega_m)=\sum_{r=0}^{N-1}w[r]\,u_n[r]\,e^{-j2\pi mr/N},",
  "U_n (ω_m)=∑_(r=0)^(N−1)▒〖w[r] u_n [r] e^(−j2πmr/N)〗,")
E("dfty", r"Y_n(\omega_m)=\sum_{r=0}^{N-1}w[r]\,y_n[r]\,e^{-j2\pi mr/N},",
  "Y_n (ω_m)=∑_(r=0)^(N−1)▒〖w[r] y_n [r] e^(−j2πmr/N)〗,")
P('where $u_n[r]$ and $y_n[r]$ are the samples of window $n$, and $\\omega_m=2\\pi mf_s/N$ is the angular frequency of '
  'bin $m$. The samples of each window are weighted by the Hann window $w[r]$ presented by {citet:blackman},')
E("hann", r"w[r]=\frac{1}{2}\left[1-\cos\!\left(\frac{2\pi r}{N-1}\right)\right].",
  "w[r]=1/2 [1−cos((2πr)/(N−1))].")
P('Following {citet:welch}, each window provides raw estimates of the autospectra $p_{uu,n}$ and $p_{yy,n}$ and the '
  'cross spectrum $p_{yu,n}$,')
E("puu", r"p_{uu,n}(\omega_m)=|U_n(\omega_m)|^{2},", "p_(uu,n) (ω_m)=|U_n (ω_m)|^2,")
E("pyy", r"p_{yy,n}(\omega_m)=|Y_n(\omega_m)|^{2},", "p_(yy,n) (ω_m)=|Y_n (ω_m)|^2,")
E("pyu", r"p_{yu,n}(\omega_m)=Y_n(\omega_m)\,U_n^{*}(\omega_m),", "p_(yu,n) (ω_m)=Y_n (ω_m) U_n^* (ω_m),")
P('where $*$ denotes the complex conjugate, and the subscript $n$ marks the raw estimate of window $n$. Because the '
  'specimen degrades during the experiment, recent windows should carry more weight than earlier ones. The raw spectra '
  'are therefore smoothed with the geometric moving average proposed by {citet:roberts}, initialized by the first '
  'complete window. At each subsequent update, $\\eta_s$ weights the new spectrum and $1-\\eta_s$ weights the previous '
  'average to produce the averaged spectra $\\bar{p}_{uu,n}$, $\\bar{p}_{yy,n}$ and $\\bar{p}_{yu,n}$,')
E("ewuu", r"\bar{p}_{uu,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{uu,n-1}(\omega_m)+\eta_s\,p_{uu,n}(\omega_m),",
  "p̄_(uu,n) (ω_m)=(1−η_s) p̄_(uu,n−1) (ω_m)+η_s p_(uu,n) (ω_m),")
E("ewyy", r"\bar{p}_{yy,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{yy,n-1}(\omega_m)+\eta_s\,p_{yy,n}(\omega_m),",
  "p̄_(yy,n) (ω_m)=(1−η_s) p̄_(yy,n−1) (ω_m)+η_s p_(yy,n) (ω_m),")
E("ewyu", r"\bar{p}_{yu,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{yu,n-1}(\omega_m)+\eta_s\,p_{yu,n}(\omega_m).",
  "p̄_(yu,n) (ω_m)=(1−η_s) p̄_(yu,n−1) (ω_m)+η_s p_(yu,n) (ω_m).")
P('This smoothing reduces scatter between updates while following specimen degradation. The NCF OSI is evaluated over '
  '$\\Omega$, the set of frequencies considered in the analysis.')

P("From the averaged spectra, the $H_1$ estimator {citep:bendat} gives the closed-loop frequency response $\\hat{T}_n$ "
  "and magnitude-squared coherence $\\gamma_n^2$,")
E("that", r"\hat{T}_n(j\omega)=\frac{\bar{p}_{yu,n}(\omega)}{\bar{p}_{uu,n}(\omega)},",
  "T̂_n (jω)=(p̄_(yu,n) (ω))/(p̄_(uu,n) (ω)),")
E("coh", r"\gamma_n^{2}(\omega)=\frac{|\bar{p}_{yu,n}(\omega)|^{2}}{\bar{p}_{uu,n}(\omega)\,\bar{p}_{yy,n}(\omega)}.",
  "γ_n^2 (ω)=(|p̄_(yu,n) (ω)|^2)/(p̄_(uu,n) (ω) p̄_(yy,n) (ω)).")
P("Inverting {eq:T} yields the identified open-loop transfer function $\\hat{L}_n$,")
E("lhat", r"\hat{L}_n(j\omega)=\frac{\hat{T}_n(j\omega)}{1-\hat{T}_n(j\omega)}.",
  "L̂_n (jω)=(T̂_n (jω))/(1−T̂_n (jω)).")
P("To reject single-bin outliers, $\\hat{L}_n$ is smoothed with a three-point running median across each frequency and "
  "its two neighbours, as proposed by {citet:dimatteo}, giving the smoothed loop $\\hat{L}_{\\mathrm{s},n}$,")
E("lmed", r"\hat{L}_{\mathrm{s},n}(j\omega_m)=\underset{i\in\{m-1,\,m,\,m+1\}}{\operatorname{median}}\;\hat{L}_n(j\omega_i).",
  "L̂_(\"s\",n) (jω_m)=\"median\"┬(i∈{m−1,m,m+1})  L̂_n (jω_i).")
P("Substituting $\\hat{L}_{\\mathrm{s},n}$ into {eq:bncf} then gives the direct-identification margin $b_{\\mathrm{id},n}$,")
E("bid", r"b_{\mathrm{id},n}=b_{\mathrm{NCF}}\big(\hat{L}_{\mathrm{s},n}\big).",
  "b_(\"id\",n)=b_(\"NCF\") (L̂_(\"s\",n)).")
P("However, direct identification is unreliable at frequencies where the reference $u(t)$ carries little energy, because "
  "the measured response remains close to sensor noise. Each frequency bin therefore receives an identification weight "
  "$w_{\\mathrm{id},n}\\in[0,1]$ built from three factors. The first is reference activity $A_n$, which checks that the "
  "window root mean square $\\operatorname{RMS}(u_n)$ exceeds the noise level,")
E("act", r"A_n=\begin{cases}1, & \operatorname{RMS}(u_n)>\eta_A\,\sigma_u,\\ 0, & \text{otherwise},\end{cases}",
  "A_n={■(1,&\"RMS\"(u_n)>η_A σ_u,@0,&\"otherwise\",)┤")
P("where $\\operatorname{RMS}(u_n)$ is the root mean square of the reference samples in window $n$, $\\sigma_u$ is the "
  "standard deviation of the reference noise measured in a quiet record, and $\\eta_A$ is the activity threshold factor. "
  "The second factor is the excitation level $\\ell_n$, which reduces the weight of bins with small reference power "
  "relative to the other bins. The reference power in each bin is first normalized by its maximum over $\\Omega$ to "
  "obtain the normalized reference power $\\ell_{\\mathrm{raw},n}$,")
E("prel", r"\ell_{\mathrm{raw},n}(\omega)=\frac{\bar{p}_{uu,n}(\omega)}{\max_{\nu\in\Omega}\bar{p}_{uu,n}(\nu)}.",
  "ℓ_(\"raw\",n) (ω)=(p̄_(uu,n) (ω))/(\"max\"┬(ν∈Ω)  p̄_(uu,n) (ν)).")
P("This normalized reference power then sets $\\ell_n$ through the excitation-level threshold $\\ell_{\\mathrm{th}}$, "
  "expressed as a fraction of the peak reference power,")
E("lev", r"\ell_n(\omega)=\frac{\ell_{\mathrm{raw},n}(\omega)}{\ell_{\mathrm{raw},n}(\omega)+\ell_{\mathrm{th}}},",
  "ℓ_n (ω)=(ℓ_(\"raw\",n) (ω))/(ℓ_(\"raw\",n) (ω)+ℓ_(\"th\") ),")
P("which varies smoothly between zero and one. This ratio is close to one when $\\ell_{\\mathrm{raw},n}$ is well "
  "above $\\ell_{\\mathrm{th}}$, close to zero well below it, and $0.5$ at $\\ell_{\\mathrm{raw},n}=\\ell_{\\mathrm{th}}$. "
  "Because the excitation level is normalized relative to the peak bin, $A_n$ is still needed to reject a reference "
  "that is weak at all frequencies. The third factor is the coherence $\\gamma_n^{2}$ from {eq:coh}, which multiplies "
  "$A_n$ and $\\ell_n$ to form the identification weight,")
E("conf", r"w_{\mathrm{id},n}(\omega)=A_n\,\gamma_n^{2}(\omega)\,\ell_n(\omega).",
  "w_(\"id\",n) (ω)=A_n γ_n^2 (ω) ℓ_n (ω).")
P("This weight sets the share of direct identification in the per-frequency fusion in Section 3.1.3.")

H2("3.1.2", "Output-power inference branch", "s3")
P("At frequencies where the reference carries little energy, the identification weight $w_{\\mathrm{id},n}$ falls toward "
  "zero, so direct identification cannot reliably detect a loss of stability margin there. Yet the outer controller loop "
  "still shapes all signals passing through it, including sensor noise, causing the measured output power to grow as the "
  "margin drops. {citet:wu} used the growth of measured power error to detect the positive-feedback mode of a virtual "
  "synchronous generator. Inspired by this idea, the output-power inference branch employed in this study treats growth in "
  "the measured output power as evidence of a reduced stability margin. To quantify this growth, the averaged output power "
  "at each frequency is compared with its reference from the initial state:")
E("qobs", r"q_{\mathrm{obs},n}(\omega)=\frac{\bar{p}_{yy,n}(\omega)}{p_{yy,0}(\omega)},",
  "q_(\"obs\",n) (ω)=(p̄_(yy,n) (ω))/(p_(yy,0) (ω)),")
P("where $q_{\\mathrm{obs},n}$ is the observed power ratio at window $n$, which measures the change in output power at each frequency "
  "relative to the initial state. The averaged autospectrum of $y$ is $\\bar{p}_{yy,n}$ from {eq:ewyy}, and "
  "$p_{yy,0}$ is the reference autospectrum of $y$ recorded in the initial state.")
P("Because the output power of a single window fluctuates strongly, computing $p_{yy,0}$ from one window could bias every "
  "subsequent comparison. To reduce this fluctuation and reject outliers, $p_{yy,0}$ is obtained as the median of the "
  "raw autospectra from the first three non-overlapping windows of the experiment, recorded with $\\lambda=1$:")
E("pyyref", r"p_{yy,0}(\omega)=\operatorname{med}\{p_{yy,n_1}(\omega),\,p_{yy,n_2}(\omega),\,p_{yy,n_3}(\omega)\},",
  "p_(yy,0) (ω)=\"med\"{p_(yy,n_1) (ω),p_(yy,n_2) (ω),p_(yy,n_3) (ω)},")
P("where $n_1$, $n_2$ and $n_3$ are the corresponding updates, and the median discards one unusually loud or quiet window.")
P("According to the experimental verification presented in "
  "Section 2.2, the change due to specimen degradation can be represented by an amplification $g$ of the open-loop gain. "
  "Consequently, a candidate loop $\\lambda_n g L_0$ with amplification $g$ predicts the power ratio relative to the "
  "initial state")
E("qmod", r"q_{\mathrm{model},n}(\omega,g)=\left|\frac{1+L_0(j\omega)}{1+\lambda_n g\,L_0(j\omega)}\right|^{2},",
  "q_(\"model\",n) (ω,g)=〖|(1+L_0 (jω))/(1+λ_n g L_0 (jω))|〗^2,")
P("where $q_{\\mathrm{model},n}$ is the predicted power ratio, and $L_0(j\\omega)=C(j\\omega)H_0(j\\omega)$ is the loop of "
  "the prior identification of the initial state. The amplification is then selected as the value "
  "that minimizes the logarithmic difference between the observed and predicted ratios:")
E("gfit", r"\hat{g}_n(\omega)=\underset{g}{\operatorname{arg\,min}}\;\left|\log q_{\mathrm{obs},n}(\omega)-\log q_{\mathrm{model},n}(\omega,g)\right|.",
  "ĝ_n (ω)=\"arg min\"┬g  |log q_(\"obs\",n) (ω)−log q_(\"model\",n) (ω,g)|.")
P("At weakly excited frequencies, random sensor-noise fluctuations in the output power can cause $\\hat{g}_n(\\omega)$ to indicate amplification even when the plant has not degraded. Because degradation raises the loop gain across frequencies, genuine amplification is accompanied by an increase in the identified loop $\\hat{L}_n$ at the excited frequencies of the same window. Comparing $\\hat{L}_n$ against the scaled prior loop $\\lambda_n L_0$ ensures that changes in the adaptive factor $\\lambda_n$ are not mistaken for degradation. The resulting loop-increase factor $\\rho_n$ is obtained as the real scale that best fits $\\lambda_n L_0$ to $\\hat{L}_n$ in the weighted least-squares sense:")
E("rhols", r"\rho_n=\underset{\rho\in\mathbb{R}}{\operatorname{arg\,min}}\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,\big|\hat{L}_n(j\omega)-\rho\,\lambda_n L_0(j\omega)\big|^{2}.",
  "ρ_n=\"arg min\"┬(ρ∈ℝ) ∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) |L̂_n (jω)−ρ λ_n L_0 (jω)|^2〗.")
P("Weighting by $w_{\\mathrm{id},n}^{2}$ from {eq:conf} lets well-identified frequencies dominate the fit, which uses the unsmoothed identified loop $\\hat{L}_n$ from {eq:lhat}. Minimizing with respect to $\\rho$ yields the closed-form solution")
E("rho", r"\rho_n=\frac{\operatorname{Re}\{\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,\lambda_n L_0^{*}(j\omega)\,\hat{L}_n(j\omega)\}}{\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,|\lambda_n L_0(j\omega)|^{2}}.",
  "ρ_n=(Re{∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) λ_n L_0^* (jω) L̂_n (jω)〗})/(∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) |λ_n L_0 (jω)|^2〗).")
P("When the specimen is unchanged, $\\rho_n\\approx1$, whereas degradation raises $\\hat{L}_n$ at the excited frequencies and drives $\\rho_n$ above one. The confirmation $c_n$ maps this increase linearly into the trust placed in the output-power amplification, clipped between a lower bound $\\epsilon$ and one:")
E("confirm", r"c_n=\frac{\rho_n-1}{\rho_{\mathrm{th}}-1},\qquad c_n\in[\epsilon,\,1].",
  "c_n=(ρ_n−1)/(ρ_(\"th\")−1),  c_n∈[ε,1].")
P("Here, $c_n$ reaches one when $\\rho_n$ meets the threshold $\\rho_{\\mathrm{th}}$, while the lower bound $\\epsilon=0.1$ retains partial sensitivity to amplification from unmodeled dynamics or higher-mode effects that do not appear at excited frequencies. Because $\\rho_n$ is a scalar at each update, the same confirmation applies at all frequencies.")
P("To prevent unconfirmed noise fluctuations from lowering the margin, $c_n$ blends the inferred amplification $\\hat{g}_n$ with one, which represents the unchanged scaled prior loop $\\lambda_n L_0$. Weighting $\\hat{g}_n$ by $c_n$ and one by $1-c_n$ gives the accepted amplification:")
E("gaccept", r"\tilde{g}_n(\omega)=(1-c_n)+c_n\,\hat{g}_n(\omega).",
  "g̃_n (ω)=(1−c_n )+c_n ĝ_n (ω).")
P("With full confirmation ($c_n=1$), $\\tilde{g}_n=\\hat{g}_n$, whereas for an unchanged specimen ($c_n=\\epsilon=0.1$), a false reading of $\\hat{g}_n=2$ is reduced to $\\tilde{g}_n=1.1$.")
P("To reduce update-to-update scatter from $q_{\\mathrm{obs},n}$ while tracking degradation, $\\tilde{g}_n$ is averaged recursively on a logarithmic scale, similar to the spectra in Equations ({n:ewuu})–({n:ewyu}) and consistent with {eq:gfit}:")
E("gmem", r"\log\hat{g}_{\mathrm{s},n}(\omega)=(1-\eta_g)\log\hat{g}_{\mathrm{s},n-1}(\omega)+\eta_g\log\tilde{g}_n(\omega).",
  "log ĝ_(\"s\",n) (ω)=(1−η_g) log ĝ_(\"s\",n−1) (ω)+η_g log g̃_n (ω).")
P("Here, the newest accepted amplification is weighted by $\\eta_g$ and the remembered value by $1-\\eta_g$, so $\\hat{g}_{\\mathrm{s},n}$ holds a detected amplification while the specimen remains degraded.")
P("Under nonlinear hysteresis, however, the specimen can regain stiffness near its initial position, which {eq:gmem} cannot detect on its own. Without releasing the remembered amplification, both the margin estimate and the adaptive factor would stay unnecessarily low. To maximize tracking performance, a recovery update replaces {eq:gmem} whenever the median of $q_{\\mathrm{obs},n}(\\omega)$ over $\\Omega$ falls below one:")
E("gdecay", r"\log\hat{g}_{\mathrm{s},n}(\omega)=r_g\,\log\hat{g}_{\mathrm{s},n-1}(\omega).",
  "log ĝ_(\"s\",n) (ω)=r_g log ĝ_(\"s\",n−1) (ω).")
P("With $0<r_g<1$, the recovery factor gradually pulls $\\hat{g}_{\\mathrm{s},n}$ toward one until the median ratio returns to one and {eq:gmem} resumes. The measured output power thus governs how far the remembered amplification is released.")
P("The smoothed amplification then scales the prior loop, and {eq:bncf} gives the margin of the output-power branch:")
E("bres", r"b_{\mathrm{pow},n}=b_{\mathrm{NCF}}\big(\lambda_n\hat{g}_{\mathrm{s},n}L_0\big).",
  "b_(\"pow\",n)=b_(\"NCF\") (λ_n ĝ_(\"s\",n) L_0).")
P("For an unchanged specimen, $\\hat{g}_{\\mathrm{s},n}$ remains near one and $b_{\\mathrm{pow},n}$ stays close to the prior margin. A confirmed amplification instead lowers $b_{\\mathrm{pow},n}$ at the affected frequencies, including those that direct identification cannot detect.")
P("In the fusion of Section 3.1.3, direct identification takes the share $w_{\\mathrm{id},n}$, and the output-power branch receives the remaining share $1-w_{\\mathrm{id},n}$ in proportion to the confirmation $c_n$:")
E("w", r"w_{\mathrm{pow},n}=(1-w_{\mathrm{id},n})\,c_n.",
  "w_(\"pow\",n)=(1−w_(\"id\",n) ) c_n.")
P("A confirmed amplification thus dominates frequencies that direct identification cannot detect, whereas an unconfirmed one receives only the small weight $\\epsilon(1-w_{\\mathrm{id},n})$. The remaining share goes to the third branch, the prior identification of the initial state.")

H2("3.1.3", "Per-frequency fusion and reported indicator", "s4")
P("Direct identification relies on command excitation, and output-power inference relies on a confirmed loop increase. Where neither holds, the prior identification of the initial state supplies a default margin by applying {eq:bncf} to the initial loop scaled by the current adaptive factor:")
E("b0", r"b_{0,n}=b_{\mathrm{NCF}}\big(\lambda_nL_0\big).",
  "b_(0,n)=b_(\"NCF\") (λ_n L_0).")
P("Because $L_0$ is identified before the experiment, $b_{0,n}$ is always available, though it assumes an unchanged specimen and therefore serves as a fallback estimate.")
P("Before taking the infimum in {eq:bncf}, each branch evaluates the chordal distance of {eq:chi} for its own transfer function estimate at every bin. The fusion combines the resulting margins $b_{\\mathrm{id},n}(\\omega)$, $b_{\\mathrm{pow},n}(\\omega)$ and $b_{0,n}(\\omega)$ according to the evidence observed at each bin. Direct identification takes $w_{\\mathrm{id},n}$, output-power inference takes $w_{\\mathrm{pow},n}$ from {eq:w}, and the prior receives the remaining share:")
E("w0", r"w_{0,n}=(1-w_{\mathrm{id},n})(1-c_n).",
  "w_(0,n)=(1−w_(\"id\",n) )(1−c_n ).")
P("Because these three weights sum to one at every bin, the fused margin $\\beta_n(\\omega)$ is their weighted average:")
E("beta", r"\beta_n(\omega)=w_{\mathrm{id},n}\,b_{\mathrm{id},n}(\omega)+w_{\mathrm{pow},n}\,b_{\mathrm{pow},n}(\omega)+w_{0,n}\,b_{0,n}(\omega).",
  "β_n (ω)=w_(\"id\",n) b_(\"id\",n) (ω)+w_(\"pow\",n) b_(\"pow\",n) (ω)+w_(0,n) b_(0,n) (ω)")
P("As evidence varies at a bin, {eq:beta} shifts smoothly among the three branches. At a well-excited bin with high coherence, $w_{\\mathrm{id},n}\\approx 1$ and the fused margin follows direct identification. At an unexcited bin ($w_{\\mathrm{id},n}\\approx 0$), it follows output-power inference when $\\rho_n\\ge\\rho_{\\mathrm{th}}$ ($c_n=1$), and otherwise relies mainly on the prior ($c_n=\\epsilon$).")
P("The final margin is then taken as the infimum of the fused margin over $\\Omega$, as in {eq:bncf}:")
E("bosi", r"b_{\mathrm{OSI},n}=\min_{\omega\in\Omega}\beta_n(\omega).",
  "b_(\"OSI\",n)=\"min\"┬(ω∈Ω)  β_n (ω).")
P("The NCF OSI margin $b_{\\mathrm{OSI},n}$ is the only quantity that the adaptive controller of Section 3.1.4 receives from the estimator. Figure 5 summarizes one complete update, from the measured signals to this margin and the adaptive factor that it sets.")

H2("3.1.4", "Adaptive controller update", "s5")
P("As shown in Section 2.2, specimen degradation mainly amplifies the loop gain, which scaling the outer controller output by $\\lambda<1$ directly offsets in {eq:L}. Full gain cancellation (such as $\\lambda=1/g$) is unnecessary, however, because reducing $\\lambda$ beyond what is needed to regain the target margin weakens the corrective action and compromises tracking performance. The adaptive controller therefore adjusts $\\lambda$ based on the margin error at update $n$:")
E("lerr", r"e_n=b_{\mathrm{OSI},n}-b_{\mathrm{tar}}.",
  "e_n=b_(\"OSI\",n)−b_(\"tar\").")
P("Here $b_{\\mathrm{tar}}$ is the target NCF margin set by the guideline of {citet:gomaa}. A negative error calls for reducing $\\lambda$ to restore stability, whereas a positive error allows $\\lambda$ to recover toward one and improve tracking performance.")
P("Reducing $\\lambda$ too slowly leaves the loop exposed to instability, whereas recovering $\\lambda$ too quickly can drive the loop back toward instability before the margin estimate settles. The adaptive controller therefore updates $\\lambda$ at different rates depending on the sign of $e_n$:")
E("lam", r"\lambda_{n+1}=\begin{cases}\lambda_n\exp(\kappa_{\mathrm{red}}e_n),&e_n<0,\\\lambda_n\exp(\kappa_{\mathrm{rec}}e_n),&e_n\ge0,\end{cases}\qquad\lambda_{n+1}\in[\lambda_{\mathrm{min}},1].",
  "λ_(n+1)={■(λ_n exp(κ_\"red\" e_n),&e_n<0,@λ_n exp(κ_\"rec\" e_n),&e_n≥0,)┤  λ_(n+1)∈[λ_\"min\",1].")
P("Here $\\kappa_{\\mathrm{red}}$ and $\\kappa_{\\mathrm{rec}}$ are the reduction and recovery gains. The update continues until the margin reaches $b_{\\mathrm{tar}}$ or $\\lambda$ hits its bounds, between the minimum factor $\\lambda_{\\mathrm{min}}$ and one (full controller output).")
P("The updated factor $\\lambda_{n+1}$ scales the controller output during the next update interval and also affects {eq:qmod}, {eq:rho}, {eq:bres} and {eq:b0}. Consequently, the next margin estimate already accounts for this adaptive controller update.")

RAW('''<figure id="fig2"><svg role="img" aria-labelledby="f2t f2d" viewBox="0 0 1000 575">
<title id="f2t">Structure of one estimator update</title>
<desc id="f2d">Windowed displacements u and y feed a windowed FFT that forms the averaged autospectra and cross spectrum. These spectra feed the direct identification and output-power branches. A third branch is the initial-state prior. The adaptive factor lambda, shown in green, feeds the output-power and initial-state prior branches. The three margins are fused per frequency bin with the weights w_id, w_pow and w_0, and the minimum of the fused margin over the analysis band gives b_OSI, which updates the adaptive factor lambda.</desc>
<defs>
<marker id="a2" markerWidth="8" markerHeight="8" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#000"/></marker>
<marker id="a2l" markerWidth="8" markerHeight="8" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#2A9A48"/></marker>
<marker id="a2y" markerWidth="8" markerHeight="8" refX="9" refY="5" viewBox="0 0 10 10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="#007CA8"/></marker>
</defs>
<g fill="none" stroke="#000" stroke-width="1.5">
<rect x="40" y="175" width="190" height="110" rx="10"/>
<rect x="340" y="30" width="270" height="110" rx="10"/>
<rect x="340" y="175" width="270" height="110" rx="10"/>
<rect x="340" y="320" width="270" height="110" rx="10"/>
<rect x="700" y="175" width="180" height="110" rx="10"/>
<rect x="700" y="320" width="180" height="110" rx="10"/>

<path d="M2 211.7 H38" marker-end="url(#a2)"/>
<path d="M230 230 H280 V85 H338" marker-end="url(#a2)"/>
<path d="M280 211.7 H338" marker-end="url(#a2)"/>
<path d="M610 85 H655 V202.5 H698" marker-end="url(#a2)"/>
<path d="M610 230 H698" marker-end="url(#a2)"/>
<path d="M610 375 H655 V257.5 H698" marker-end="url(#a2)"/>
<path d="M790 285 V318" marker-end="url(#a2)"/>
<path d="M880 375 H992" marker-end="url(#a2)"/>

</g>
<path d="M2 248.3 H38" fill="none" stroke="#007CA8" stroke-width="1.5" marker-end="url(#a2y)"/>
<g fill="none" stroke="#2A9A48" stroke-width="1.8">
<rect x="340" y="465" width="270" height="100" rx="10" fill="#EAF7EE"/>
<path d="M940 375 V515 H612" marker-end="url(#a2l)"/>
<path d="M340 515 H310 V248.3"/>
<path d="M310 248.3 H338" marker-end="url(#a2l)"/>
<path d="M310 375 H338" marker-end="url(#a2l)"/>
</g>
<circle cx="280" cy="211.7" r="3.5" fill="#000"/><circle cx="940" cy="375" r="3.5" fill="#000"/>
<circle cx="310" cy="375" r="3" fill="#2A9A48"/>
<g text-anchor="middle" dominant-baseline="central" style="fill:#000">
<text x="14" y="197" class="it" style="font-size:22px">u</text>
<text x="14" y="234" class="it" style="font-size:22px;fill:#007CA8">y</text>
<text x="135" y="203" style="font-size:20px">Windowed FFT</text>
<text x="135" y="231" style="font-size:19px"><tspan class="it">p̄</tspan><tspan style="font-size:13px" dy="5">uu</tspan><tspan dy="-5">, </tspan><tspan class="it">p̄</tspan><tspan style="font-size:13px" dy="5">yy</tspan><tspan dy="-5">, </tspan><tspan class="it">p̄</tspan><tspan style="font-size:13px" dy="5">yu</tspan></text>
<text x="135" y="259" style="font-size:15px;fill:#6b6b6b">Equations ({n:dftu})–({n:ewyu})</text>
<text x="475" y="58" style="font-size:20px">Direct identification</text>
<text x="475" y="86" style="font-size:19px"><tspan class="it">L̂</tspan><tspan style="font-size:13px" dy="5">s</tspan><tspan dy="-5">, </tspan><tspan class="it">w</tspan><tspan style="font-size:13px" dy="5">id</tspan><tspan dy="-5"> → </tspan><tspan class="it">b</tspan><tspan style="font-size:13px" dy="5">id</tspan><tspan dy="-5">(ω)</tspan></text>
<text x="475" y="114" style="font-size:15px;fill:#6b6b6b">Equations ({n:that})–({n:conf})</text>
<text x="475" y="203" style="font-size:20px">Output-power inference</text>
<text x="475" y="231" style="font-size:19px"><tspan class="it">q</tspan><tspan style="font-size:13px" dy="5">obs</tspan><tspan dy="-5">, </tspan><tspan class="it">ĝ</tspan><tspan style="font-size:13px" dy="5">s</tspan><tspan dy="-5"> → </tspan><tspan class="it">b</tspan><tspan style="font-size:13px" dy="5">pow</tspan><tspan dy="-5">(ω)</tspan></text>
<text x="475" y="259" style="font-size:15px;fill:#6b6b6b">Equations ({n:qobs})–({n:w})</text>
<text x="475" y="348" style="font-size:20px">Initial-state prior</text>
<text x="475" y="376" style="font-size:19px"><tspan class="it">L</tspan><tspan style="font-size:13px" dy="5">0</tspan><tspan dy="-5"> → </tspan><tspan class="it">b</tspan><tspan style="font-size:13px" dy="5">0</tspan><tspan dy="-5">(ω)</tspan></text>
<text x="475" y="404" style="font-size:15px;fill:#6b6b6b">Equation ({n:b0})</text>
<text x="790" y="203" style="font-size:20px">Per-bin fusion</text>
<text x="790" y="231" style="font-size:19px" class="it">β(ω)</text>
<text x="790" y="259" style="font-size:15px;fill:#6b6b6b">Equations ({n:w0})–({n:beta})</text>
<text x="790" y="348" style="font-size:20px">Minimum over Ω</text>
<text x="790" y="376" style="font-size:19px"><tspan class="it">b</tspan><tspan style="font-size:13px" dy="5">OSI</tspan></text>
<text x="790" y="404" style="font-size:15px;fill:#6b6b6b">Equation ({n:bosi})</text>
<text x="475" y="487" style="font-size:20px">Adaptive factor</text>
<text x="475" y="515" class="it" style="font-size:19px">λ</text>
<text x="475" y="543" style="font-size:15px;fill:#6b6b6b">Equations ({n:lerr})–({n:lam})</text>
<text x="634" y="70" class="it" style="font-size:18px">w<tspan style="font-size:12px;font-style:normal" dy="5">id</tspan></text>
<text x="640" y="215" class="it" style="font-size:18px">w<tspan style="font-size:12px;font-style:normal" dy="5">pow</tspan></text>
<text x="634" y="360" class="it" style="font-size:18px">w<tspan style="font-size:12px;font-style:normal" dy="5">0</tspan></text>
<text x="960" y="358" class="it" style="font-size:18px">b<tspan style="font-size:12px;font-style:normal" dy="5">OSI</tspan></text>

</g></svg>
<figcaption><b>Figure 5.</b> Flowchart of one NCF OSI update. Direct identification and output-power inference use the spectra of <i>u</i> and <i>y</i>, and their margins are fused bin by bin with the margin of the initial-state prior. The minimum of the fused margin over frequency, <i>b</i><sub>OSI</sub>, updates the adaptive factor <i>λ</i>.</figcaption></figure>''')


T1 = [
    ("$f_s$", "2048 Hz", "Sampling frequency"),
    ("$\\Delta t$", "0.125 s", "Update interval"),
    ("$T_w$", "0.5 s", "Window duration"),
    ("$\\eta_s$", "0.39", "Weight of the new spectrum (time constant 0.25 s), Equations ({n:ewuu})–({n:ewyu})"),
    ("$\\eta_A$", "4.54", "Activity threshold relative to reference noise, {eq:act}"),
    ("$\\ell_{\\mathrm{th}}$", "$10^{-3}$", "Excitation-level threshold, {eq:lev}"),
    ("$\\epsilon$", "0.1", "Lower bound of the confirmation, Equation ({n:confirm})"),
    ("$\\rho_{\\mathrm{th}}$", "1.5", "Confirmation threshold, Equation ({n:confirm})"),
    ("$\\eta_g$", "0.12", "Weight of the newest accepted amplification (time constant 1.0 s), {eq:gmem}"),
    ("$r_g$", "0.73", "Recovery factor per update (time constant 0.4 s), {eq:gdecay}"),
    ("$b_{\\mathrm{tar}}$", "0.40", "Target NCF margin, Equation ({n:lerr})"),
    ("$\\kappa_{\\mathrm{red}}$", "0.625", "Reduction gain of $\\lambda$, Equation ({n:lam})"),
    ("$\\kappa_{\\mathrm{rec}}$", "0.20", "Recovery gain of $\\lambda$, Equation ({n:lam})"),
    ("$\\lambda_{\\mathrm{min}}$", "0.20", "Smallest permitted adaptive factor, Equation ({n:lam})"),
]


H2("3.2", "Calibration", "s32")
P("To calibrate the NCF OSI framework developed in Section 3.1, numerical cases with known stability margins are used. Each case compares the estimated margin $b_{\\mathrm{OSI}}$ with the true margin $b_{\\mathrm{NCF}}$ as the specimen degrades and recovers.")
P("The true margin is computed from the initial and damaged plants $H_0$ and $H_d$ identified experimentally in Section 2.2. Both plants receive the same command $v(t)$, and their outputs $y_0(t)$ and $y_d(t)$ are blended through a damage index $\\delta(t)\\in[0,1]$,")
E("mix", r"y(t)=\big[1-\delta(t)\big]\,y_0(t)+\delta(t)\,y_d(t),", "y(t)=[1−δ(t)] y_0 (t)+δ(t) y_d (t),")
P("where $\\delta=0$ and $\\delta=1$ recover the initial and damaged states, respectively. At update $n$, holding $\\delta$ at $\\delta_n$ yields the equivalent plant $(1-\\delta_n)H_0+\\delta_nH_d$. Together with the scaled controller $\\lambda_nC(s)$, this plant defines the open-loop transfer function $L_n(s)$ and true margin $b_{\\mathrm{NCF},n}$,")
E("calmargin", r"\begin{array}{l}L_n(s)=\lambda_n C(s)\big[(1-\delta_n)H_0(s)+\delta_nH_d(s)\big],\\ b_{\mathrm{NCF},n}=b_{\mathrm{NCF}}(L_n).\end{array}",
  "L_n (s)=λ_n C(s)[(1−δ_n)H_0 (s)+δ_n H_d (s)],  b_(\"NCF\",n)=b_(\"NCF\") (L_n).")
P("Calibration uses two categories of cases. Fixed-controller cases ($\\lambda=1$) evaluate estimation accuracy, whereas active-controller cases update $\\lambda$ from $b_{\\mathrm{OSI}}$ to test whether the controller holds $b_{\\mathrm{NCF}}$ near $b_{\\mathrm{tar}}$ while preserving tracking performance. Table 1 lists the calibrated parameters adopted for the NCF OSI framework.")
RAW('<figure class="table" id="tab1"><figcaption><b>Table 1.</b> Parameters of the NCF OSI and the adaptive controller.</figcaption><table>'
    + "<thead>" + trow(["Symbol", "Value", "Description"], "th") + "</thead><tbody>"
    + "".join(trow(r) for r in T1) + "</tbody></table></figure>")
P("Table 2 lists the eight 120 s calibration cases, pairing two damage histories with two excitation bands for fixed and active $\\lambda$. Under sudden damage, $\\delta$ steps from zero to one at 40 s and returns to zero at 80 s. Under gradual damage, $\\delta$ ramps linearly from zero to one between 20 and 50 s and back to zero between 70 and 100 s. In both histories, the return to $\\delta=0$ emulates stiffness recovery and tests whether the recovery update releases the remembered amplification.")
P("Every case applies a band-limited white-noise reference $u(t)$ with an RMS of 0.15 mm and adds displacement sensor noise with a standard deviation of 0.05 mm. Matching fixed and active cases share the same reference and noise records. Wideband excitation (up to 80 Hz) covers the 35–39 Hz range where the minimum margin occurs in Section 2.2, testing direct identification there. Narrowband excitation (up to 10 Hz) leaves those frequencies unexcited, testing output-power inference from sensor noise.")
RAW('<figure class="table" id="tab_cases"><figcaption><b>Table 2.</b> Calibration cases.</figcaption>'
    '<table>'
    + "<thead>" + trow(["Case", "Damage history", "Excitation", "Adaptive factor"], "th") + "</thead><tbody>"
    + "".join(trow(r) for r in [
        ("1", "Sudden", "Wideband, up to 80 Hz", "Fixed, $\\lambda=1$"),
        ("2", "Gradual", "Wideband, up to 80 Hz", "Fixed, $\\lambda=1$"),
        ("3", "Sudden", "Narrowband, up to 10 Hz", "Fixed, $\\lambda=1$"),
        ("4", "Gradual", "Narrowband, up to 10 Hz", "Fixed, $\\lambda=1$"),
        ("5", "Sudden", "Wideband, up to 80 Hz", "Active"),
        ("6", "Gradual", "Wideband, up to 80 Hz", "Active"),
        ("7", "Sudden", "Narrowband, up to 10 Hz", "Active"),
        ("8", "Gradual", "Narrowband, up to 10 Hz", "Active"),
    ]) + "</tbody></table></figure>")
P("Two metrics summarize each case after the first 5 s over the $N$ evaluated updates. The mean estimation error $e$ measures how closely $b_{\\mathrm{OSI}}$ tracks $b_{\\mathrm{NCF}}$,")
E("err", r"e=\frac{1}{N}\sum_{n}\big|b_{\mathrm{OSI},n}-b_{\mathrm{NCF},n}\big|.",
  "e=1/N ∑_n |b_(\"OSI\",n)−b_(\"NCF\",n) |.")
P("The unsafe time $U$ is the percentage of updates with $b_{\\mathrm{NCF},n}<b_{\\mathrm{tar}}$,")
E("unsafe", r"U=100\,\frac{N_u}{N},", "U=100 N_u/N,")
P("where $N_u$ is the number of unsafe updates. The parameters in Table 1 minimize the calibration cost")
E("cost", r"J=\bar{e}+\bar{U}/1000,", "J=ē+Ū/1000,")
P("where $\\bar{e}$ is the mean of $e$ across all eight cases and $\\bar{U}$ is the mean of $U$ across the active cases 5–8 (cases 1–4 are excluded because their unsafe time does not depend on the parameters). The factor 1000 weights 1% of unsafe time equally with an estimation error of 0.001.")
P("Figure 6 plots the displacements, damage index and stability margins for the fixed-controller cases 1–4. In each column, the first subplot compares command $v(t)$ and measured displacement $y(t)$, the second shows $\\delta$, and the third compares $b_{\\mathrm{OSI}}$, $b_{\\mathrm{NCF}}$ and $b_{\\mathrm{tar}}$. With $\\lambda=1$, $b_{\\mathrm{NCF}}$ drops from 0.59 to 0.34 during damage, staying below $b_{\\mathrm{tar}}$ for 40.0 s under sudden damage and 33.9 s under gradual damage. In the wideband cases 1 and 2, $b_{\\mathrm{OSI}}$ closely tracks both the drop and recovery of $b_{\\mathrm{NCF}}$ because direct identification captures the excited 35–39 Hz range, with small scatter from short noisy windows. In the narrowband cases 3 and 4, the 35–39 Hz range is unexcited, so the initial-state prior matches $b_{\\mathrm{NCF}}$ before damage. Once damage occurs, output-power inference takes over from sensor noise, tracking the margin drop with larger scatter.")
RAW('<figure id="fig_cal_fixed"><img src="figures/fig_calibration_fixed.png" alt="Calibration cases 1 to 4 with the adaptive factor fixed" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 6.</b> Calibration cases 1–4 with the adaptive factor fixed at one.</figcaption></figure>')
P("Figure 7 plots the corresponding signals for the active-controller cases 5–8, adding $\\lambda$ on the right axis of the third subplot. In the wideband cases 5 and 6, $\\lambda$ stays near one before damage and drops to about 0.8 during damage, holding $b_{\\mathrm{NCF}}$ close to $b_{\\mathrm{tar}}$. In the narrowband cases 7 and 8, the noisier margin estimate causes $\\lambda$ to fluctuate between about 0.6 and 0.9. Because the recovery gain $\\kappa_{\\mathrm{rec}}$ is smaller than the reduction gain $\\kappa_{\\mathrm{red}}$, downward steps outweigh equal upward steps, making the controller more conservative and keeping $b_{\\mathrm{NCF}}$ mostly above $b_{\\mathrm{tar}}$. Under sudden onset (cases 5 and 7), $b_{\\mathrm{NCF}}$ dips briefly to 0.34 before $\\lambda$ responds. Overall, unsafe time drops from 40.0 s to 11.0 s in case 5 and 5.0 s in case 7, and from 33.9 s to 4.8 s in case 6 and 3.0 s in case 8. These results show that the adaptive controller keeps the true margin near or above the target across both excitation bands and damage histories.")
RAW('<figure id="fig_cal_adapt"><img src="figures/fig_calibration_adaptive.png" alt="Calibration cases 5 to 8 with the adaptive factor active" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 7.</b> Calibration cases 5–8 with the adaptive factor active.</figcaption></figure>')

H1("4", "Experimental verification", "sec4")
P("Section 3.2 confirmed numerically that the proposed framework keeps the true stability margin near or above the target. To verify this behavior physically, two hybrid simulation tests are conducted using the steel column setup of Section 2.1 as the physical substructure. The first test holds the adaptive factor $\\lambda$ at one to serve as a baseline, showing how specimen degradation affects stability under the initial fixed tuning. The second test applies the same ground motion with the adaptive outer controller active to verify that updating $\\lambda$ keeps the experiment stable through the full earthquake record with good tracking. Section 4.1 presents the reference structure, substructuring and implementation procedure, Sections 4.2 and 4.3 report the two tests, and Section 4.4 compares the adaptive response with a nonlinear reference model.")

H2("4.1", "Reference structure and substructuring", "s41")
P("The reference structure used in this study is shown in Figure 8. It is a three-story, three-bay steel moment frame with 3 m bays divided into a numerical substructure (black) and a physical substructure (blue). The physical substructure represents the bottom 1 m of the right exterior first-story column, while the remaining structure stays in the numerical substructure. At the interface, the numerical substructure computes the desired displacement $d$ and receives the measured force $f_m$, while a single hydraulic actuator imposes $d$ on the specimen and returns the measured displacement $y$.")
P("The reference structure is represented by a linear frame model. Each floor has one lateral displacement degree of freedom ($x_1$, $x_2$ and $x_3$ in Figure 8), carrying floor masses of 20, 20 and 18 t. The model also includes the rotational degrees of freedom of all frame joints ($\\theta_1$–$\\theta_{12}$ in Figure 8). Its stiffness is formed using Euler–Bernoulli beam-column elements, rigid beam-to-column connections and rotational springs at all column bases representing the anchorage rotational stiffness. Together, the mass and stiffness matrices define Rayleigh damping with a 3% damping ratio in the first two modes. Removing the physical column yields the numerical substructure, which is driven by the measured force $f_m$ and ground acceleration $a_g$.")
P("Because the frame model retains the rotational degrees of freedom of all joints and considers the rotational stiffness of the column supports, exact symmetric double curvature with a mid-height inflection point does not hold. Since the single actuator imposes only lateral displacement and applies no moment at the specimen top, the substructuring is designed so that the first mode, being the dominant mode, results in zero moment at the interface. This is achieved by adjusting the story height of the numerical substructure. As a result, the story height is selected to be 2.1 m, placing the zero-moment point of the right exterior first-story column directly at the 1 m specimen height. This partitioning aligns the single-actuator boundary condition with the complete frame without requiring rotational actuation. With this geometry, the reference structure has natural periods of 0.485, 0.134 and 0.065 s.")
RAW('<figure id="fig_hs_sub"><img src="figures/fig_hs_substructuring.svg" alt="Three-story frame divided into the numerical substructure and the physical substructure, with a render of the experimental setup" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 8.</b> Reference structure and its division into numerical and physical models. The black lines form the numerical substructure. The blue line in the dashed box marks the specimen, which forms the physical substructure. The drawing on the right is a three-dimensional model of the actual experimental setup.</figcaption></figure>')

P("Both tests apply the north–south component of the 1940 El Centro ground motion analyzed by {citet:neumann}, slowed by a time scale factor of 10. All test plots report experiment time measured from the start of this ground acceleration. At each step, the desired displacement $d(t)$ is passed directly as the reference $u(t)$ to the PID outer controller $C(s)$ of Section 3.1. The NCF OSI runs online in both tests with a predefined target margin of $b_{\\mathrm{tar}}=0.4$, while $\\lambda$ is held at one in Test 1 and updated continuously in Test 2.")

H2("4.2", "Test 1: Using the fixed outer controller", "s43")
P("This test applies the ground motion with the adaptive factor $\\lambda$ held at one. As the specimen response increases, the concrete around the anchors is expected to crack and reduce the rotational stiffness at the base of the specimen. As shown in Section 2.2, this loss of stiffness lowers the NCF margin below the target margin of 0.4. The margin estimated by the NCF OSI is therefore expected to fall during the test, leading to growing oscillations in the specimen response.")
P("The displacements and this margin estimate are plotted in Figure 9 against time from the start of the earthquake. The top subplot compares the desired displacement $d$ computed by the numerical substructure (black dashed line) with the measured displacement $y$ (blue line). Until about 4.3 s, $y$ follows $d$ closely, with both displacements well below 1 mm. During this interval, the margin estimate in the bottom subplot (red dash-dot line) fluctuates around 0.6, above the target margin of 0.4. However, from about 4.3 s, an oscillation grows in $d$. Shortly after the oscillation begins, the margin estimate falls sharply, crossing the target margin (gray dashed line) at about 4.39 s. It reaches about 0.06 at 4.47 s, when $y$ peaks at about 1.5 mm. This peak matches the displacement at which the specimen stiffness begins to degrade in Test 2, as shown by the hysteresis in Figure 12. After this peak, the test was stopped manually at about 4.7 s, so the experiment could not be completed with the initial tuning.")
RAW('<figure id="fig_hs_unstable"><img src="figures/fig_hs_unstable.png" alt="Hybrid simulation with the fixed outer controller" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 9.</b> Hybrid simulation with the fixed outer controller. Desired displacement <i>d</i> and measured displacement <i>y</i> in the top subplot, and margin estimated by the NCF OSI, adaptive factor <i>λ</i> and target margin in the bottom subplot.</figcaption></figure>')

H2("4.3", "Test 2: Using the adaptive outer controller", "s44")
P("This test applies the same ground motion to a new identical specimen with the adaptive outer controller active. The specimen is again expected to degrade as the concrete around the anchors cracks. When the NCF OSI estimates a margin below the target, the adaptive controller should reduce $\\lambda$ to restore the margin and raise $\\lambda$ again when the margin recovers.")
P("To check these expectations, the displacements are plotted in Figure 10 with $\\lambda$ and the margin estimated by the NCF OSI. During the experiment, $\\lambda$ varies between 0.24 and 1.0 in reaction to the margin estimate. Its sharp reductions follow drops of the margin estimate below the target margin, such as the drop near 87 s. After such a reduction, $\\lambda$ rises again while the margin estimate stays above the target margin, as the specimen regains some stiffness. For example, $\\lambda$ rises from about 0.3 to 0.85 between about 100 s and 128 s. Finally, as the response dies out near 300 s, $\\lambda$ rises to about 0.92. Throughout these changes of $\\lambda$, the desired displacement reaches 12.2 mm without any growing oscillation. The adaptive outer controller therefore keeps the test stable while the specimen stiffness changes, so the experiment was completed.")
RAW('<figure id="fig_hs_completed"><img src="figures/fig_hs_completed.png" alt="Hybrid simulation with the adaptive outer controller active" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 10.</b> Hybrid simulation with the adaptive outer controller. Desired displacement <i>d</i> and measured displacement <i>y</i> in the top subplot, and margin estimated by the NCF OSI, adaptive factor <i>λ</i> and target margin in the bottom subplot.</figcaption></figure>')
P("To examine the margin drop near 87 s in detail, Figure 11 plots a zoomed view of Figure 10 from 85 s to 92 s. Between 85 s and 86.7 s, $\\lambda$ stays near 0.8 and $y$ tracks $d$ closely. However, near 86.2 s, $y$ reaches about −3.7 mm, entering the softened region beyond ±1.5 mm in the hysteresis of Figure 12, where the tangent stiffness drops. Because of this lower tangent stiffness, the margin estimate falls to 0.27 near 87 s, and the adaptive controller steps $\\lambda$ down toward 0.3 to restore the margin above 0.4. This reduction in $\\lambda$ shows the tradeoff required for stability. After $\\lambda$ drops, $y$ lags $d$ and reaches a smaller peak near 90.6 s, trading tracking accuracy to prevent growing oscillations.")
RAW('<figure id="fig_hs_completed_zoom"><img src="figures/fig_hs_completed_zoom.png" alt="Zoomed view of Figure 10 from 85 s to 92 s" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 11.</b> Zoomed view of Figure 10 from 85 s to 92 s around the margin drop near 87 s. Desired displacement <i>d</i> and measured displacement <i>y</i> in the top subplot, and margin estimated by the NCF OSI, adaptive factor <i>λ</i> and target margin in the bottom subplot.</figcaption></figure>')
P("Figure 12 shows the measured force $f_m$ against the measured displacement $y$ of the specimen in this test. The specimen stiffness is about 3.4 kN/mm for displacements within ±1 mm and softens beyond ±1.5 mm, decreasing to about 1.4 kN/mm. This decrease in stiffness significantly changes the dynamics of the outer controller loop during the test. However, the specimen regains some stiffness when it returns near its initial position. This stiffness recovery shows the importance of the recovery update in {eq:gdecay}, which releases the remembered amplification so that $\\lambda$ can rise again.")
RAW('<figure id="fig_hs_hyst"><img src="figures/fig_hs_hysteresis.png" alt="Force-displacement response of the specimen" style="width:50%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 12.</b> Measured force <i>f</i><sub>m</sub> against the measured displacement <i>y</i> of the specimen in the hybrid simulation with the adaptive outer controller.</figcaption></figure>')

H2("4.4", "Comparison with the reference structure", "s45")
P("To provide a reference response that accounts for the nonlinear behavior of the anchorage, a numerical model of the specimen is needed. The model treats the steel column as elastic and represents the anchorage by a nonlinear rotational spring at the column base. This spring follows the Bouc–Wen model introduced by {citet:bouc} and extended by {citet:wen}. Its restoring force is")
E("bwforce", r"F_{\mathrm{BW}}=k_b\left[\rho x_b+(1-\rho)z\right],",
  'F_("BW")=k_b [ρx_b+(1−ρ)z],')
P("and the hysteretic variable $z$ evolves as")
E("bwstate", r"\dot z=\dot x_b-\beta_b|\dot x_b|z|z|^{n-1}-\gamma_b\dot x_b|z|^{n},",
  'ż=ẋ_b−β_b |ẋ_b|z|z|^(n−1)−γ_b ẋ_b |z|^n,')
P("where $x_b$ is the displacement at the control point due to the base rotation, $k_b$ is the initial stiffness of the spring, and $\\rho$ is the ratio of the post-yield to the initial stiffness. The parameters $\\beta_b$ and $\\gamma_b$ determine the shape of the hysteresis loop, and $n$ controls the sharpness of the transition between the initial and post-yield stiffness.")
P("Because the spring acts in series with the elastic column, $x_b$ is obtained by subtracting the elastic deflection of the column from the measured displacement $y$,")
E("bwseries", r"x_b=y-\frac{h_s^{3}}{3EI}F_{\mathrm{BW}},",
  'x_b=y−h_s^3/(3EI) F_("BW"),')
P("where $h_s$ is the specimen height and $EI$ is its flexural rigidity. The measured force also includes the inertia and damping forces of the specimen, so the model force is")
E("bwtotal", r"\hat f_m=m_s\ddot y+c_s\dot y+F_{\mathrm{BW}},",
  'f̂_m=m_s ÿ+c_s ẏ+F_("BW"),')
P("where $m_s$ is the equivalent specimen mass and $c_s$ is the damping coefficient.")
P("The mass $m_s$ is taken from an earlier identification of the specimen, and $h_s$ and $EI$ follow from the column section and material. The Bouc–Wen parameters and the damping coefficient $c_s$ are fitted to the measured force–displacement loops of the adaptive test in Figure 12. The fit minimizes the squared difference between $\\hat f_m$ and $f_m$ at every point of these loops, with $y$ and $f_m$ low-pass filtered at 10 Hz. The stiffness loss in these loops is represented by the softening of the Bouc–Wen spring, so energy-dependent strength and stiffness degradation is not included. Table 3 lists the calibrated parameters.")
RAW('<figure class="table" id="tab_bw_parameters"><figcaption><b>Table 3.</b> Calibrated specimen model.</figcaption><table>'
    + '<thead>' + trow(['Parameter', 'Value', 'Unit', 'Description'], 'th') + '</thead><tbody>'
    + ''.join(trow(r) for r in [
        ('$k_b$', '5.01', 'MN/m', 'Initial spring stiffness'),
        ('$\\rho$', '0.232', '—', 'Ratio of post-yield to initial stiffness'),
        ('$\\beta_b$', '0.0113', 'm⁻¹', 'Hysteresis shape'),
        ('$\\gamma_b$', '1.13 × 10³', 'm⁻¹', 'Hysteresis shape'),
        ('$n$', '1', '—', 'Sharpness of the transition'),
        ('$m_s$', '34.8', 'kg', 'Equivalent specimen mass'),
        ('$c_s$', '36.0', 'kN·s/m', 'Damping coefficient'),
    ]) + '</tbody></table></figure>')
P("Figure 13 compares the modeled and measured hysteresis by plotting the measured force $f_m$ (purple solid line) and the model force $\\hat f_m$ (dashed green line) against $y$. The model reproduces the softening in the measured loops, with an RMS force error of 0.27 kN and $R^2=0.99$. Integrated along the loops, the two forces give the same dissipated energy of 223 J. The calibrated model can therefore represent the specimen in the reference structure, with the parameters in Table 3 kept fixed.")
RAW('<figure id="fig_boucwen_fit"><img src="figures/fig_boucwen_fit.png" alt="Measured and modeled specimen hysteresis" style="width:50%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 13.</b> Bouc–Wen fit to the measured hysteresis of the specimen in the adaptive test. Filtered measured force <i>f</i><sub>m</sub> and model force <i>f̂</i><sub>m</sub> against the measured displacement <i>y</i>.</figcaption></figure>')
P("In the reference structure, the Bouc–Wen spring replaces the rotational spring at the base of the specimen column, with the base moment $M_b=h_s F_{\\mathrm{BW}}$ and the base rotation $\\theta_b=x_b/h_s$. The identified mass and damping act at the actuator control point, and the other members and base springs remain as in Section 4.1. The complete frame is driven by the same ground motion, and its floor displacements are compared with those from the hybrid simulation.")
P("The comparison uses the nine evaluation criteria of the benchmark problem presented by {citet:silva}. The first three criteria assess actuator tracking. The tracking time delay $J_1$ is the time shift that maximizes the cross-correlation between the desired displacement $d$ and the measured displacement $y$, and a positive value means that $y$ lags $d$. The normalized RMS tracking error is")
E("jrms", r"J_2=100\,\frac{\|y-d\|_2}{\|d\|_2},",
  'J_2=100 (‖y−d‖_2)/(‖d‖_2),')
P("and the peak tracking error is")
E("jpeak", r"J_3=100\,\frac{\max|y-d|}{\max|d|}.",
  'J_3=100 ("max" |y−d|)/("max" |d|).')
P("The remaining criteria compare the floor responses with the reference. In the benchmark problem, the first-floor criteria use the measured displacement at the interface. Here the interface lies near mid-height of the first-story column, so the measured displacement is not a floor displacement and the numerical-substructure response is used for all three floors. For floor $i=1,2,3$, the normalized RMS displacement error is")
E("jfrms", r"J_{i+3}=100\,\frac{\|x_{i,n}-x_{i,r}\|_2}{\|x_{i,r}\|_2},",
  'J_(i+3)=100 (‖x_(i,n)−x_(i,r)‖_2)/(‖x_(i,r)‖_2),')
P("and the peak displacement error is")
E("jfpeak", r"J_{i+6}=100\,\frac{\max|x_{i,n}-x_{i,r}|}{\max|x_{i,r}|},",
  'J_(i+6)=100 ("max" |x_(i,n)−x_(i,r)|)/("max" |x_(i,r)|),')
P("where $x_{i,n}$ and $x_{i,r}$ are the numerical-substructure and reference displacements of floor $i$. Table 4 lists all nine criteria.")
RAW('<figure class="table" id="tab_comparison_metrics"><figcaption><b>Table 4.</b> Evaluation criteria of the hybrid simulation with the adaptive outer controller.</figcaption><table>'
    + '<thead>' + trow(['Criterion', 'Description', 'Value', 'Unit'], 'th') + '</thead><tbody>'
    + ''.join(trow(r) for r in [
        ('$J_1$', 'Tracking time delay', '93.3', 'ms'),
        ('$J_2$', 'Normalized RMS tracking error', '47.3', '%'),
        ('$J_3$', 'Peak tracking error', '76.8', '%'),
        ('$J_4$', 'Normalized RMS displacement error, floor 1', '14.1', '%'),
        ('$J_5$', 'Normalized RMS displacement error, floor 2', '14.0', '%'),
        ('$J_6$', 'Normalized RMS displacement error, floor 3', '14.1', '%'),
        ('$J_7$', 'Peak displacement error, floor 1', '12.3', '%'),
        ('$J_8$', 'Peak displacement error, floor 2', '10.3', '%'),
        ('$J_9$', 'Peak displacement error, floor 3', '9.97', '%'),
    ]) + '</tbody></table></figure>')
P("In Table 4, the actuator tracking criteria ($J_1$–$J_3$) reflect the temporary tracking lag and peak attenuation introduced when the adaptive controller lowers $\\lambda$ to preserve stability during specimen softening, as seen in Figure 11. Figure 14 compares the floor displacements of the hybrid simulation (solid blue line) with those of the reference structure (dashed green line). The three subplots show the first, second and third floors. Despite the local actuator tracking compromise, the hybrid simulation follows the reference response over the whole record. The normalized RMS errors are about 14% at all three floors, and the peak errors range from 10% to 12%. The hybrid simulation completed with the adaptive outer controller therefore agrees with a reference structure that includes the measured nonlinear behavior of the specimen.")
RAW('<figure id="fig_hs_reference"><img src="figures/fig_hs_reference_boucwen.png" alt="Floor displacements of the hybrid simulation and the reference structure" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 14.</b> Floor displacements of the hybrid simulation with the adaptive outer controller and of the reference structure.</figcaption></figure>')

H1("5", "Conclusions", "sec5")
P("This study verified degradation-induced gain amplification in the outer controller loop and implemented an online NCF OSI framework for adaptive control in physical experiments. Previous virtual hybrid simulations showed that specimen stiffness loss amplifies the open-loop gain and lowers loop robustness. This mechanism was experimentally verified in this study by identifying the plant formed by the transfer system and steel column before and after anchorage damage. Under an unchanged outer controller, a 25% stiffness loss multiplied the open-loop gain by about 2.4 with little phase change. This amplification lowered the NCF margin from 0.59 to 0.34, below the 0.4 guideline, confirming the need for online stability monitoring and controller adaptation.")
P("To meet this need, the NCF OSI framework was experimentally implemented in this study for adaptive control in hybrid simulation. The framework estimates the stability margin online from the reference and measured actuator displacements without an online stiffness estimate. Using this margin estimate, the adaptive controller continuously updates $\\lambda$ to scale the outer controller output and drive the margin toward the target. In the hybrid simulation with the fixed outer controller, growing oscillations developed in the desired displacement as the specimen degraded, requiring manual termination. With the adaptive outer controller, $\\lambda$ decreased during softening and recovered as the specimen regained stiffness, allowing the experiment to complete the earthquake record safely. After $\\lambda$ decreased, the measured displacement temporarily lagged the desired displacement and reached smaller peaks. At the frame level, however, the hybrid simulation followed the calibrated nonlinear reference model with normalized RMS displacement errors of about 14%. The completed experiment thus shows that online NCF stability monitoring and continuous adaptation can keep hybrid simulations of degrading specimens stable.")
P("Finally, these tests used a single actuator and an earthquake record slowed by a time scale factor of 10. Future work can therefore extend this framework to other degrading specimens, multi-actuator setups and earthquake records at their original time scale.")

H1("", "Appendix A. Assumptions and limitations", "appA")
P("The estimator and its calibration rely on the following assumptions, and each one limits how the reported indicator should be interpreted.")
RAW('<ol class="assumptions">' + "".join(f"<li>{inline(t)}</li>" for t in [
    "Direct identification assumes that the output disturbance is uncorrelated with the reference $u$, as the $H_1$ estimator requires. Through the numerical substructure, however, the measured force $f_m$ returns part of this disturbance to $u$, which can bias $\\hat{T}_n$ even at high coherence.",
    "Output-power inference assumes that the disturbance spectrum stays as it was in the three windows that form the reference autospectrum $p_{yy,0}$. It also assumes that the loop in these windows is the initial loop $L_0$ with $\\lambda=1$. A change in disturbance intensity or in the command-driven response can therefore alter $q_{\\mathrm{obs}}$ without any change in stability.",
    "The amplification $g$ is real, so output-power inference captures changes in loop magnitude but not in loop phase.",
    "Frequencies outside $\\Omega$ are not evaluated, so $b_{\\mathrm{OSI}}$ can miss a smaller margin there.",
    "The calibration cases mix the outputs of the two identified linear plants, so they do not include nonlinear specimen behavior. The calibrated values can therefore require adjustment when the framework is applied to another specimen or laboratory.",
]) + "</ol>")

REFS = {  # key -> (in-text name, year, entry). Cite as {citet:key} "Name [n]" or {citep:key} "[n]". Numbered by first appearance.
    "bouc": ("Bouc", "1967", 'Bouc, R. (1967), “Forced vibrations of mechanical systems with hysteresis,” <i>Proceedings of the Fourth Conference on Nonlinear Oscillations</i>, Prague.'),
    "wen": ("Wen", "1976", 'Wen, Y.-K. (1976), “Method for random vibration of hysteretic systems,” <i>Journal of the Engineering Mechanics Division</i>, 102(EM2), 249–263. DOI: 10.1061/JMCEA3.0002106'),
    'hakuno1969': ('Hakuno et al.', '1969', 'Hakuno, M., Shidawara, M., and Hara, T. (1969), “Dynamic destructive test of a cantilever beam, controlled by an analog-computer,” <i>Proceedings of the Japan Society of Civil Engineers</i>, 171, 1–9. DOI: 10.2208/jscej1969.1969.171_1'),
    'takanashi1975': ('Takanashi et al.', '1975', 'Takanashi, K., Udagawa, K., Seki, M., Okada, T., and Tanaka, H. (1975), “Non-linear earthquake response analysis of structures by a computer-actuator on-line system: Part 1 Detail of the system,” <i>Transactions of the Architectural Institute of Japan</i>, 229, 77–83. DOI: 10.3130/aijsaxx.229.0_77'),
    'shing1983': ('Shing and Mahin', '1983', 'Shing, P. B., and Mahin, S. A. (1983), “Experimental error propagation in pseudodynamic testing,” Report UCB/EERC-83/12, Earthquake Engineering Research Center, University of California, Berkeley, CA.'),
    'shing1984': ('Shing and Mahin', '1984', 'Shing, P. B., and Mahin, S. A. (1984), “Pseudodynamic test method for seismic performance evaluation: Theory and implementation,” Report UCB/EERC-84/01, Earthquake Engineering Research Center, University of California, Berkeley, CA.'),
    'dermitzakis1985': ('Dermitzakis and Mahin', '1985', 'Dermitzakis, S. N., and Mahin, S. A. (1985), “Development of substructuring techniques for on-line computer controlled seismic performance testing,” Report UCB/EERC-85/04, Earthquake Engineering Research Center, University of California, Berkeley, CA.'),
    'nakashima1992': ('Nakashima et al.', '1992', 'Nakashima, M., Kato, H., and Takaoka, E. (1992), “Development of real-time pseudo dynamic testing,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 21(1), 79–92. DOI: 10.1002/eqe.4290210106'),
    'horiuchi1995': ('Horiuchi et al.', '1995', 'Horiuchi, T., Nakagawa, M., Sugano, M., and Konno, T. (1995), “Development of a real-time hybrid experimental system with actuator delay compensation (1st report, compensation method and application to experiments of single-degree-of-freedom systems),” <i>Transactions of the Japan Society of Mechanical Engineers, Series C</i>, 61(584), 1328–1336. DOI: 10.1299/kikaic.61.1328'),
    'carrion2007': ('Carrion and Spencer', '2007', 'Carrion, J. E., and Spencer, B. F., Jr. (2007), “Model-based strategies for real-time hybrid testing,” Newmark Structural Engineering Laboratory Report Series, No. NSEL-006, University of Illinois at Urbana-Champaign, Urbana, IL. http://hdl.handle.net/2142/3629'),
    'bartl2020': ('Bartl et al.', '2020', 'Bartl, A., Peiris, L. D. H., du Bois, J. L., Rixen, D. J., and Plummer, A. (2020), “Power-flow-based stabilization for adaptive feedforward filters in hybrid testing,” <i>Experimental Techniques</i>, 44(6), 837–848. DOI: 10.1007/s40799-020-00377-6'),
    'maghareh2020srcsys': ('Maghareh et al.', '2020', 'Maghareh, A., Dyke, S. J., and Silva, C. E. (2020), “A self-tuning robust control system for nonlinear real-time hybrid simulation,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 49(7), 695–715. DOI: 10.1002/eqe.3260'),
    'li2022asmc': ('Li et al.', '2022', 'Li, H., Maghareh, A., Condori Uribe, J. W., Montoya, H., Dyke, S. J., and Xu, Z. (2022), “An adaptive sliding mode control system and its application to real-time hybrid simulation,” <i>Structural Control and Health Monitoring</i>, 29(1), e2851. DOI: 10.1002/stc.2851'),
    'wallace2005stability': ('Wallace et al.', '2005', 'Wallace, M. I., Sieber, J., Neild, S. A., Wagg, D. J., and Krauskopf, B. (2005), “Stability analysis of real-time dynamic substructuring using delay differential equation models,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 34(15), 1817–1832. DOI: 10.1002/eqe.513'),
    'maghareh2014switch': ('Maghareh et al.', '2014', 'Maghareh, A., Dyke, S. J., Prakash, A., and Rhoads, J. F. (2014), “Establishing a stability switch criterion for effective implementation of real-time hybrid simulation,” <i>Smart Structures and Systems</i>, 14(6), 1221–1245. DOI: 10.12989/sss.2014.14.6.1221'),
    'maghareh2017psi': ('Maghareh et al.', '2017', 'Maghareh, A., Dyke, S., Rabieniaharatbar, S., and Prakash, A. (2017), “Predictive stability indicator: a novel approach to configuring a real-time hybrid simulation,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 46(1), 95–116. DOI: 10.1002/eqe.2775'),
    'gao2019stability': ('Gao and You', '2019', 'Gao, X. S., and You, S. (2019), “Dynamical stability analysis of MDOF real-time hybrid system,” <i>Mechanical Systems and Signal Processing</i>, 133, 106261. DOI: 10.1016/j.ymssp.2019.106261'),
    'huang2022': ('Huang et al.', '2022', 'Huang, L., Chen, C., Pu, Y., Wang, J., and Guo, T. (2022), “Stability analysis of real time hybrid simulation under coupled actuator delay and nonlinear behavior,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 51(10), 2357–2377. DOI: 10.1002/eqe.3667'),
    'tang2018': ('Tang et al.', '2018', 'Tang, Z., Dietz, M., and Li, Z. (2018), “Substructuring stability analysis in light of comprehensive transfer system dynamics,” <i>Bulletin of Earthquake Engineering</i>, 16(1), 129–154. DOI: 10.1007/s10518-017-0192-9'),
    'zhou2023': ('Zhou et al.', '2023', 'Zhou, H., Shao, X., Zhang, B., Tan, P., and Wang, T. (2023), “Relative stability analysis for robustness design of real-time hybrid simulation,” <i>Soil Dynamics and Earthquake Engineering</i>, 165, 107681. DOI: 10.1016/j.soildyn.2022.107681'),
    'guo2014fei': ('Guo et al.', '2014', 'Guo, T., Chen, C., Xu, W., and Sanchez, F. (2014), “A frequency response analysis approach for quantitative assessment of actuator tracking for real-time hybrid simulation,” <i>Smart Materials and Structures</i>, 23(4), 045042. DOI: 10.1088/0964-1726/23/4/045042'),
    'ahmadizadeh2009eei': ('Ahmadizadeh and Mosqueda', '2009', 'Ahmadizadeh, M., and Mosqueda, G. (2009), “Online energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation,” <i>Engineering Structures</i>, 31(9), 1987–1996. DOI: 10.1016/j.engstruct.2009.03.002'),
    'chae2013': ('Chae et al.', '2013', 'Chae, Y., Kazemibidokhti, K., and Ricles, J. M. (2013), “Adaptive time series compensator for delay compensation of servo-hydraulic actuator systems for real-time hybrid simulation,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 42(11), 1697–1715. DOI: 10.1002/eqe.2294'),
    'chen2015': ('Chen et al.', '2015', 'Chen, P.-C., Chang, C.-M., Spencer, B. F., Jr., and Tsai, K.-C. (2015), “Adaptive model-based tracking control for real-time hybrid simulation,” <i>Bulletin of Earthquake Engineering</i>, 13(6), 1633–1653. DOI: 10.1007/s10518-014-9681-2'),
    'palacio2019': ('Palacio-Betancur and Gutierrez Soto', '2019', 'Palacio-Betancur, A., and Gutierrez Soto, M. (2019), “Adaptive tracking control for real-time hybrid simulation of structures subjected to seismic loading,” <i>Mechanical Systems and Signal Processing</i>, 134, 106345. DOI: 10.1016/j.ymssp.2019.106345'),
    'ning2020': ('Ning et al.', '2020', 'Ning, X., Wang, Z., and Wu, B. (2020), “Kalman filter-based adaptive delay compensation for benchmark problem in real-time hybrid simulation,” <i>Applied Sciences</i>, 10(20), 7101. DOI: 10.3390/app10207101'),
    'tsokanas2022': ('Tsokanas et al.', '2022', 'Tsokanas, N., Pastorino, R., and Stojadinović, B. (2022), “Adaptive model predictive control for actuation dynamics compensation in real-time hybrid simulation,” <i>Mechanism and Machine Theory</i>, 172, 104817. DOI: 10.1016/j.mechmachtheory.2022.104817'),
    'ruiz2024': ('Ruiz and Song', '2024', 'Ruiz, S., and Song, W. (2024), “Adaptive compensation for multi-axial real-time hybrid simulation via nonlinear parameter estimation,” <i>Frontiers in Built Environment</i>, 10, 1477804. DOI: 10.3389/fbuil.2024.1477804'),
    'silva': ('Silva et al.', '2020', 'Silva, C. E., Gomez, D., Maghareh, A., Dyke, S. J., and Spencer, B. F., Jr. (2020), “Benchmark control problem for real-time hybrid simulation,” <i>Mechanical Systems and Signal Processing</i>, 135, 106381. DOI: 10.1016/j.ymssp.2019.106381'),
    'condori': ('Condori Uribe et al.', '2023', 'Condori Uribe, J. W., Salmeron, M., Patino, E., Montoya, H., Dyke, S. J., Silva, C. E., Maghareh, A., Najarian, M., and Montoya, A. (2023), “Experimental benchmark control problem for multi-axial real-time hybrid simulation,” <i>Frontiers in Built Environment</i>, 9, 1270996. DOI: 10.3389/fbuil.2023.1270996'),
    'galmez': ('Gálmez and Fermandois', '2020', 'Gálmez, C., and Fermandois, G. (2020), “Online stability analysis for real-time hybrid simulation testing,” <i>Frontiers in Built Environment</i>, 6, 134. DOI: 10.3389/fbuil.2020.00134'),
    'aguila': ('Aguila et al.', '2024', 'Aguila, A. J., Li, H., Palacio-Betancur, A., Ahmed, K. A., Kovalenko, I., and Gutierrez Soto, M. (2024), “Conditional adaptive time series compensation and control design for multi-axial real-time hybrid simulation,” <i>Frontiers in Built Environment</i>, 10, 1384235. DOI: 10.3389/fbuil.2024.1384235'),
    'calayir': ('Calayir et al.', '2025', 'Calayir, M., Tao, J., and Mercan, O. (2025), “Application of adaptive discrete feedforward controller in multi-axial real-time hybrid simulation,” <i>Actuators</i>, 14(11), 525. DOI: 10.3390/act14110525'),
    'peiris': ('Peiris et al.', '2020', 'Peiris, L. D. H., Bartl, A., du Bois, J. L., and Plummer, A. R. (2020), “Passivity control with adaptive feed-forward filtering for real-time hybrid tests,” <i>IFAC Journal of Systems and Control</i>, 12, 100081. DOI: 10.1016/j.ifacsc.2020.100081'),
    'chen': ('Chen et al.', '2026', 'Chen, Y., Meng, X., Gan, T., Xu, W., Peng, C., Guo, T., and Chen, C. (2026), “Particle swarm-optimized robust H<sub>∞</sub> control with frequency domain evaluation for real-time hybrid simulation,” <i>Structural Control and Health Monitoring</i>, 2026, 8053214. DOI: 10.1155/stc/8053214'),
    "glover": ("Glover and McFarlane", "1989", 'Glover, K., and McFarlane, D. (1989), “Robust stabilization of normalized coprime factor plant descriptions with H<sub>∞</sub>-bounded uncertainty,” <i>IEEE Transactions on Automatic Control</i>, 34(8), 821–830. DOI: 10.1109/9.29424'),
    "vinnicombe": ("Vinnicombe", "1993", 'Vinnicombe, G. (1993), “Frequency domain uncertainty and the graph topology,” <i>IEEE Transactions on Automatic Control</i>, 38(9), 1371–1383. DOI: 10.1109/9.237648'),
    "dyke": ("Dyke et al.", "1995", 'Dyke, S. J., Spencer, B. F., Quast, P., and Sain, M. K. (1995), “Role of control-structure interaction in protective system design,” <i>Journal of Engineering Mechanics</i>, 121(2), 322–338. DOI: 10.1061/(ASCE)0733-9399(1995)121:2(322)'),
    "gomaa": ("Gomaa et al.", "", 'Gomaa, M., Patino, E. D., Villamizar, J. N., Condori Uribe, J. W., and Dyke, S. J., “An online stability indicator for real-time hybrid simulation emphasizing physical substructure degradation,” submitted author manuscript, Rev1.'),
    "welch": ("Welch", "1967", 'Welch, P. D. (1967), “The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms,” <i>IEEE Transactions on Audio and Electroacoustics</i>, 15(2), 70–73. DOI: 10.1109/TAU.1967.1161901'),
    "roberts": ("Roberts", "1959", 'Roberts, S. W. (1959), “Control chart tests based on geometric moving averages,” <i>Technometrics</i>, 1(3), 239–250. DOI: 10.1080/00401706.1959.10489860'),
    "bendat": ("Bendat and Piersol", "2010", 'Bendat, J. S., and Piersol, A. G. (2010), <i>Random Data: Analysis and Measurement Procedures</i>, 4th ed., Wiley, Hoboken, NJ.'),
    "blackman": ("Blackman and Tukey", "1958", 'Blackman, R. B., and Tukey, J. W. (1958), “The measurement of power spectra from the point of view of communications engineering — Part I,” <i>The Bell System Technical Journal</i>, 37(1), 185–282. DOI: 10.1002/j.1538-7305.1958.tb03874.x'),
    "dimatteo": ("Di Matteo et al.", "2021", 'Di Matteo, S., Viall, N. M., and Kepko, L. (2021), “Power spectral density background estimate and signal detection via the multitaper method,” <i>Journal of Geophysical Research: Space Physics</i>, 126(2), e2020JA028748. DOI: 10.1029/2020JA028748'),
    "maghareh": ("Maghareh et al.", "2020", 'Maghareh, A., Fu, Y., Montoya, H., Condori, J., Wang, Z., Dyke, S. J., and Montoya, A. (2020), “A reflective framework for performance management (REFORM) of real-time hybrid simulation,” <i>Frontiers in Built Environment</i>, 6, 568742. DOI: 10.3389/fbuil.2020.568742'),
    "neumann": ("Neumann", "1941", 'Neumann, F. (1941), “The analysis of the El Centro record of the Imperial Valley earthquake of May 18, 1940,” <i>Transactions, American Geophysical Union</i>, 22(2), 400. DOI: 10.1029/TR022i002p00400-1'),
    "wu": ("Wu and Wang", "2020", 'Wu, H., and Wang, X. (2020), “A mode-adaptive power-angle control method for transient stability enhancement of virtual synchronous generators,” <i>IEEE Journal of Emerging and Selected Topics in Power Electronics</i>, 8(2), 1034–1049. DOI: 10.1109/JESTPE.2020.2976791'),
}

body = "\n".join(parts)
H1("", "Appendix B. Comparison of stability indicators from Gomaa et al.", "appB")
P("Table B1 reproduces the comparative summary of stability indicators for hybrid simulation presented by {citet:gomaa}. Its examples are cited as Z1–Z15 and listed below the table, separately from the main reference list.")
RAW('<figure class="table" id="tabB1"><figcaption><b>Table B1.</b> Comparative summary of stability indicators for real-time hybrid simulation, reproduced from Gomaa et al.</figcaption><table><thead><tr><th>Criterion</th><th>Delay-margin based</th><th>Gain-margin based</th><th>Z-plane unit circle</th><th>Energy based</th><th>NCF margin based</th></tr></thead><tbody><tr><td>Examples</td><td>[<a class="cite" href="#ref-z1">Z1</a>], [<a class="cite" href="#ref-z2">Z2</a>], [<a class="cite" href="#ref-z3">Z3</a>], [<a class="cite" href="#ref-z4">Z4</a>], [<a class="cite" href="#ref-z5">Z5</a>], [<a class="cite" href="#ref-z6">Z6</a>], [<a class="cite" href="#ref-z7">Z7</a>], [<a class="cite" href="#ref-z8">Z8</a>], [<a class="cite" href="#ref-z9">Z9</a>], [<a class="cite" href="#ref-z10">Z10</a>]</td><td>[<a class="cite" href="#ref-z11">Z11</a>]</td><td>[<a class="cite" href="#ref-z12">Z12</a>], [<a class="cite" href="#ref-z13">Z13</a>]</td><td>[<a class="cite" href="#ref-z14">Z14</a>], [<a class="cite" href="#ref-z15">Z15</a>]</td><td>–</td></tr><tr><td>Quantifies stability under coupled gain and delay variations</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td></tr><tr><td>Inherently extensible to MIMO systems</td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Yes</td><td>Yes</td></tr><tr><td>Reliable for online application<sup>a</sup></td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Partially (not with a high-fidelity representation of the transfer system)</td><td>Yes</td><td>Yes (can be computationally expensive)</td></tr><tr><td>Tunable warning lead time</td><td>Yes</td><td>Yes</td><td>Yes</td><td>No</td><td>Yes</td></tr><tr><td>Transfer system dynamics representation<sup>b</sup></td><td>Pure time delay simplification</td><td>High-fidelity representation</td><td>High-fidelity representation</td><td>N/A</td><td>High-fidelity representation</td></tr><tr><td>Scope of stability analysis<sup>c</sup></td><td>Numerical substructure loop</td><td>Numerical substructure loop</td><td>Numerical substructure loop</td><td>Numerical substructure loop</td><td>Outer controller loop</td></tr><tr><td>Experimentally verified</td><td>Yes (not evaluated in real time)</td><td>Yes (not evaluated in real time)</td><td>Yes (not evaluated in real time)</td><td>Yes (evaluated in real time)</td><td>No</td></tr></tbody></table></figure>')
RAW('<p class="tablenote"><sup>a</sup> Computational feasibility and reliability for online evaluation under time-varying physical-substructure dynamics. A functioning model-updating scheme is assumed to supply the required parameters online, and these parameters are assumed to be approximately constant over the estimation window.<br><sup>b</sup> Although delay-margin-based indicators can be extended to a high-fidelity representation of the transfer system, they have primarily been studied with a lumped pure time-delay representation.<br><sup>c</sup> These indicators can be applied to any of the nested loops of the hybrid simulation. The table denotes the loops evaluated in the cited examples.</p>')
RAW('<h3>References for Table B1</h3><ol class="zrefs" style="list-style:none;padding-left:0"><li id="ref-z1">[Z1] Maghareh, A., Dyke, S. J., Prakash, A., and Bunting, G. B. (2014), “Establishing a predictive performance indicator for real-time hybrid simulation,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 43(15), 2299–2318. DOI: 10.1002/eqe.2448</li><li id="ref-z2">[Z2] Gawthrop, P. J., Wallace, M. I., Neild, S. A., and Wagg, D. J. (2007), “Robust real-time substructuring techniques for under-damped systems,” <i>Structural Control and Health Monitoring</i>, 14(4), 591–608. DOI: 10.1002/stc.174</li><li id="ref-z3">[Z3] Mercan, O., and Ricles, J. M. (2008), “Stability analysis for real-time pseudodynamic and hybrid pseudodynamic testing with multiple sources of delay,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 37(10), 1269–1293. DOI: 10.1002/eqe.814</li><li id="ref-z4">[Z4] Chi, F., Wang, J., and Jin, F. (2010), “Delay-dependent stability and added damping of SDOF real-time dynamic hybrid testing,” <i>Earthquake Engineering and Engineering Vibration</i>, 9(3), 425–438. DOI: 10.1007/s11803-010-0026-0</li><li id="ref-z5">[Z5] Wallace, M. I., Sieber, J., Neild, S. A., Wagg, D. J., and Krauskopf, B. (2005), “Stability analysis of real-time dynamic substructuring using delay differential equation models,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 34(15), 1817–1832. DOI: 10.1002/eqe.513</li><li id="ref-z6">[Z6] Kyrychko, Y. N., Blyuss, K. B., Gonzalez-Buelga, A., Hogan, S. J., and Wagg, D. J. (2006), “Real-time dynamic substructuring in a coupled oscillator–pendulum system,” <i>Proceedings of the Royal Society A</i>, 462(2068), 1271–1294. DOI: 10.1098/rspa.2005.1624</li><li id="ref-z7">[Z7] Gao, X. S., and You, S. (2019), “Dynamical stability analysis of MDOF real-time hybrid system,” <i>Mechanical Systems and Signal Processing</i>, 133, 106261. DOI: 10.1016/j.ymssp.2019.106261</li><li id="ref-z8">[Z8] Zhu, F., Wang, J.-T., Jin, F., Chi, F.-D., and Gui, Y. (2015), “Stability analysis of MDOF real-time dynamic hybrid testing systems using the discrete-time root locus technique,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 44(2), 221–241. DOI: 10.1002/eqe.2467</li><li id="ref-z9">[Z9] Darby, A. P., Williams, M. S., and Blakeborough, A. (2002), “Stability and delay compensation for real-time substructure testing,” <i>Journal of Engineering Mechanics</i>, 128(12), 1276–1284. DOI: 10.1061/(ASCE)0733-9399(2002)128:12(1276)</li><li id="ref-z10">[Z10] Huang, L., Chen, C., Pu, Y., Wang, J., and Guo, T., “Stability analysis of real time hybrid simulation under coupled actuator delay and nonlinear behavior,” <i>Earthquake Engineering &amp; Structural Dynamics</i>. DOI: 10.1002/eqe.3667</li><li id="ref-z11">[Z11] Tang, Z., Dietz, M., and Li, Z. (2018), “Substructuring stability analysis in light of comprehensive transfer system dynamics,” <i>Bulletin of Earthquake Engineering</i>, 16(1), 129–154. DOI: 10.1007/s10518-017-0192-9</li><li id="ref-z12">[Z12] Zhou, H., Shao, X., Zhang, B., Tan, P., and Wang, T. (2023), “Relative stability analysis for robustness design of real-time hybrid simulation,” <i>Soil Dynamics and Earthquake Engineering</i>, 165, 107681. DOI: 10.1016/j.soildyn.2022.107681</li><li id="ref-z13">[Z13] Wang, T., Zhou, H., Zhang, X., and Ran, T. (2018), “Stability of an explicit time-integration algorithm for hybrid tests, considering stiffness hardening behavior,” <i>Earthquake Engineering and Engineering Vibration</i>, 17(3), 595–606. DOI: 10.1007/s11803-018-0465-6</li><li id="ref-z14">[Z14] Gálmez, C., and Fermandois, G. (2020), “Online stability analysis for real-time hybrid simulation testing,” <i>Frontiers in Built Environment</i>, 6, 134. DOI: 10.3389/fbuil.2020.00134</li><li id="ref-z15">[Z15] Ahmadizadeh, M., and Mosqueda, G. (2009), “Online energy-based error indicator for the assessment of numerical and experimental errors in a hybrid simulation,” <i>Engineering Structures</i>, 31(9), 1987–1996. DOI: 10.1016/j.engstruct.2009.03.002</li></ol>')


# ---------------------------------------------------------------- page
ARTICLE = f"""
{body}
<section class="references" aria-labelledby="refs"><h2 id="refs">References</h2><ol>
{{REFS}}
</ol></section>
"""
CITED = []
def cite(m):  # numbered by first appearance: narrative "Name [n]" or bare "[n]"
    keys = m.group(2).split(",")
    for k in keys:
        if k not in CITED: CITED.append(k)
    nums = "[" + ", ".join(f'<a class="cite" href="#ref-{k}">{CITED.index(k) + 1}</a>' for k in keys) + "]"
    return (" and ".join(REFS[k][0] for k in keys) + " " + nums) if m.group(1) == "t" else nums
ARTICLE = re.sub(r"\{eq:([A-Za-z0-9_]+)\}", lambda m: ref(m.group(1)), ARTICLE)
ARTICLE = re.sub(r"\{n:(\w+)\}", lambda m: str(EQ[m.group(1)]), ARTICLE)
ARTICLE = re.sub(r"\{cite([tp]):([a-z0-9_,]+)\}", cite, ARTICLE)
def scholar(t):  # title links to a Google Scholar search, DOI stays plain text
    m = re.search(r"“(.+?)(,?)”|<i>(.+?)</i>", t)
    title = m.group(1) or m.group(3)
    a = (f'<a href="https://scholar.google.com/scholar?q={quote_plus(re.sub("<[^>]+>", "", title))}" '
         f'target="_blank" rel="noopener">{title}</a>')
    return t.replace(m.group(0), f"“{a}{m.group(2)}”" if m.group(1) else f"<i>{a}</i>", 1)
ARTICLE = ARTICLE.replace("{REFS}", "\n".join(f'<li id="ref-{k}">{scholar(REFS[k][2])}</li>'
                                              for k in CITED))

if "--preview" in sys.argv:  # comment suggestions: write the article only, no new version
    open(sys.argv[sys.argv.index("--preview") + 1], "w", encoding="utf-8").write(ARTICLE)
    sys.exit()

# ---- content store read by the review app (writing/review-app builds manuscript2_journal.html)
# usage: python build_manuscript2_journal.py "short note about this revision"
# A new version is appended whenever the article changes.
HERE = os.path.dirname(os.path.abspath(__file__))
VERS = os.path.join(HERE, "manuscript2_journal_versions.js")
HEAD = "window.MANUSCRIPT_VERSIONS = "
if os.path.exists(VERS):
    versions = json.loads(open(VERS, encoding="utf-8").readline()[len(HEAD):].rstrip().rstrip(";"))
else:
    old = open(os.path.join(HERE, "manuscript2_html.html"), encoding="utf-8").read()
    stamp = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(HERE, "manuscript2_html.html")))
    versions = [{"v": 0, "date": stamp.strftime("%Y-%m-%d %H:%M"), "note": "original manuscript2_html",
                 "html": old[old.index("<article>") + 9:old.index("</article>")]}]
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if versions[-1].get("author") == "user" and versions[-1]["html"] != ARTICLE and "--merged" not in sys.argv:
    sys.exit(f"v{versions[-1]['v']} holds edits made in the review page. Port them into this script, "
             "then rerun with --merged.")
if versions[-1]["html"] != ARTICLE:
    versions.append({"v": versions[-1]["v"] + 1, "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                     "note": args[0] if args else "", "html": ARTICLE})
    print("saved version", versions[-1]["v"])
# Keep the last 10 versions, plus the working copy's base so the server can still tell it is unedited.
DRAFT = os.path.join(HERE, "manuscript2_journal_draft.json")
base = json.load(open(DRAFT, encoding="utf-8"))["base"] if os.path.exists(DRAFT) else None
versions = [v for v in versions[:-10] if v["v"] == base] + versions[-10:]
open(VERS, "w", encoding="utf-8").write(HEAD + json.dumps(versions, ensure_ascii=False) + ";\n"
                                         + "window.MANUSCRIPT_WORD = " + json.dumps(WORD, ensure_ascii=False) + ";\n")
print(len(EQ), "equations,", len(versions), "versions")
