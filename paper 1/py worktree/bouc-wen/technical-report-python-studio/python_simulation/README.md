# Python-only Article 2 simulation

This directory rebuilds every simulation-driven plot in Article 2 without
opening MATLAB or Simulink.

From the `py worktree` root, run:

```powershell
python bouc-wen\technical-report\python_simulation\build_python_report.py
```

The command performs three Python-only steps:

1. `simulate_hybrid_report.py` evaluates the scheduled reference, the
   Controller-A-held case, and the permanently latched A-to-B case. It reads
   only `ElCentroAccelNoScaling.mat` and `python_hybrid_surrogate.npz`.
2. `../build_cyclic_protocol.py` evaluates the AISC displacement protocol and
   the fixed non-degrading Bouc-Wen recurrence.
3. `validate_python_replication.py` compares all displayed series with frozen
   reference JSON files using a 5% error gate.

The switched hybrid simulator is a deterministic reduced-order replica
calibrated to the nominal El Centro report cases. The Controller-A-held Case II
plot instead uses `true_closed_loop.py` to integrate the controller, servo,
actuator, specimen, and Bouc-Wen states causally. Neither path is presented as
a general replacement for `vRTHS_2024.slx` under new earthquakes, structures,
or controller designs.

`calibrate_hybrid_surrogate.py` is the one-time provenance step that generated
the committed coefficient file from archived Simulink evidence. Normal report
generation does not run it and does not read a Simulink result file.

Generated report data:

- `../data/bouc-wen-comparison.json`
- `../data/bouc-wen-cyclic-protocol.json`
- `../data/python-replication-validation.json`

Frozen comparison evidence:

- `../data/bouc-wen-comparison-simulink-reference.json`
- `../data/bouc-wen-cyclic-protocol-simulink-reference.json`
