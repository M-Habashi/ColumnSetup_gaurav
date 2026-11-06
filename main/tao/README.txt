TAO - standalone virtual hybrid simulation of the sp2 test 2 setup

Open simulate_tao.m and press Run. Needs Control System and Signal Processing
Toolboxes. The folder is self-contained; copy it anywhere.

Output: a response figure and COMPLETED with the NCF and J tables, or
UNSTABLE (outer or coupled loop has a pole outside the unit circle).
Tests:  runtests('tao_tests')  - run after every change.

Files
  simulate_tao.m   settings (stiffness_scale, intensity) and run
  tao_model.m      builds the loop, simulates, computes NCF and J
  tao_plot.m       response figure
  tao_tests.m      3 regression cases (nominal, 2x stiffness, 0.5x unstable)

Input blocks (one struct named block per file)
  earthquake.mat           El Centro time [s], ag [m/s^2], unscaled
  fem_numerical.mat        numerical FEM M/K/C and interface DOF
  fem_reference.mat        full/reference FEM M/K/C and control-point map
  phase_lead.mat           lead + notch, Tustin
  outer_controller.mat     digital PID, Forward Euler
  parametric_transfer.mat  physical transfer-system coefficients
  specimen.mat             feedback spring (sp1_5000) and transfer specimen (sp2)
  simulation_config.mat    dt, time scale, force sign

stiffness_scale multiplies both specimen stiffnesses; everything else is fixed.
Linear model: no hysteresis, saturation, noise, or OSI/auth logic.

NCF margin = min |1+L|/sqrt(2(1+|L|^2)) over 0.1-80 Hz, for
  numerical loop  L = -FEM(fm->dd)*k*lead*T,  T = feedback(PID*H, 1)
  outer loop      L = PID*H
J1 delay [ms], J2/J3 tracking RMS/peak error [%], J4-J6 floor RMS error vs
full FEM [%], J7 interface NMSE vs full FEM [%]; dm low-passed at 20 Hz.
