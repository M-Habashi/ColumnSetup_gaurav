TAO - standalone SP2 test 2 virtual hybrid simulation

Run simulate_tao.m in MATLAB. Requires Control System Toolbox; no Simulink,
hardware, project helpers, external data files, or network connection.
Copy this entire folder anywhere to use it independently.

Each input MAT file contains one struct named block:
  earthquake.mat           Unscaled El Centro record, time [s], ag [m/s^2].
  fem_numerical.mat        Numerical-substructure M/K, interface DOFs and C.
  fem_reference.mat        Complete reference M/K/C and control-point mapping.
  phase_lead.mat           Saved sp2_sat lead AND notch; Tustin discretization.
  outer_controller.mat     Digital PID, filter N, gain scale, Forward Euler.
  parametric_transfer.mat  Physical analog transfer-system coefficients.
  specimen.mat             Specimen parameters for both saved model roles.
  blackbox_transfer.mat    Fixed fitted H_dc_dm for the VHS comparison.
  simulation_config.mat   Sample interval, excitation scaling and force sign.

Source: saved_results/tests/sp2_or/SP2_HS.mat (report label sp2_test2).
Transfer models: sp2_2_20260728_233103.mat. Phase lead is recovered from the
embedded sp2_sat.mat data. All required values are copied into this folder;
the original files and their old absolute paths are not used at runtime.

Default excitation: intensity 1, time scale 10, 2048 Hz, 411.8 s.
These are the saved test settings. Current vHS.m defaults to intensity 0.025;
set intensity_factor = 0.025 in simulate_tao.m to use that amplitude instead.
The VHS equations and all comparison settings are otherwise identical.

The outer controller here is the digital PID around H_dc_dm. The analog PI
coefficients Kp/Ki belong to the physical transfer model, not this digital PID.
As in current vHS.m, this is a LINEAR model: force feedback is fm = k*dm.
It does not recreate physical hysteresis, saturation, noise, actuator limits,
adaptive OSI/auth protection, or pause events from the actual experiment.
Structural damping is included in both FEM blocks.

Specimen roles are deliberately preserved:
  block.feedback: sp1_5000.mat, used for the VHS force-feedback spring.
  block.transfer: sp2.mat, used when identifying the physical transfer system.
The names differ in the saved experiment; silently replacing either would
change the baseline. Edit either struct in specimen.mat to change its values.
The script's stiffness_scale multiplies BOTH stiffness values, and the
physical transfer function is rebuilt from its equations on every run.
Mass and damping stay fixed. The black-box fit and reference FEM stay fixed.
For degraded cases, the black-box comparison is a fixed-transfer surrogate,
not an independently identified degraded actuator model.

tao_simulate.m assembles the discrete Newmark/lead/PID/plant feedback system
and evaluates it with lsim. It accounts for current-step force feedthrough
and the same sample timing as vHS.m, including the first all-zero sample.
vhs_reference.m is a frozen copy of the current vHS.m response engine and
its local helpers. It independently checks the assembled black-box response
using the original sample-by-sample algorithm. No original script is modified.

simulate_tao.m returns result in the workspace and saves results/simulation.mat
(one top-level result struct), comparison.csv, replication_check.csv and a
response plot. Results are generated outputs and can be deleted/regenerated.
Relative_RMS_percent = 100 * RMS(current-baseline) / RMS(baseline).
The parametric comparison uses the black-box simulation as baseline; the
replication check uses the frozen original VHS recurrence as baseline.
Commands and measured displacement are mm; floor responses are stored in m
and converted to mm in the comparison tables. Force is N.
