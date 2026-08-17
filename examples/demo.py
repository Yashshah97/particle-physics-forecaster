"""Demo for Particle Physics Forecasting Model."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import particle_physics_forecaster

print("Particle Physics Forecasting Model", "v" + particle_physics_forecaster.__version__)
print("modules:", [m for m in dir(particle_physics_forecaster) if not m.startswith('_')])
