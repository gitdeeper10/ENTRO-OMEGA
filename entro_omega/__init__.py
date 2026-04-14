"""
ENTRO-OMEGA (E-LAB-10)
Grand Unification of Informational Entropy: Building the Ultimate Self-Sustaining Engine

Author: Samir Baladi
DOI: 10.5281/zenodo.[E-LAB-10-DOI]
License: MIT
"""

__version__ = "1.0.0"
__doi__ = "10.5281/zenodo.[E-LAB-10-DOI]"
__author__ = "Samir Baladi"

__all__ = [
    "OmegaState",
    "OmegaCore",
    "HealthIndex",
    "BreathingThreshold",
    "UASController",
    "EnvironmentSimulator",
    "run_simulation",
    "print_simulation_results",
    "mean",
    "std"
]

from .omega_core import OmegaState, OmegaCore
from .health import HealthIndex
from .threshold import BreathingThreshold
from .uas import UASController
from .utils import (
    EnvironmentSimulator,
    run_simulation,
    print_simulation_results,
    mean,
    std
)

from .stability import StabilityAnalyzer, prove_iss_theorem

__all__.extend(["StabilityAnalyzer", "prove_iss_theorem"])
