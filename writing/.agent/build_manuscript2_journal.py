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

# Abstract and introduction: reviewed 22-source literature expansion.
RAW('<h1 id="abstract">Abstract</h1>')
P("Specimen stiffness loss can amplify the response of the outer controller loop during hybrid simulation and interrupt the planned loading. This study experimentally examines that mechanism and develops a displacement-based implementation of the normalized coprime factor online stability indicator (NCF OSI) framework. The plant containing an anchored steel column is identified before and after anchorage damage with the same outer controller. The damaged-state comparison shows approximately 25% lower lateral stiffness and 2.4-fold loop-gain amplification, with little phase change. To monitor the evolving loop during loading, reference and measured actuator displacements are used to combine direct identification, output-power inference and prior identification of the initial state. These branches supply information where the reference provides different levels of excitation, while retaining an initial loop identification and power reference. The resulting indicator guides an adaptive factor that continuously scales the outer controller output without estimating specimen stiffness online. Eight numerical cases calibrate the estimator and adaptive controller under sudden or gradual plant changes and wideband or narrowband excitation. Physical hybrid simulations then compare fixed and adaptive outer controllers for a three-story frame with a column specimen under the same earthquake record slowed by a factor of ten. Actuator tracking is evaluated against the desired interface motion, and floor responses are compared with a complete-frame numerical reference calibrated to the completed test's measured specimen history. The fixed-controller test was stopped approximately 4.7 s after shaking began, whereas the adaptive test completed the planned loading without a growing oscillation.")
H1("1", "Introduction", "sec1")
P("Hybrid simulation evaluates a structure by testing a physical component while calculating the response of the remaining structure. The physical substructure, or specimen, supplies behavior that is difficult to represent numerically, while the numerical substructure supplies the surrounding dynamics. In the displacement-controlled arrangement presented by {citet:silva}, a transfer system imposes the computed interface displacement on the specimen. Measured interface force returns to the numerical substructure and enters the next response calculation. This coupling loads the specimen as part of the larger structural system.")
P("The transfer system includes an inner-loop controller, a servo-valve and a hydraulic actuator. The servo-valve regulates oil flow, and the actuator converts hydraulic power into specimen displacement. Control–structure interaction couples the actuator and specimen dynamics, as {citet:dyke} established through a hydraulic-actuator model with natural velocity feedback. An outer controller corrects displacement error by commanding the transfer system and specimen, which together form the plant. Measured actuator displacement closes the outer controller loop. Changes in specimen behavior alter the dynamics encountered by this controller. Assessing the experiment then requires both quantifying displacement errors and determining whether the coupled response remains stable.")
H2("1.1", "Literature review", "s11")
P("The benchmark developed by {citet:silva} separates actuator tracking criteria from criteria comparing the hybrid response with a complete-structure numerical reference. {citet:condori} extended benchmark assessment to coupled translation and rotation, with a physical implementation and identified plant uncertainty. These comparisons quantify displacement and structural-response errors under defined conditions. During an actual experiment, however, the complete-structure response is generally unavailable, as {citet:silva} explain. Stability assessment must therefore draw on system analysis and observations from the running experiment.")
P("System analysis can predict how interface delay affects stability before loading. {citet:wallace2005stability} represented delayed force feedback through delay differential equations and determined critical delays, with experimental assessment of compensation. To guide partition selection, {citet:maghareh2014switch} developed stability-boundary diagrams relating delay to structural properties and verified their use numerically and physically. {citet:maghareh2017psi} extended predictive stability assessment to linear systems with multiple degrees of freedom, while {citet:gao2019stability} quantified delay-related negative damping as a function of motion-control performance and mass and stiffness partitioning. These analyses connect a chosen configuration to its delay tolerance.")
P("Measurements during loading provide complementary information about the evolving response. {citet:guo2014fei} proposed frequency-domain assessment of actuator tracking, whereas {citet:ahmadizadeh2009eei} introduced an energy-error indicator covering combined numerical and experimental errors. This indicator combines measured specimen work and numerical energy terms without requiring the complete-structure response. Its evaluation includes nonlinear virtual studies and warnings of excessive error in physical test records. The warning levels may need adjustment for a particular application. The Stability Warning Indicator proposed by {citet:galmez} instead compares positive feedback-force work with energy dissipated by the numerical substructure. It uses measured force and numerical response and damping information without an experimental-substructure or transfer-system model. Their linear virtual studies demonstrate warnings before large displacement, including with adaptive compensation, and distinguish substantial response error from instability.")
P("Online model updating links changing specimen properties to a protective decision. In REFORM, {citet:maghareh} use a particle filter to update specimen parameters and uncertainties for run-time sensitivity indicators based on critical delay. A tracking-error stability threshold and robust adaptive control complement these indicators, and threshold violation triggers emergency decoupling of the substructures. Virtual demonstrations include sudden specimen stiffness loss. Thus, updating supplies both an evolving stability assessment and a specified intervention.")
P("Updating compensation coefficients provides another use for online measurements. {citet:chae2013} developed a time-series compensator with regression-based transfer-function updates, and {citet:calayir} update discrete feedforward coefficients through online least squares for a virtual multi-axial benchmark. These updates adapt the command to changing transfer behavior. Low displacement, however, makes parameter estimation sensitive to noise. {citet:palacio2019} introduced conditional time-series adaptation with recursive least squares, and {citet:aguila} applied that approach to coupled translation and rotation. Conditioning the updates restricts adaptation when displacement is small relative to noise.")
P("Estimated plant dynamics can also support model-based command prediction. {citet:ning2020} use a Kalman filter to update discrete plant coefficients, while {citet:ruiz2024} use extended and unscented Kalman filters for coupled multi-actuator inverse-dynamics compensation. Their virtual evaluations connect displacement-based identification to command generation. To include actuation constraints in prediction, {citet:tsokanas2022} update a model-predictive controller through online plant identification. Physical adaptive tracking was demonstrated by {citet:chen2015}, who estimated system parameters online for feedforward compensation in hybrid tests coupling a numerical building to a physical full-scale magnetorheological damper.")
P("Physical control interventions also act through energy dissipation and offline robust design. {citet:peiris} combine adaptive feedforward filtering with variable virtual damping in the numerical substructure to dissipate spurious power from actuator dynamics. Their physical tests include a stiffening specimen and a step change in numerical-substructure stiffness. {citet:chen} optimize an $H_\\infty$ controller offline using delay and amplitude criteria, then apply the fixed design in physical single-actuator and dual-actuator tests with nonlinear viscous dampers.")
P("The outer controller loop has a specific vulnerability when specimen stiffness decreases. {citet:gomaa} showed that stiffness loss can increase the response to unchanged control action, amplify loop gain and reduce robustness. To assess this mechanism, {citet:gomaa} introduced the normalized coprime factor online stability indicator (NCF OSI), retaining separate plant and controller factors. A moving stiffness estimate updated a parametric plant model, and the indicator guided switching between high-performance and high-robustness controllers. The virtual degrading-specimen demonstrations motivate physical verification of the mechanism and experimental implementation of the framework.")
H2("1.2", "Scope and objectives", "s12")
P("This study provides that physical verification and develops a displacement-based implementation of the NCF OSI framework. The changing loop is estimated from reference displacement $u$ and measured actuator displacement $y$ without estimating specimen stiffness online. Because the loading may not excite every relevant frequency, direct identification is combined with output-power inference and prior identification of the initial state. The implementation retains an initial loop identification and an initial output-power reference. The branches are combined according to the evidence at each frequency, and the indicator guides the adaptive factor $\\lambda$ that continuously scales the outer controller output.")
P("Initial and damaged plant identification examine the loop changes associated with anchorage damage. Eight numerical calibration cases then combine sudden or gradual mixing of the identified plant outputs with wideband or narrowband excitation and fixed or adaptive outer controllers. Two physical hybrid simulations of a three-story steel frame with a single-actuator column specimen test the calibrated implementation. Both use the same El Centro record slowed by a factor of ten. The fixed-controller test was stopped approximately 4.7 s after shaking began, whereas the adaptive test completed the planned loading without a growing oscillation.")
P("Tracking against desired interface motion and floor-response agreement are assessed separately for the completed test. The complete-frame numerical reference is driven by the same record and uses a specimen model calibrated to that test's measured force–displacement history. Its parameters are fixed before response errors are calculated. Section 2 presents physical identification, Section 3 develops and calibrates the estimator and adaptive controller, and Section 4 reports the hybrid tests and reference comparison. Appendix A states the estimator assumptions and limitations.")

H1("2", "Problem formulation", "sec2")
H2("2.1", "Motivation", "s21")
P("Hybrid simulation relies on the transfer system to impose the computed displacements on the specimen. When the "
  "outer controller loop loses stability, the actuator drives the specimen beyond its target displacements. Such "
  "instability creates safety hazards for laboratory personnel and can also damage the specimen and expensive "
  "equipment such as the actuator and servo-valve. Instability then necessitates early termination of the "
  "test, and the experiment is lost before the planned loading is completed. Because the specimen may already be damaged, the test must be repeated with a new specimen. "
  "The dynamics of the experiment are not fixed, because the specimen itself can change during the test. {citet:maghareh} noted that a failure in part of the "
  "physical substructure can drastically change its dynamics. They also noted that such a change affects the safety "
  "and integrity of the experiment.")
