# Interactive Python Article 2 clone

This is a standalone clone of Article 2 with a dockable parameter studio. It
does not change the published report in `../technical-report`.

Start it from this directory:

```powershell
python serve_studio.py
```

The server opens `http://127.0.0.1:8021/`. Do not use a generic static HTTP
server: plot updates require the local `/api/simulate` Python endpoint.

Editable parameters:

- initial stiffness `k0`;
- Bouc-Wen `alpha`, `beta`, `gamma`, and `n`;
- NCF trigger `b_th`;
- permanent A-to-B controller blend rate.

All three degradation coefficients remain zero. The reset state is the
documented report baseline. Edited cyclic force histories are evaluated from
the Bouc-Wen recurrence in Python. The Controller-A-held Case II response is a
true causal integration of the PI controller, inner displacement feedback,
servo valve, actuator force, specimen displacement/velocity, and Bouc-Wen
state. The switched hybrid history still uses the calibrated report-case
reduced-order backbone and remains exploratory rather than a replacement for
the complete Simulink model.

The panel can be closed, docked to the report's right rail, or undocked and
dragged within the browser window. Input changes are debounced and update the
SVG plots without reloading the page.
