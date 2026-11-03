TAO - standalone virtual hybrid simulation

Open simulate_tao.m in MATLAB and press Run.
Requires Control System Toolbox and Signal Processing Toolbox.
No Simulink, hardware connection, project helpers, or external data is used.
Copy this whole folder to the other machine. All file locations are resolved
from the script's own folder; no fixed or stored absolute paths are required.

The run shows one figure and prints only:
  COMPLETED, then a table of two NCF margins and a table of J1-J7; or
  UNSTABLE, with no NCF/J tables and no unstable time-history integration.
COMPLETED means both modeled closed loops are stable and the simulation
finished. It is not a statement about physical-test limits.
The result struct remains in the MATLAB workspace. No output files are
written automatically. J values and NCF values are reported, not plotted.

The script's stiffness_scale multiplies both specimen stiffness values.
Mass, damping, digital PID and phase lead stay fixed. The full/reference FEM
also stays fixed. Set intensity_factor to a number to override the saved
excitation intensity, or leave [] to use simulation_config.mat.
Defaults: stiffness_scale 1, intensity 1, time scale 10, sample rate 2048 Hz.

Each input MAT file contains one struct named block:
  earthquake.mat           Unscaled El Centro time [s] and ag [m/s^2].
  fem_numerical.mat        Numerical FEM M/K/C and interface definition.
  fem_reference.mat        Full/reference FEM M/K/C and control-point mapping.
  phase_lead.mat           Lead plus notch, discretized using Tustin.
  outer_controller.mat     Digital PID with Forward Euler integration/filter.
  parametric_transfer.mat  Physical transfer-system coefficients.
  specimen.mat             Feedback-spring and transfer-model specimen data.
  simulation_config.mat   Sample interval, excitation scaling and force sign.

Saved specimen roles are preserved:
  block.feedback uses sp1_5000 parameters for fm = k*dm.
  block.transfer uses sp2 parameters inside the physical transfer system.
The physical transfer function is rebuilt with the scaled specimen stiffness.
This is a linear model; it does not include specimen hysteresis, saturation,
noise, adaptive OSI/auth protection, or physical-test pause events.

NCF margins: numerical loop -num*k*G_T*T and outer-controller loop PID*H,
where T = feedback(PID*H,1). The loop-only normalized distance is
abs(1+L)/sqrt(2*(1+abs(L)^2)), minimized on 10,000 logarithmic frequencies
from 0.1 to 80 Hz. Margins are computed only after BOTH loops pass stability.
J1 is tracking delay [ms]. J2/J3 are tracking RMS/peak error [%].
J4-J6 are floor-response RMS errors against the full FEM [%].
J7 is interface displacement NMSE against the full FEM [%].
J metrics use the 20 Hz, sixth-order zero-phase filter on measured dm.
Commands and measured displacement are mm; stored floor response is m;
force is N, mass kg, stiffness N/m, and damping N*s/m.