P("{citet:gomaa} showed that specimen degradation can cause this instability even when the outer controller is properly "
  "tuned for the initial state. As the specimen degrades, its stiffness decreases and the same controller produces a "
  "larger response. This results in gain amplification in the outer controller loop, which reduces its gain margin. "
  "Conventional time-delay-based margins can miss this mechanism, so {citet:gomaa} proposed the NCF online stability "
  "indicator (NCF OSI) based on the NCF margin. This finding encourages the use of the NCF margin in this study. However, that finding was obtained from a virtual hybrid simulation, so this section "
  "examines whether the same mechanism appears in a physical experiment.")
H2("2.2", "Experimental setup", "s22")
P("Figure 1 shows the experimental setup, in which the specimen is a steel column representing the physical "
  "substructure. Its base is anchored to a concrete block "
  "with four Hilti anchors, and its top is connected to the actuator. An MTS hydraulic actuator with a capacity of "
  "10 kip imposes the lateral displacement at the top of the column. The internal LVDT of the actuator measures this "
  "displacement, which serves as the feedback signal of the outer controller loop. A Speedgoat real-time target runs "
  "the outer controller and sends the command to the actuator at 2048 Hz.")
RAW('<figure id="fig_setup"><img src="figures/fig_setup.jpg" alt="Steel column specimen anchored to a concrete block and loaded laterally by an MTS actuator" style="width:60%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 1.</b> Experimental setup: steel column specimen anchored to a concrete block and loaded laterally by a hydraulic actuator.</figcaption></figure>')
P("The goal of the tests is to compare the outer controller loop before and after damage. The plant is first "
  "identified in the initial state, while the anchorage is undamaged and the specimen has its initial stiffness. The "
  "specimen is then pushed laterally until the concrete around the anchors cracks and the base loses part of its "
  "rotational stiffness. Finally, the plant of the degraded specimen is identified, and Section 2.3 compares "
  "the two states.")
P("No numerical substructure is involved in the tests of this section, and the measured force is therefore not fed "
  "back. The reference $u(t)$ is a prescribed displacement, so only the outer controller loop is closed. As Figure 2 "
  "shows, the outer controller $C(s)$ acts on the tracking error $u(t)-y(t)$ and sends the command $v(t)$ to the "
  "plant $H(s,k)$. The measured displacement $y(t)$ is then fed back to the controller, which closes the loop with "
  "unity feedback.")
RAW('''<figure id="fig_loop"><svg role="img" aria-labelledby="flt fld" viewBox="0 0 560 130">
<title id="flt">Outer controller loop with a prescribed reference u(t), used to identify the plant H(s,k) in the initial and damaged states</title>
<desc id="fld">The reference u enters a summing junction, where the measured displacement y is subtracted. The tracking error enters the controller C(s), which sends the command v to the transfer system and specimen H(s,k). The output y is fed back to the summing junction.</desc>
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
<text x="385" y="45" class="it lb">H(s, k)</text><text x="385" y="60">Transfer system</text><text x="385" y="73">and specimen</text>
<text x="60" y="45" class="it lb">u(t)</text><text x="102" y="42">+</text><text x="106" y="80">−</text>
<text x="289" y="45" class="it lb">v(t)</text><text x="525" y="45" class="it lb">y(t)</text>
</g></svg>
<figcaption><b>Figure 2.</b> Outer controller loop with a prescribed reference <i>u</i>(<i>t</i>), used to identify the plant <i>H</i>(<i>s</i>,<i>k</i>) in the initial and damaged states.</figcaption></figure>''')
H2("2.3", "Effect of degradation on stability", "s23")
P("The plant $H(s,k)$ was experimentally identified before and after the anchorage damage, and the two identified plants are denoted "
  "$H_0$ and $H_d$. In each state, band-limited white noise up to 80 Hz was applied through the loop of Figure 2 with "
  "the same PID controller $C(s)$. A parametric model was then fitted to the transfer function from the command $v(t)$ "
  "to the measured displacement $y(t)$. In the initial state, the lateral stiffness of the specimen at the actuator "
  "control point was $k_0=7.20$ MN/m. After the anchorage was damaged, the lateral stiffness fell to 5.38 MN/m, or "
  "$0.75\\,k_0$, which is a 25% loss.")
P("In the loop of Figure 2, the controller $C(s)$ is the same in both states, and only the specimen "
  "changes. The open-loop transfer function is therefore $L_0=CH_0$ in the initial state and $L_d=CH_d$ in the "
  "damaged state. The chordal distance between $L(j\\omega)$ and the critical point $-1$ is")
E("chi", r"\chi(\omega)=\frac{|1+L(j\omega)|}{\sqrt{2\big(1+|L(j\omega)|^{2}\big)}},",
  "χ(ω)=(|1+L(jω)|)/√(2(1+|L(jω)|^2)),")
P("and its minimum over frequency is the NCF margin, presented by {citet:vinnicombe} as the generalized stability margin. Figure 3 compares the experimentally "
  "identified frequency responses of the two states and their chordal distances.")
RAW('<figure id="fig_ol"><img src="figures/fig_open_loop.png" alt="Open-loop magnitude, phase and chordal distance for the initial and damaged systems" style="width:70%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 3.</b> Experimentally identified open-loop frequency response of the outer controller loop and its chordal distance for the initial and damaged systems. Markers show the measured points, lines show the fitted models, blue dots show the NCF margins, and the dotted line shows the 0.4 guideline.</figcaption></figure>')
P("The 25% loss of lateral stiffness raised the loop gain by a factor of about 2.4. However, the "
  "phase of the loop changed only slightly, as Figure 3 shows. The loss of stiffness therefore mainly amplifies the loop "
  "gain rather than adding phase lag. Consequently, the NCF margin falls from 0.59 at 35 Hz in the initial state to "
  "0.34 at 39 Hz in the damaged state, below the 0.4 guideline. These trends agree with the gain-amplification "
  "mechanism and the guideline proposed by {citet:gomaa}, so the mechanism also appears in a physical experiment.")
H2("2.4", "Problem statement", "s24")
P("These results expose a dilemma for a fixed outer controller, which must be tuned before the experiment begins. "
  "A controller tuned for the initial state becomes too aggressive once the specimen degrades, as Section 2.3 "
  "showed. Conversely, a controller tuned for the damaged state can remain stable but compromises tracking performance "
  "in the initial state. The specimen state is also highly uncertain during the experiment, so the appropriate tuning cannot "
  "be chosen in advance. The stability of the outer controller loop must therefore be quantified online based on the "
  "observed measurements. Updating the controller accordingly is then required so the experiment is completed safely and "
  "successfully. Section 3 presents a framework that meets both requirements by combining an online stability "
  "indicator with an adaptive controller.")

H1("3", "Online NCF stability indicator framework for adaptive control", "sec3")
RAW('<p class="lead">' + inline(
    "The NCF OSI introduced in Section 2.1 "
    "quantifies the robustness of the closed-loop system as the physical plant changes during the experiment. This study extends the analytical results to experimental implementation, "
    "discusses the challenges that arise, and proposes ways to address them. The proposed framework comprises two "
    "parts: an online estimator of the indicator and an adaptive controller that scales the outer controller output according to the estimated indicator. The "
    "indicator is estimated during the experiment from the desired displacement calculated by the numerical "
    "substructure and the measured actuator displacement. To this end, three estimator branches are combined at each "
    "frequency, each weighted by the confidence in its output. The first is direct identification, $b_{\\mathrm{id}}$, which "
    "estimates the closed-loop transfer function of the outer controller loop from the desired displacement $u(t)$ "
    "to the measured actuator displacement $y(t)$, with the $H_1$ cross-spectral estimator {citep:bendat}. The second is "
    "output-power inference, $b_{\\mathrm{pow}}$, which can detect loop amplification at frequencies that cannot "
    "be reliably identified. This branch compares the output power measured during the experiment against the "
    "reference recorded before the excitation. The third is the prior identification of the initial state, $b_{0}$, "
    "which serves as a fallback when insufficient information is available. The adaptive controller then uses the "
    "estimated indicator to scale the controller output by the adaptive factor $\\lambda$, keeping the loop stable "
    "with an adequate margin as the specimen degrades while retaining as much tracking performance as possible. "
    "This section presents the framework first and then its calibration against cases with a known margin.") + '</p>')

H2("3.1", "Framework Architecture", "s1")
P("In the hybrid simulation of Figure 4, the numerical substructure computes the desired displacement $d(t)$ "
  "from the ground acceleration and measured force $f_m(t)$. To compensate for transfer-system lag and improve tracking, "
  "a phase-lead compensator receives $d(t)$ and produces the reference $u(t)$. The outer controller $C(s)$ takes the "
  "tracking error $u(t)-y(t)$, where $y(t)$ is the measured actuator displacement. It scales its output by the adaptive "
  "factor $\\lambda\\in(0,1]$ to produce the command $v(t)$ sent to the plant $H(s,k)$.")
P("The plant comprises the specimen of stiffness $k$ and the transfer system, which includes the inner-loop "
  "controller, servo-valve, and actuator. The control–structure interaction discussed by "
  "{citet:dyke} is also accounted for in the transfer-system dynamics. The measured force $f_m(t)$ is fed back to the numerical substructure "
  "and closes the numerical substructure loop. Similarly, the measured displacement $y(t)$ is fed back to the outer "
  "controller and closes the outer controller loop.")
