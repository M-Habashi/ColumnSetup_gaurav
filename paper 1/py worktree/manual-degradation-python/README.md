# Manual-degradation Case II reproduction

This isolated Python experiment uses the same fifth-order actuator/specimen
plant and Controller A PI definition as the stability-analysis MATLAB files.
The numerical-substructure displacement is prescribed from the bounded Case I
record, so feedback force does not change it. Bouc-Wen is intentionally absent.

Run:

```powershell
python simulate_manual_case_ii.py
```

Two stiffness histories are evaluated:

1. The archived Case II manual profile, which falls from 1.0 to 0.5.
2. The same profile shape and timing extended to 0.2, so it crosses the
   prescribed controller-instability boundary near alpha = 0.23.

The comparison is deliberate: it separates the analytical controller/plant
instability from the additional feedback coupling that caused the archived
full-benchmark Case II to diverge even though its alpha stopped at 0.5.
