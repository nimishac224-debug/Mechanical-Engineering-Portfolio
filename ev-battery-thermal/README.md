# EV battery cooling sensitivity
Lumped single-cell energy balance C dT/dt = Q - hA(T-Ta). Assumptions: constant heat generation 8 W, thermal capacitance 450 J/K, area 0.025 m², ambient 25°C. Compare convection coefficients, not actual cooling hardware. Explicit Euler with 1 s step; analytical solution used to verify numerical accuracy. No CFD or experimental validation claimed. Run `python build.py` from root to generate the temperature plot.
Interview: explain convection, thermal time constant and lumped-model limitations.