P("The NCF OSI block runs alongside the outer-controller loop and does not alter the signals within it. It collects "
  "the reference $u(t)$ and the measured displacement $y(t)$ over a moving window and estimates the NCF margin of "
  "the loop at each update. The adaptive controller then compares this estimate with a target margin and updates "
  "the adaptive factor $\\lambda$. A lower margin reduces $\\lambda$ to restore stability, while a sufficient margin "
  "lets $\\lambda$ recover toward one to retain tracking performance.")
RAW('''<figure id="fig1"><svg role="img" aria-labelledby="f1t f1d" viewBox="0 0 602 200" data-units="px">
<title id="f1t">Hybrid simulation loop with the NCF OSI framework setup</title>
<desc id="f1d">The numerical substructure computes the desired displacement d, which the phase-lead compensator turns into the reference u. The tracking error u minus d_m enters the controller C(s). The adaptive factor lambda scales its output to give the command v applied to the transfer system and specimen H(s,k), whose output is y. The measured displacement d_m returns to the summing junction. The measured force f_m returns to the numerical substructure. The NCF OSI collects the reference u and the measured displacement d_m and updates lambda.</desc>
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
<text x="489" y="106" class="it">H(s, k)</text><text x="489" y="119">Transfer system</text><text x="489" y="131">and specimen</text>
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
P('The plant in Figure 4 is characterized by the transfer function $H(s,k)=Y(s)/V(s)$ from the command $v(t)$ '
  'to the measured actuator displacement $y(t)$. The open-loop transfer function of the outer controller loop and '
  'its closed-loop response from $u(t)$ to $y(t)$ are')
E("L", r"L(s,\lambda,k)=\lambda\,C(s)\,H(s,k),", "L(s,λ,k)=λ C(s) H(s,k)")
E("T", r"T(s,\lambda,k)=\frac{Y(s)}{U(s)}=\frac{L(s,\lambda,k)}{1+L(s,\lambda,k)},",
  "T(s,λ,k)=(Y(s))/(U(s))=(L(s,λ,k))/(1+L(s,λ,k))")
P('Here $U(s)$, $Y(s)$ and $V(s)$ are the Laplace transforms of $u(t)$, $y(t)$ and $v(t)$, respectively. The NCF stability margin '
  'of the outer controller loop is evaluated for the loop $L$ under unity feedback {citep:glover}:')
E("bncf", r"b_{\mathrm{NCF}}(L)=\inf_{\omega}\chi(\omega).",
  "b_(\"NCF\") (L)=\"inf\"┬ω  χ(ω).")
P('As the specimen changes during a hybrid simulation, the loop $L(j\\omega)$ changes with it, and so does its '
  'margin. {eq:bncf} '
  'could be applied directly only if $L(j\\omega)$ were identified with high confidence at every frequency, but '
  'online measurements rarely support this. The NCF OSI is therefore estimated from three complementary branches, '
  'which the following sections develop in turn. These are direct identification $b_{\\mathrm{id}}$, output-power inference $b_{\\mathrm{pow}}$ '
  'and the prior identification of the initial state $b_0$.')

H2("3.1.1", "Direct identification branch, " + inline("$b_{\\mathrm{id}}$"), "s2")
P('Identifying the closed-loop transfer function requires the autospectrum of reference $u(t)$ and the cross '
  'spectrum of measured actuator displacement $y(t)$ with $u(t)$. The autospectrum of $y(t)$ is also needed to '
  'calculate coherence, which helps set the identification weight at each frequency. A moving window lets these '
  'spectra follow changes in the specimen during the experiment instead of averaging over the whole record.')
P('Each window contains $N=f_sT_w$ samples of $u(t)$ and $y(t)$, where $f_s$ is the sampling frequency and '
  '$T_w$ is the window duration. Updates occur at intervals $\\Delta t$, so consecutive windows overlap when '
  '$\\Delta t<T_w$ and share part of their samples. With update index $n$ and sample index $r=0,\\dots,N-1$ within '
  'each window, the Hann-windowed discrete Fourier transforms are')
E("dftu", r"U_n(\omega_m)=\sum_{r=0}^{N-1}w[r]\,u_n[r]\,e^{-j2\pi mr/N},",
  "U_n (ω_m)=∑_(r=0)^(N−1)▒〖w[r] u_n [r] e^(−j2πmr/N)〗,")
E("dfty", r"Y_n(\omega_m)=\sum_{r=0}^{N-1}w[r]\,y_n[r]\,e^{-j2\pi mr/N},",
  "Y_n (ω_m)=∑_(r=0)^(N−1)▒〖w[r] y_n [r] e^(−j2πmr/N)〗,")
P('where $u_n[r]$ and $y_n[r]$ are the samples of window $n$, and $\\omega_m=2\\pi mf_s/N$ is the angular frequency of '
  'bin $m$. The samples of each window are weighted by the Hann window presented by {citet:blackman}:')
E("hann", r"w[r]=\frac{1}{2}\left[1-\cos\!\left(\frac{2\pi r}{N-1}\right)\right].",
  "w[r]=1/2 [1−cos((2πr)/(N−1))].")
P('{citet:welch} proposed estimating the power spectrum by averaging, with equal weight, the squared Fourier '
  'magnitudes of overlapping windowed segments of a record. Cross spectra are estimated in the same way from products '
  'of paired Fourier transforms, with one transform conjugated. In the present study, the plant changes as the '
  'specimen degrades, so recent windows should carry more weight than earlier ones. Each window therefore provides '
  'one raw estimate of the autospectra of $u$ and $y$ and the cross spectrum of $y$ with $u$:')
E("puu", r"p_{uu,n}(\omega_m)=|U_n(\omega_m)|^{2},", "p_(uu,n) (ω_m)=|U_n (ω_m)|^2,")
E("pyy", r"p_{yy,n}(\omega_m)=|Y_n(\omega_m)|^{2},", "p_(yy,n) (ω_m)=|Y_n (ω_m)|^2,")
E("pyu", r"p_{yu,n}(\omega_m)=Y_n(\omega_m)\,U_n^{*}(\omega_m),", "p_(yu,n) (ω_m)=Y_n (ω_m) U_n^* (ω_m),")
P('where the superscript $*$ denotes the complex conjugate, and the subscript $n$ marks the raw estimate of window '
  '$n$. These raw estimates are averaged with the geometric moving average proposed by {citet:roberts}, which '
  'updates an average from its previous value and the newest observation. Earlier spectra are retained with '
  'contributions that decay as new windows arrive, which reduces scatter between updates while still following '
  'changes in the plant. The first complete window initializes the average, and at each subsequent update $\\eta_s$ '
  'weights the new spectrum and $1-\\eta_s$ weights the previous average:')
E("ewuu", r"\bar{p}_{uu,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{uu,n-1}(\omega_m)+\eta_s\,p_{uu,n}(\omega_m),",
  "p̄_(uu,n) (ω_m)=(1−η_s) p̄_(uu,n−1) (ω_m)+η_s p_(uu,n) (ω_m),")
E("ewyy", r"\bar{p}_{yy,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{yy,n-1}(\omega_m)+\eta_s\,p_{yy,n}(\omega_m),",
  "p̄_(yy,n) (ω_m)=(1−η_s) p̄_(yy,n−1) (ω_m)+η_s p_(yy,n) (ω_m),")
E("ewyu", r"\bar{p}_{yu,n}(\omega_m)=(1-\eta_s)\,\bar{p}_{yu,n-1}(\omega_m)+\eta_s\,p_{yu,n}(\omega_m).",
  "p̄_(yu,n) (ω_m)=(1−η_s) p̄_(yu,n−1) (ω_m)+η_s p_(yu,n) (ω_m).")
P('The NCF OSI is evaluated over $\\Omega$, the set of frequencies considered in the analysis.')

P("At each selected frequency, the loop response can be identified directly from the reference $u$ and the measured response $y$. The averaged "
  "spectra give the $H_1$ estimate of the closed-loop frequency response {citep:bendat} and the magnitude-squared coherence")
E("that", r"\hat{T}_n(j\omega)=\frac{\bar{p}_{yu,n}(\omega)}{\bar{p}_{uu,n}(\omega)},",
  "T̂_n (jω)=(p̄_(yu,n) (ω))/(p̄_(uu,n) (ω)),")
E("coh", r"\gamma_n^{2}(\omega)=\frac{|\bar{p}_{yu,n}(\omega)|^{2}}{\bar{p}_{uu,n}(\omega)\,\bar{p}_{yy,n}(\omega)}.",
  "γ_n^2 (ω)=(|p̄_(yu,n) (ω)|^2)/(p̄_(uu,n) (ω) p̄_(yy,n) (ω)).")
P("Inverting {eq:T} gives the identified loop, which is the open-loop transfer function estimated from the "
  "measured closed-loop response:")
E("lhat", r"\hat{L}_n(j\omega)=\frac{\hat{T}_n(j\omega)}{1-\hat{T}_n(j\omega)}.",
  "L̂_n (jω)=(T̂_n (jω))/(1−T̂_n (jω)).")
P("Here, the identified loop is smoothed with the running median over neighbouring frequencies, as proposed by "
  "{citet:dimatteo}, so the median is taken over each frequency and its two neighbours. With three values, a "
  "single outlying bin cannot set the median, and the smoothed loop $\\hat{L}_{\\mathrm{s},n}$ is given by")
E("lmed", r"\hat{L}_{\mathrm{s},n}(j\omega_m)=\underset{i\in\{m-1,\,m,\,m+1\}}{\operatorname{median}}\;\hat{L}_n(j\omega_i).",
  "L̂_(\"s\",n) (jω_m)=\"median\"┬(i∈{m−1,m,m+1})  L̂_n (jω_i).")
P("The identified margin then follows from {eq:bncf}, with the smoothed loop in place of the unknown loop $L$:")
E("bid", r"b_{\mathrm{id},n}=b_{\mathrm{NCF}}\big(\hat{L}_{\mathrm{s},n}\big).",
  "b_(\"id\",n)=b_(\"NCF\") (L̂_(\"s\",n)).")
P("At each update, however, the estimate is uncertain at any frequency that the command does not excite sufficiently. "
  "The measured response at that frequency then stays close to the sensor noise and carries little information.")
P("Each bin therefore receives an identification weight $w_{\\mathrm{id},n}$ between zero and one, built from three "
  "factors. "
  "The first is command activity $A_n$, which checks from the root mean square of the window that the command "
  "rises above the noise:")
E("act", r"A_n=\begin{cases}1, & \operatorname{RMS}(u_n)>\eta_A\,\sigma_u,\\ 0, & \text{otherwise},\end{cases}",
  "A_n={■(1,&\"RMS\"(u_n)>η_A σ_u,@0,&\"otherwise\",)┤")
P("where $\\operatorname{RMS}(u_n)$ is the root mean square of the command samples in the considered window $n$, "
  "$\\sigma_u$ is the standard deviation of the command noise measured in a quiet record, and $\\eta_A$ is a "
  "hyperparameter to be tuned. The second factor is the input leverage $\\ell_n$, which reduces "
  "the weight of bins that carry little command energy relative to the other bins. To measure this, the command power in each bin is first "
  "normalized by its maximum over $\\Omega$:")
E("prel", r"\ell_{\mathrm{raw},n}(\omega)=\frac{\bar{p}_{uu,n}(\omega)}{\max_{\nu\in\Omega}\bar{p}_{uu,n}(\nu)}.",
  "ℓ_(\"raw\",n) (ω)=(p̄_(uu,n) (ω))/(\"max\"┬(ν∈Ω)  p̄_(uu,n) (ν)).")
P("The raw leverage then sets the weight of each bin through the threshold $\\ell_{\\mathrm{th}}$, expressed as a "
  "fraction of the peak command power. A bin with $\\ell_{\\mathrm{raw},n}$ well above $\\ell_{\\mathrm{th}}$ should "
  "receive a weight close to one, and a bin well below it a weight close to zero:")
E("lev", r"\ell_n(\omega)=\frac{\ell_{\mathrm{raw},n}(\omega)}{\ell_{\mathrm{raw},n}(\omega)+\ell_{\mathrm{th}}},",
  "ℓ_n (ω)=(ℓ_(\"raw\",n) (ω))/(ℓ_(\"raw\",n) (ω)+ℓ_(\"th\") ),")
P("which changes smoothly between these limits and equals one half when $\\ell_{\\mathrm{raw},n}=\\ell_{\\mathrm{th}}$, "
  "that is, when the bin carries $\\ell_{\\mathrm{th}}$ times the peak command power. The leverage is relative to the peak bin, so $A_n$ is still needed to reject "
  "a command that is weak at all frequencies. The third factor is the "
  "coherence $\\gamma_n^{2}$ from {eq:coh}, which multiplies the activity and the leverage to complete the weight")
E("conf", r"w_{\mathrm{id},n}(\omega)=A_n\,\gamma_n^{2}(\omega)\,\ell_n(\omega).",
  "w_(\"id\",n) (ω)=A_n γ_n^2 (ω) ℓ_n (ω).")
P("This weight sets the share of direct identification in the per-frequency fusion of the three branches in "
  "Section 3.1.3.")

H2("3.1.2", "Output-power inference branch", "s3")
P("At frequencies where the command carries little energy, the identification weight $w_{\\mathrm{id},n}$ falls toward "
  "zero, and direct identification provides little evidence of the margin. When the specimen degrades, direct "
  "identification therefore detects the change at the excited frequencies but not at the others. "
  "The margin can still fall at these frequencies, so another stability indication is needed there. "
  "In this case, the output power "
  "can be used because the outer controller loop shapes signals that pass through it, including sensor noise. "
  "{citet:wu} used the growth of the measured power error to detect the positive-feedback mode of a virtual "
  "synchronous generator. This idea inspired the output-power inference branch employed in this study, which treats growth in the measured "
  "output power as evidence of a reduced margin. As shown in Section 2.3, degradation raises the loop gain by a "
  "comparable factor at all frequencies. A loop change identified at the excited frequencies therefore shows that "
  "the specimen has degraded and that the prior loop is outdated. However, the identified loop alone does not reveal the "
  "amplification at the frequencies that the command leaves unexcited. The output power then measures how much the "
  "loop has changed at these frequencies, because the amplification varies with frequency. To this end, the averaged "
  "output power at each frequency is compared with its reference from the initial state:")
E("qobs", r"q_{\mathrm{obs},n}(\omega)=\frac{\bar{p}_{yy,n}(\omega)}{p_{yy,0}(\omega)},",
  "q_(\"obs\",n) (ω)=(p̄_(yy,n) (ω))/(p_(yy,0) (ω)),")
P("where $q_{\\mathrm{obs},n}$ is the observed power ratio at window $n$, which measures the change in output power at each frequency "
  "relative to the initial state. The averaged autospectrum of $y$ is $\\bar{p}_{yy,n}$ from {eq:ewyy}, and "
  "$p_{yy,0}$ is the reference autospectrum of $y$ recorded in the initial state.")
P("The output-power branch detects a change by comparing the present output power with a reference from the initial state. "
  "A single window of output power fluctuates strongly, so a reference taken from one window could bias every later comparison. "
  "The reference autospectrum is therefore taken as the median of three raw autospectra recorded in the initial state to reduce this fluctuation and reject outliers. "
  "These autospectra are taken from the first three non-overlapping windows of the experiment, with $\\lambda=1$:")
E("pyyref", r"p_{yy,0}(\omega)=\operatorname{med}\{p_{yy,n_1}(\omega),\,p_{yy,n_2}(\omega),\,p_{yy,n_3}(\omega)\},",
  "p_(yy,0) (ω)=\"med\"{p_(yy,n_1) (ω),p_(yy,n_2) (ω),p_(yy,n_3) (ω)},")
P("where $n_1$, $n_2$ and $n_3$ are the corresponding updates, and the median discards one unusually loud or quiet window.")
P("According to the experimental verification presented in "
  "Section 2.3, the change due to specimen degradation can be represented by an amplification $g$ of the open-loop gain. "
  "Consequently, a candidate loop $\\lambda_n g L_0$ with amplification $g$ predicts the power ratio relative to the "
  "initial state")
E("qmod", r"q_{\mathrm{model},n}(\omega,g)=\left|\frac{1+L_0(j\omega)}{1+\lambda_n g\,L_0(j\omega)}\right|^{2},",
  "q_(\"model\",n) (ω,g)=〖|(1+L_0 (jω))/(1+λ_n g L_0 (jω))|〗^2,")
P("where $q_{\\mathrm{model},n}$ is the predicted power ratio, and $L_0(j\\omega)=C(j\\omega)H_0(j\\omega)$ is the loop of "
  "the prior identification of the initial state. The amplification is then selected as the value "
  "that minimizes the logarithmic difference between the observed and predicted ratios:")
E("gfit", r"\hat{g}_n(\omega)=\underset{g}{\operatorname{arg\,min}}\;\left|\log q_{\mathrm{obs},n}(\omega)-\log q_{\mathrm{model},n}(\omega,g)\right|.",
  "ĝ_n (ω)=\"arg min\"┬g  |log q_(\"obs\",n) (ω)−log q_(\"model\",n) (ω,g)|.")
P("The amplification $\\hat{g}_n(\\omega)$ is reliable when the observed power ratio reflects a change in the true system dynamics. At weakly excited frequencies, however, the output consists mainly of sensor noise, and its measured power fluctuates randomly. Consequently, $\\hat{g}_n(\\omega)$ can falsely indicate gain amplification even when the true system dynamics have not changed.")
P("Such a false amplification is separated from a real one using the identified loop at the excited frequencies of the same window. Because degradation raises the loop gain at all frequencies, a real amplification is accompanied by an increase of $\\hat{L}_n$ there. This increase is measured against $\\lambda_n L_0$, the prior loop scaled by the current adaptive factor, so a reduction of $\\lambda_n$ is not mistaken for degradation. The loop-increase factor $\\rho_n$ is the real scale that best fits $\\lambda_n L_0$ to the identified loop $\\hat{L}_n$ in the weighted least-squares sense:")
E("rhols", r"\rho_n=\underset{\rho\in\mathbb{R}}{\operatorname{arg\,min}}\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,\big|\hat{L}_n(j\omega)-\rho\,\lambda_n L_0(j\omega)\big|^{2}.",
  "ρ_n=\"arg min\"┬(ρ∈ℝ) ∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) |L̂_n (jω)−ρ λ_n L_0 (jω)|^2〗.")
P("Each frequency is weighted by $w_{\\mathrm{id},n}^{2}$ from {eq:conf}, so the well-identified excited frequencies dominate the fit and the weakly excited ones contribute little. The fit uses the identified loop $\\hat{L}_n$ from {eq:lhat}, taken before the median smoothing of {eq:lmed}. The scale is kept real, consistent with the real amplification $g$ in {eq:qmod}. Setting the derivative of the sum with respect to $\\rho$ to zero then gives the closed form")
E("rho", r"\rho_n=\frac{\operatorname{Re}\{\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,\lambda_n L_0^{*}(j\omega)\,\hat{L}_n(j\omega)\}}{\sum_{\omega\in\Omega}w_{\mathrm{id},n}^{2}(\omega)\,|\lambda_n L_0(j\omega)|^{2}}.",
  "ρ_n=(Re{∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) λ_n L_0^* (jω) L̂_n (jω)〗})/(∑_(ω∈Ω)▒〖w_(\"id\",n)^2 (ω) |λ_n L_0 (jω)|^2〗).")
P("For an unchanged specimen, $\\hat{L}_n$ agrees with $\\lambda_n L_0$ at the excited frequencies and $\\rho_n\\approx1$. A degraded specimen instead raises the identified loop at these frequencies and drives $\\rho_n$ above one. The confirmation $c_n$ converts this loop increase into the trust given to the amplification inferred from output power. It rises linearly with $\\rho_n$ and is clipped between a lower bound $\\epsilon$ and one:")
E("confirm", r"c_n=\frac{\rho_n-1}{\rho_{\mathrm{th}}-1},\qquad c_n\in[\epsilon,\,1].",
  "c_n=(ρ_n−1)/(ρ_(\"th\")−1),  c_n∈[ε,1].")
P("Once $\\rho_n$ reaches the confirmation threshold $\\rho_{\\mathrm{th}}$, the loop increase confirms the amplification fully and $c_n=1$. The lower bound $\\epsilon=0.1$ keeps some trust in this branch even when no loop increase is identified. It accounts for amplification that cannot be observed at any excited frequency, such as amplification from unmodeled dynamics or higher-mode effects. Because $\\rho_n$ is a single value at each update, the same confirmation applies at every frequency.")
P("The confirmation sets how much of the inferred amplification is accepted, because a false amplification arising from noise fluctuation would otherwise lower the margin. "
  "The accepted amplification is therefore a weighted average of one, the value of the unchanged prior loop $\\lambda_n L_0$, and the inferred amplification $\\hat{g}_n$. "
  "The confirmation $c_n$ is the weight given to $\\hat{g}_n$, so a well-confirmed amplification is accepted while an unconfirmed one stays close to one:")
E("gaccept", r"\tilde{g}_n(\omega)=(1-c_n)+c_n\,\hat{g}_n(\omega).",
  "g̃_n (ω)=(1−c_n )+c_n ĝ_n (ω).")
P("With full confirmation, $\\tilde{g}_n=\\hat{g}_n$, and the amplification inferred from output power is accepted unchanged. For an unchanged specimen, $c_n=\\epsilon$, so a false value of $\\hat{g}_n=2$ is accepted only as $\\tilde{g}_n=1.1$.")
P("The accepted amplification still carries the scatter of $q_{\\mathrm{obs},n}$ and therefore varies between updates. To reduce this scatter while following a degrading specimen, successive accepted amplifications are averaged recursively, similar to the spectra in Equations ({n:ewuu})–({n:ewyu}). The average is formed on a logarithmic scale, consistent with the logarithmic difference in {eq:gfit}:")
E("gmem", r"\log\hat{g}_{\mathrm{s},n}(\omega)=(1-\eta_g)\log\hat{g}_{\mathrm{s},n-1}(\omega)+\eta_g\log\tilde{g}_n(\omega).",
  "log ĝ_(\"s\",n) (ω)=(1−η_g) log ĝ_(\"s\",n−1) (ω)+η_g log g̃_n (ω).")
P("The smoothed amplification $\\hat{g}_{\\mathrm{s},n}$ acts as the memory of this branch and holds a detected amplification while the specimen remains degraded. In {eq:gmem}, the newest accepted amplification is weighted by $\\eta_g$ and the remembered value by $1-\\eta_g$.")
P("If the specimen has nonlinear hysteresis, however, it can regain part of its stiffness as it returns close to its initial position. {eq:gmem} cannot detect this stiffness recovery, so the memory would retain the amplification and keep the margin and adaptive factor low. A separate recovery update is therefore needed to release the remembered amplification and maximize tracking performance. This update replaces {eq:gmem} when the median of the observed power ratio $q_{\\mathrm{obs},n}(\\omega)$ over $\\Omega$ falls below one:")
E("gdecay", r"\log\hat{g}_{\mathrm{s},n}(\omega)=r_g\,\log\hat{g}_{\mathrm{s},n-1}(\omega).",
  "log ĝ_(\"s\",n) (ω)=r_g log ĝ_(\"s\",n−1) (ω).")
P("The recovery factor $r_g$, with $0<r_g<1$, moves the smoothed amplification gradually toward one. The release stops once the median ratio returns to one, and {eq:gmem} then resumes. As a result, the output power itself limits how far the amplification is released as the loop recovers.")
P("The smoothed amplification then scales the prior loop, and {eq:bncf} gives the margin of the output-power branch:")
E("bres", r"b_{\mathrm{pow},n}=b_{\mathrm{NCF}}\big(\lambda_n\hat{g}_{\mathrm{s},n}L_0\big).",
  "b_(\"pow\",n)=b_(\"NCF\") (λ_n ĝ_(\"s\",n) L_0).")
P("For an unchanged specimen, $\\hat{g}_{\\mathrm{s},n}$ stays close to one and $b_{\\mathrm{pow},n}$ stays close to the margin of the prior loop. A confirmed amplification instead lowers $b_{\\mathrm{pow},n}$ at the affected frequencies, including frequencies that direct identification cannot resolve.")
P("The confirmation also sets how much this margin counts in the fusion of Section 3.1.3. Direct identification takes the share $w_{\\mathrm{id},n}$, and the output-power branch receives the remaining share in proportion to the confirmation:")
E("w", r"w_{\mathrm{pow},n}=(1-w_{\mathrm{id},n})\,c_n.",
  "w_(\"pow\",n)=(1−w_(\"id\",n) ) c_n.")
P("Consequently, a confirmed amplification dominates the frequencies that direct identification cannot resolve, whereas an unconfirmed one receives only the small weight $\\epsilon(1-w_{\\mathrm{id},n})$. The rest of that share is left for the third branch, the prior identification of the initial state.")

H2("3.1.3", "Per-frequency fusion and reported indicator", "s4")
P("Sections 3.1.1 and 3.1.2 give two measured margins, and each is supported by evidence only under certain conditions. Direct identification needs an excited command, and output-power inference needs a loop increase that confirms the inferred amplification. At a bin where neither condition holds, a margin is still required, so the prior identification of the initial state supplies it. This third branch applies {eq:bncf} to the initial loop scaled by the current adaptive factor:")
E("b0", r"b_{0,n}=b_{\mathrm{NCF}}\big(\lambda_nL_0\big).",
  "b_(0,n)=b_(\"NCF\") (λ_n L_0).")
P("Because $L_0$ is identified before the experiment, $b_{0,n}$ is available at every bin and at every update. However, this margin assumes that the specimen has not changed since the prior identification, so it serves only as the default estimate.")
P("Each branch evaluates the chordal distance of {eq:chi} for its own transfer function estimate at every bin, before the infimum of {eq:bncf} is taken. The fusion combines the resulting margins $b_{\\mathrm{id},n}(\\omega)$, $b_{\\mathrm{pow},n}(\\omega)$ and $b_{0,n}(\\omega)$, weighting them at each bin by the evidence observed there. The identification weight $w_{\\mathrm{id},n}$ first sets the share of direct identification, and the confirmation $c_n$ then divides the remaining share $1-w_{\\mathrm{id},n}$ between output-power inference and the prior. Output-power inference receives $w_{\\mathrm{pow},n}$ from {eq:w}, and the prior receives the share that remains at each bin:")
E("w0", r"w_{0,n}=(1-w_{\mathrm{id},n})(1-c_n).",
  "w_(0,n)=(1−w_(\"id\",n) )(1−c_n ).")
P("With this split, the three weights add up to one at every bin. The fused margin $\\beta_n(\\omega)$ is therefore a weighted average of the three branch margins at each bin:")
E("beta", r"\beta_n(\omega)=w_{\mathrm{id},n}\,b_{\mathrm{id},n}(\omega)+w_{\mathrm{pow},n}\,b_{\mathrm{pow},n}(\omega)+w_{0,n}\,b_{0,n}(\omega).",
  "β_n (ω)=w_(\"id\",n) b_(\"id\",n) (ω)+w_(\"pow\",n) b_(\"pow\",n) (ω)+w_(0,n) b_(0,n) (ω)")
P("Three limiting cases show how {eq:beta} moves between the branches as the evidence at a bin changes. At a well-excited bin with high coherence, $w_{\\mathrm{id},n}$ approaches one, and the fused margin follows the identified margin. At an unexcited bin, $w_{\\mathrm{id},n}$ approaches zero, and the confirmation then decides between the two remaining branches. A loop gain increase that reaches a value of $\\rho_{\\mathrm{th}}$ gives a confirmation $c_n=1$, so the fused margin follows the output-power margin. Without evidence of an identified loop increase at the excited frequencies, $c_n$ stays at its lower bound $\\epsilon$, so the prior carries most of the weight.")
P("The final margin is then taken as the infimum of the fused margin over $\\Omega$, as in {eq:bncf}:")
E("bosi", r"b_{\mathrm{OSI},n}=\min_{\omega\in\Omega}\beta_n(\omega).",
  "b_(\"OSI\",n)=\"min\"┬(ω∈Ω)  β_n (ω).")
P("The NCF OSI margin $b_{\\mathrm{OSI},n}$ is the only quantity that the adaptive controller of Section 3.1.4 receives from the estimator. Figure 5 summarizes one complete update, from the measured signals to this margin and the adaptive factor that it sets.")

H2("3.1.4", "Adaptive controller update", "s5")
P("The NCF OSI margin indicates whether the outer controller loop keeps enough robustness, and the adaptive factor $\\lambda$ provides the means to restore it. Section 2.3 showed that specimen degradation mainly amplifies the loop gain, and scaling the controller output by $\\lambda<1$ offsets this amplification in {eq:L}. For example, a loop amplified by a factor $g$ regains its initial gain when $\\lambda=1/g$. Full cancellation is not required, however, because the loop only needs to regain the target margin. Every reduction beyond the target margin weakens the corrective control action and compromises the tracking performance. The adaptive controller therefore reduces $\\lambda$ only as far as the margin requires, based on the margin error at update $n$:")
E("lerr", r"e_n=b_{\mathrm{OSI},n}-b_{\mathrm{tar}}.",
  "e_n=b_(\"OSI\",n)−b_(\"tar\").")
P("Here $b_{\\mathrm{tar}}$ is the target NCF margin, set by the guideline of {citet:gomaa}, and a negative error indicates insufficient margin that calls for a smaller adaptive factor. Conversely, a positive error indicates spare margin, which allows $\\lambda$ to recover toward one and restore tracking performance.")
P("Reducing and restoring the adaptive factor carry different risks, which depend on how quickly each change is made. A slow reduction leaves the loop exposed to instability for as long as the margin remains insufficient. Conversely, a fast recovery can raise $\\lambda$ back toward instability before the margin estimate settles after a reduction. The adaptive factor is therefore reduced and restored at different rates, depending on the sign of the margin error:")
E("lam", r"\lambda_{n+1}=\begin{cases}\lambda_n\exp(\kappa_{\mathrm{red}}e_n),&e_n<0,\\\lambda_n\exp(\kappa_{\mathrm{rec}}e_n),&e_n\ge0,\end{cases}\qquad\lambda_{n+1}\in[\lambda_{\mathrm{min}},1].",
  "λ_(n+1)={■(λ_n exp(κ_\"red\" e_n),&e_n<0,@λ_n exp(κ_\"rec\" e_n),&e_n≥0,)┤  λ_(n+1)∈[λ_\"min\",1].")
P("Here $\\kappa_{\\mathrm{red}}$ and $\\kappa_{\\mathrm{rec}}$ are the reduction and recovery gains. The adaptive factor keeps changing until the margin reaches the target or $\\lambda$ reaches one of its bounds. The lower bound $\\lambda_{\\mathrm{min}}$ is the smallest permitted factor, and the upper bound of one corresponds to the full controller output.")
P("The updated factor $\\lambda_{n+1}$ scales the controller output during the next update interval and also <span data-user-edit=''>affects</span> {eq:qmod}, {eq:rho}, {eq:bres} and {eq:b0}. Consequently, the next margin estimate already accounts for this adaptive controller update.")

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
<text x="475" y="259" style="font-size:15px;fill:#6b6b6b">Equations ({n:qobs})–({n:gdecay})</text>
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
<text x="475" y="543" style="font-size:15px;fill:#6b6b6b">Equation ({n:lam})</text>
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
    ("$\\eta_A$", "4.54", "Activity threshold relative to command noise, {eq:act}"),
    ("$\\ell_{\\mathrm{th}}$", "$10^{-3}$", "Input-leverage threshold, {eq:lev}"),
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
P("To obtain parameter values for the NCF OSI framework developed in Section 3.1, calibration is performed using numerical cases with known stability margins. In these cases, the estimated margin $b_{\\mathrm{OSI}}$ is compared with the independently computed true margin $b_{\\mathrm{NCF}}$ as the specimen changes.")
P("The true margin is obtained from the plants $H_0$ and $H_d$ identified experimentally in Section 2.3 at specimen stiffnesses of 7.20 and 5.38 MN/m, respectively. To prescribe the transition between these states, both plants receive the same command $v(t)$, and their outputs are mixed using a damage index $\\delta(t)\\in[0,1]$:")
E("mix", r"y(t)=\big[1-\delta(t)\big]\,y_0(t)+\delta(t)\,y_d(t),", "y(t)=[1−δ(t)] y_0 (t)+δ(t) y_d (t),")
P("Here, $y_0$ and $y_d$ are the outputs of $H_0$ and $H_d$, and $\\delta=0$ and $\\delta=1$ recover the initial and damaged states. At update $n$, holding $\\delta$ at its current value $\\delta_n$ makes this mixture equivalent to the plant $(1-\\delta_n)H_0+\\delta_nH_d$. The true margin is therefore calculated from the loop formed by this plant and the scaled controller $\\lambda_nC$:")
E("calmargin", r"\begin{array}{l}L_n(s)=\lambda_n C(s)\big[(1-\delta_n)H_0(s)+\delta_nH_d(s)\big],\\ b_{\mathrm{NCF},n}=b_{\mathrm{NCF}}(L_n).\end{array}",
  "L_n (s)=λ_n C(s)[(1−δ_n)H_0 (s)+δ_n H_d (s)],  b_(\"NCF\",n)=b_(\"NCF\") (L_n).")
P("The calibration cases are divided into two categories. In the first, the outer controller is kept fixed by setting $\\lambda=1$. Comparing $b_{\\mathrm{OSI}}$ with the true margin then assesses estimation accuracy for the chosen parameter set as the specimen changes. In the second category, the adaptive controller is active and $\\lambda$ is updated using the estimated margin. These cases assess its ability to hold the true margin near the target, which keeps the outer controller loop stable while maximizing tracking performance. Table 1 lists the parameter values adopted for the NCF OSI framework in this study.")
RAW('<figure class="table" id="tab1"><figcaption><b>Table 1.</b> Parameters of the NCF OSI and the adaptive controller.</figcaption><table>'
    + "<thead>" + trow(["Symbol", "Value", "Description"], "th") + "</thead><tbody>"
    + "".join(trow(r) for r in T1) + "</tbody></table></figure>")
P("Each category contains four 120 s cases that combine sudden or gradual damage with wideband or narrowband excitation. For sudden damage, $\\delta$ steps from zero to one at 40 s and returns to zero at 80 s. For gradual damage, $\\delta$ increases linearly from zero to one between 20 and 50 s and decreases to zero between 70 and 100 s. In both histories, the return to $\\delta=0$ emulates the stiffness recovery and tests whether the recovery update releases the remembered amplification.")
P("Both excitation bands use a band-limited white-noise reference $u(t)$ with an RMS of 0.15 mm. Displacement sensor noise with a standard deviation of 0.05 mm is added in every case, so output power is present at unexcited frequencies. Wideband excitation covers frequencies up to 80 Hz, including the 35–39 Hz range where the minimum margin was found in the experiments performed in Section 2.3. These cases test direct identification at those frequencies.")
P("Narrowband excitation covers only frequencies up to 10 Hz and leaves the 35–39 Hz frequencies unexcited. These cases therefore test output-power inference where direct identification cannot observe the change.")
P("The corresponding cases with $\\lambda$ fixed and active use the same reference and sensor-noise records, so their differences result from controller adaptation. Table 2 lists all eight cases.")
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
P("Two metrics summarize each case and are evaluated after the first 5 s of the record. The estimation error measures how closely the indicator follows the true margin over the $N$ evaluated updates of each case:")
E("err", r"e=\frac{1}{N}\sum_{n}\big|b_{\mathrm{OSI},n}-b_{\mathrm{NCF},n}\big|.",
  "e=1/N ∑_n |b_(\"OSI\",n)−b_(\"NCF\",n) |.")
P("The unsafe time $U$ is the percentage of updates with the true margin below the target:")
E("unsafe", r"U=100\,\frac{N_u}{N},", "U=100 N_u/N,")
P("where $N_u$ is the number of updates with $b_{\\mathrm{NCF},n}<b_{\\mathrm{tar}}$. The parameter values in Table 1 minimize the calibration cost")
E("cost", r"J=\bar{e}+\bar{U}/1000,", "J=ē+Ū/1000,")
P("where $\\bar{e}$ is the estimation error averaged over the eight cases and $\\bar{U}$ is the unsafe time averaged over the adaptive cases 5–8. The unsafe time of cases 1–4 is excluded because it does not depend on the parameters. The factor 1000 makes 1% of unsafe time count as much as an estimation error of 0.001.")
RAW('<figure id="fig_cal_fixed"><img src="figures/fig_calibration_fixed.png" alt="Calibration cases 1 to 4 with the adaptive factor fixed" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 6.</b> Calibration cases 1–4 with the adaptive factor fixed at one.</figcaption></figure>')
RAW('<figure id="fig_cal_adapt"><img src="figures/fig_calibration_adaptive.png" alt="Calibration cases 5 to 8 with the adaptive factor active" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 7.</b> Calibration cases 5–8 with the adaptive factor active.</figcaption></figure>')
P("The first subplot of each column in Figure 6 shows the command $v(t)$ and the measured displacement $y(t)$ under wideband or narrowband excitation. The second subplot shows the damage index $\\delta$, which mixes the initial plant $H_0$ at $\\delta=0$ with the damaged plant $H_d$ at $\\delta=1$. The third subplot compares the estimate $b_{\\mathrm{OSI}}$ with the true margin $b_{\\mathrm{NCF}}$ and the target $b_{\\mathrm{tar}}$, and ideally $b_{\\mathrm{OSI}}$ and $b_{\\mathrm{NCF}}$ coincide at every update. With $\\lambda=1$, the true margin falls from 0.59 in the initial state to 0.34 in the damaged state, below the target. It therefore stays below the target for 40.0 s under sudden damage and 33.9 s under gradual damage. In the wideband cases 1 and 2, the estimate follows both the drop and the return of the true margin. At the excited 35–39 Hz frequencies, this margin comes from direct identification, and its small scatter reflects the short windows of noisy measurements. In the narrowband cases 3 and 4, the estimate matches the true margin in the initial state but scatters more strongly after damage. These 35–39 Hz frequencies are unexcited, so the prior identification, which is exact for the initial plant, supplies the margin there before damage. Because the prior no longer matches the damaged plant, output-power inference then supplies this margin from output power that is mostly sensor noise.")
P("Figure 7 repeats these cases as cases 5–8 with the adaptive controller active, and the third subplot adds $\\lambda$ on the right axis. Ideally, $\\lambda$ stays at one in the initial state and, after damage, falls just enough to hold the true margin at the target. In the wideband cases 5 and 6, $\\lambda$ is about 0.8 during damage, and the true margin remains close to the target. In the narrowband cases 7 and 8, the more scattered estimate makes $\\lambda$ fluctuate between about 0.6 and 0.9. Because the recovery gain is smaller than the reduction gain, a low reading lowers $\\lambda$ more than an equally high reading raises it. The controller therefore becomes more conservative than in the wideband cases, and the true margin stays mostly above the target. After a sudden onset in cases 5 and 7, the true margin briefly drops to 0.34 until $\\lambda$ responds. For sudden damage, the time below the target falls from 40.0 s to 11.0 s in case 5 and 5.0 s in case 7. For gradual damage, it falls from 33.9 s to 4.8 s in case 6 and 3.0 s in case 8. These times show that the adaptive controller effectively keeps the true margin near or above the target for both excitation bands and damage histories.")

H1("4", "Experimental verification", "sec4")
P("The NCF OSI framework is verified in hybrid simulations of a three-story steel frame, with a column specimen in the setup of Section 2.2 as the physical substructure. Two tests under the same ground motion are compared, one with a fixed outer controller and one with the adaptive outer controller active.")

H2("4.1", "Reference structure and substructuring", "s41")
RAW('<figure id="fig_hs_sub"><img src="figures/fig_hs_substructuring.png" alt="Reference structure and its numerical and physical substructures" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 8.</b> Substructuring of the reference structure. (a) Reference structure, with the part of the first-story exterior column represented by the specimen in purple. (b) Numerical substructure and specimen, which exchange the displacement <i>d</i> and the measured force <i>f</i><sub>m</sub> at the interface.</figcaption></figure>')
P("The reference structure in Figure 8(a) is a three-story, three-bay steel moment frame with 3 m bays and rigid floor diaphragms. The floor masses are 20, 20 and 18 t, and Rayleigh damping gives a damping ratio of 3% in the first two modes. The specimen represents the lower 1 m of a first-story exterior column, and the rest of the frame forms the numerical substructure in Figure 8(b).")
P("A single actuator imposes only a lateral displacement on the specimen, so the interface should carry no bending moment. The story height is therefore chosen so that the first-mode equivalent floor forces produce zero moment in this column at the specimen height. The resulting story height of 2.1 m gives natural periods of 0.485, 0.134 and 0.065 s for the reference structure.")
P("The numerical substructure is modeled with linear Euler–Bernoulli frame elements, rigid beam-to-column connections and rotational springs at the column bases. The reference response for Section 4.5 is computed from the complete frame under the same ground motion.")

H2("4.2", "Ground motion and test implementation", "s42")
P("The numerical substructure is excited in both tests by the north–south component of the 1940 El Centro record analyzed by {citet:neumann}. The record is slowed by a time scale factor of 10. Time in the following figures is measured in the experiment from the start of the ground shaking.")
P("The outer controller $C(s)$ is a PID controller acting on the tracking error between the reference $u(t)$ and the measured displacement $y(t)$. The phase-lead compensator that turns $d(t)$ into $u(t)$ has the transfer function")
E("gt", r"G_T(s)=\frac{11.48\,s^{3}+1309\,s^{2}+6.992\times10^{5}\,s+1.551\times10^{7}}{s^{3}+932.4\,s^{2}+2.351\times10^{5}\,s+1.551\times10^{7}}.",
  "G_T (s)=(11.48 s^3+1309 s^2+6.992×10^5 s+1.551×10^7)/(s^3+932.4 s^2+2.351×10^5 s+1.551×10^7).")
P("In both tests, the NCF OSI runs at 2048 Hz and compares its estimate with the target margin $b_{\\mathrm{tar}}=0.4$. Its estimate updates the adaptive factor $\\lambda$ only in the test with the adaptive outer controller, and $\\lambda$ stays at one otherwise.")

H2("4.3", "Test with the fixed outer controller", "s43")
P("In this test, the ground motion is applied while the outer controller keeps its initial tuning. As the response grows, the concrete around the anchors is expected to crack, as in the identification tests of Section 2.2, and the base of the specimen to lose part of its rotational stiffness.")
P("Figure 9 shows the test with the fixed outer controller. The black dashed line is the desired displacement $d$ computed by the numerical substructure, the copper line is the command $v$ of the outer controller and the blue line is the measured displacement $y$. From 4.3 s, a growing oscillation appears in the desired displacement and the command, which reach 15.6 mm and 9.2 mm, respectively, while the measured displacement remains much smaller. The instability occurred when the measured displacement reached about 1.5 mm, close to the level at which the identical specimen in the adaptive test began to soften (Figure 11). The test was stopped at about 4.7 s, and the planned loading could not be completed.")
RAW('<figure id="fig_hs_unstable"><img src="figures/fig_hs_unstable.png" alt="Hybrid simulation with the fixed outer controller" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 9.</b> Hybrid simulation with the fixed outer controller: desired displacement <i>d</i>, command <i>v</i> and measured displacement <i>y</i>.</figcaption></figure>')

H2("4.4", "Test with the adaptive outer controller", "s44")
P("This test applies the same ground motion with the adaptive outer controller active. The specimen is again expected to degrade as the concrete around the anchors cracks. When the NCF OSI estimates a margin below the target, the adaptive controller is expected to reduce $\\lambda$ to restore the margin and to raise $\\lambda$ again when the margin recovers.")
P("Figure 10 shows the results of this test. The top subplot uses the lines of Figure 9, the middle subplot shows the measured force $f_m$ and the bottom subplot shows the adaptive factor $\\lambda$. During the shaking, $\\lambda$ varies between 0.24 and 1.0. The desired displacement reaches 12.2 mm and the measured force peaks at 13.3 kN, without any growing oscillation. As the response dies out near 300 s, $\\lambda$ rises to about 0.92. The adaptive outer controller therefore keeps the test stable, and the planned loading was completed.")
RAW('<figure id="fig_hs_completed"><img src="figures/fig_hs_completed.png" alt="Hybrid simulation with the adaptive outer controller active" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 10.</b> Hybrid simulation with the adaptive outer controller active. Top: desired displacement <i>d</i>, command <i>v</i> and measured displacement <i>y</i>. Middle: measured force <i>f</i><sub>m</sub>. Bottom: adaptive factor <i>λ</i>.</figcaption></figure>')
P("Figure 11 shows the measured force $f_m$ against the measured displacement $y$ of the specimen in this test. The specimen stiffness is about 3.4 kN/mm for displacements within ±1 mm and decreases to about 1.4 kN/mm beyond ±2.5 mm, which changes the dynamics of the outer controller loop during the test. The specimen regains some stiffness when it returns near its initial position. This stiffness recovery shows the importance of the recovery update in {eq:gdecay}, which releases the remembered amplification so that $\\lambda$ can rise again.")
RAW('<figure id="fig_hs_hyst"><img src="figures/fig_hs_hysteresis.png" alt="Force-displacement response of the specimen" style="width:50%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 11.</b> Measured force <i>f</i><sub>m</sub> against the measured displacement <i>y</i> of the specimen in the hybrid simulation with the adaptive outer controller.</figcaption></figure>')

H2("4.5", "Comparison with the reference structure", "s45")
P("A numerical representation of the specimen is required to compute the reference response after the anchorage becomes nonlinear. The force formulation used by {citet:gomaa} is calibrated to the measured force–displacement response in Figure 11. The model combines specimen inertia, an effective viscous term and the Bouc–Wen restoring force:")
E("bwforce", r"f_{\mathrm{mod}}=m_s\ddot y+c_s\dot y+f_{\mathrm{BW}}.",
  'f_("mod")=m_s ÿ+c_s ẏ+f_("BW").')
P("Here $m_s$ is the equivalent specimen mass and $c_s$ is the effective viscous coefficient. The fitted viscous term accounts for most of the width of the measured loops. The column remains elastic, and its base provides the nonlinear restoring force. The equivalent base deformation $w$ excludes the elastic cantilever deflection:")
E("bwseries", r"w=y-c_e f_{\mathrm{BW}},\qquad f_{\mathrm{BW}}=k_{\mathrm{BW}}[\rho w+(1-\rho)z].",
  'w=y−c_e f_("BW"),  f_("BW")=k_("BW") [ρw+(1−ρ)z].')
P("The elastic compliance is $c_e=L^3/(3EI)$, where $L$ is the specimen height and $EI$ is its flexural rigidity. The internal displacement $z$ follows the nondegrading Bouc–Wen equation:")
E("bwstate", r"\dot z=\dot w-\beta_b|\dot w|z|z|^{n-1}-\gamma_b\dot w|z|^n.",
  'ż=ẇ−β_b |ẇ|z|z|^(n−1)−γ_b ẇ|z|^n.')
P("Here $k_{\\mathrm{BW}}$ is the initial stiffness with respect to $w$, $\\rho$ is the residual stiffness ratio, $\\beta_b$ and $\\gamma_b$ control the loop shape, and $n$ controls the transition from the initial to the residual stiffness. Table 3 gives the model parameters. The mass is fixed from the pre-test identification and the elastic compliance is calculated from the column geometry. The Bouc–Wen coefficients and effective viscous coefficient are fitted to the measured force–displacement history. Energy-dependent strength and stiffness degradation are omitted. Calibration uses baseline-corrected displacement and force after a 10 Hz zero-phase low-pass filter, sampled at 64 Hz. The fitted parameters are fixed before calculating any comparison criterion.")
RAW('<figure class="table" id="tab_bw_parameters"><figcaption><b>Table 3.</b> Calibrated specimen model.</figcaption><table>'
    + '<thead>' + trow(['Parameter', 'Value', 'Unit', 'Description'], 'th') + '</thead><tbody>'
    + ''.join(trow(r) for r in [
        ('$k_{\\mathrm{BW}}$', '5.008', 'MN/m', 'Initial stiffness of the equivalent base deformation'),
        ('$\\rho$', '0.2323', '—', 'Residual stiffness ratio'),
        ('$n$', '1', '—', 'Transition exponent'),
        ('$\\beta_b$', '0.01129', 'm⁻¹', 'Bouc–Wen shape coefficient'),
        ('$\\gamma_b$', '1128.6', 'm⁻¹', 'Bouc–Wen shape coefficient'),
        ('$m_s$', '34.77', 'kg', 'Equivalent specimen mass from prior identification'),
        ('$c_s$', '35.95', 'kN·s/m', 'Effective viscous damping'),
        ('$c_e$', '4.285 × 10⁻⁸', 'm/N', 'Elastic cantilever compliance'),
    ]) + '</tbody></table></figure>')
P("Figure 12 compares the measured force, shown by the purple line, with the model prediction, shown by the dashed green line. The left subplot shows the force–displacement loops and the right subplot shows the force histories. Evaluating the fixed model on the original 2048 Hz sampling grid gives a force RMSE of 0.270 kN and $R^2=0.991$. The model gives 223.17 J of work over the record, compared with 223.18 J measured.")
RAW('<figure id="fig_boucwen_fit"><img src="figures/fig_boucwen_fit.png" alt="Measured and modeled specimen hysteresis and force histories" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 12.</b> Filtered measured specimen force–displacement response and calibrated model prediction.</figcaption></figure>')
P("In the reference frame, the calibrated restoring force acts through the base moment $M_b=L f_{\\mathrm{BW}}$ and base rotation $\\theta_b=w/L$. The identified mass and damping act at the actuator control point. The other frame members and base connections retain their values from Section 4.1. The complete reference frame is driven by the same ground motion with these parameters fixed.")
P("The comparison uses the nine criteria of {citet:gomaa}, adapting the floor-response criteria to the present substructuring. $J_1$ is the actuator tracking delay obtained from cross-correlation between the desired displacement $d$ and measured displacement $y$, with a positive value indicating that $y$ lags $d$. The normalized RMS and peak tracking errors are")
E("jtracking", r"J_2=100\frac{\|y-d\|_2}{\|d\|_2},\qquad J_3=100\frac{\max|y-d|}{\max|d|}.",
  'J_2=100 (‖y−d‖_2)/(‖d‖_2),  J_3=100 ("max" |y−d|)/("max" |d|).')
P("The measured displacement is at the mid-column interface. The floor-response criteria therefore compare the numerical-substructure response at all three floors with the reference, replacing the measured first-floor response used in {citet:gomaa}. For floor $i=1,2,3$, the normalized RMS and peak response errors are")
E("jfloor", r"J_{i+3}=100\frac{\|x_{i,n}-x_{i,r}\|_2}{\|x_{i,r}\|_2},\qquad J_{i+6}=100\frac{\max|x_{i,n}-x_{i,r}|}{\max|x_{i,r}|}.",
  'J_(i+3)=100 (‖x_(i,n)−x_(i,r)‖_2)/(‖x_(i,r)‖_2),  J_(i+6)=100 ("max" |x_(i,n)−x_(i,r)|)/("max" |x_(i,r)|).')
P("Here $x_{i,n}$ is the numerical-substructure floor response and $x_{i,r}$ is the corresponding reference response. The errors are evaluated on the original common time grid without shifting either response. Table 4 reports all nine criteria.")
RAW('<figure class="table" id="tab_comparison_metrics"><figcaption><b>Table 4.</b> Tracking and reference-response criteria.</figcaption><table>'
    + '<thead>' + trow(['Criterion', 'Description', 'Value', 'Unit'], 'th') + '</thead><tbody>'
    + ''.join(trow(r) for r in [
        ('$J_1$', 'Actuator tracking delay', '93.26', 'ms'),
        ('$J_2$', 'Actuator RMS tracking error', '47.31', '%'),
        ('$J_3$', 'Actuator peak tracking error', '76.83', '%'),
        ('$J_4$', 'Floor 1 RMS error', '14.09', '%'),
        ('$J_5$', 'Floor 2 RMS error', '13.95', '%'),
        ('$J_6$', 'Floor 3 RMS error', '14.14', '%'),
        ('$J_7$', 'Floor 1 peak error', '12.32', '%'),
        ('$J_8$', 'Floor 2 peak error', '10.26', '%'),
        ('$J_9$', 'Floor 3 peak error', '9.97', '%'),
    ]) + '</tbody></table></figure>')
P("Figure 13 compares the hybrid simulation, shown by the solid blue line, with the reference frame, shown by the dashed green line. The three subplots show the first, second and third floor displacements. The floor-response correlations are 0.992, 0.991 and 0.991. The normalized RMS errors range from 13.95% to 14.14%, and the peak errors range from 9.97% to 12.32%.")
RAW('<figure id="fig_hs_reference"><img src="figures/fig_hs_reference_boucwen.png" alt="Floor displacements of the hybrid simulation and calibrated Bouc–Wen reference structure" style="width:100%;max-width:100%;display:block;margin:0 auto;background:#fff"/><figcaption><b>Figure 13.</b> Hybrid simulation and calibrated full-frame reference floor displacements.</figcaption></figure>')
P("The measured actuator displacement lags the desired displacement by 93.3 ms. Its normalized RMS and peak tracking errors are 47.3% and 76.8%. The framework enabled completion of the planned nonlinear hybrid simulation without a growing oscillation, with floor-response RMS errors below 14.2%.")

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
    'wallace2005stability': ('Wallace et al.', '2005', 'Wallace, M. I., Sieber, J., Neild, S. A., Wagg, D. J., and Krauskopf, B. (2005), “Stability analysis of real-time dynamic substructuring using delay differential equation models,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 34(15), 1817–1832. DOI: 10.1002/eqe.513'),
    'maghareh2014switch': ('Maghareh et al.', '2014', 'Maghareh, A., Dyke, S. J., Prakash, A., and Rhoads, J. F. (2014), “Establishing a stability switch criterion for effective implementation of real-time hybrid simulation,” <i>Smart Structures and Systems</i>, 14(6), 1221–1245. DOI: 10.12989/sss.2014.14.6.1221'),
    'maghareh2017psi': ('Maghareh et al.', '2017', 'Maghareh, A., Dyke, S., Rabieniaharatbar, S., and Prakash, A. (2017), “Predictive stability indicator: a novel approach to configuring a real-time hybrid simulation,” <i>Earthquake Engineering &amp; Structural Dynamics</i>, 46(1), 95–116. DOI: 10.1002/eqe.2775'),
    'gao2019stability': ('Gao and You', '2019', 'Gao, X. S., and You, S. (2019), “Dynamical stability analysis of MDOF real-time hybrid system,” <i>Mechanical Systems and Signal Processing</i>, 133, 106261. DOI: 10.1016/j.ymssp.2019.106261'),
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
