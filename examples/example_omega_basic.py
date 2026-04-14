#!/usr/bin/env python3
"""
Example 1: Basic OMEGA v1.0 Usage

Demonstrates initialization and single step of OMEGA engine.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import OmegaState, OmegaCore, HealthIndex, BreathingThreshold, UASController


def main():
    print("=" * 60)
    print("ENTRO-OMEGA Example 1: Basic Usage")
    print("=" * 60)
    
    # 1. Create Omega State (current system state)
    omega = OmegaState(
        rho=0.35,   # Dissipation index (0-1, lower is better)
        P=0.55,     # Pulse phase (0-1, ~0.5 is optimal)
        G=0.72,     # Ghost recall fidelity (0-1, higher is better)
        Q=0.08,     # Quantum collapse probability (0-1, lower is better)
        N=0.68      # Network coherence (0-1, higher is better)
    )
    
    print(f"\n📊 Initial Omega State:")
    print(f"   ρ (Dissipation):     {omega.rho}")
    print(f"   P (Pulse phase):     {omega.P}")
    print(f"   G (Ghost fidelity):  {omega.G}")
    print(f"   Q (Quantum prob):    {omega.Q}")
    print(f"   N (Network coh):     {omega.N}")
    
    # 2. Compute Health Index
    health = HealthIndex()
    H = health.compute(omega)
    print(f"\n💚 Health Index H(t): {H:.4f}")
    
    # 3. Compute Breathing Threshold
    threshold = BreathingThreshold(theta_base=0.55, gamma=0.40, delta=0.15)
    theta = threshold.compute(H)
    print(f"🎯 Breathing Threshold θ(t): {theta:.4f}")
    
    # 4. Compute UAS Control
    uas = UASController(alpha=[1.0]*5, beta=[0.8]*5)
    steady_state = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
    control = uas.compute(omega, [theta]*5, steady_state)
    
    print(f"\n🎮 UAS Control Vector:")
    for i, u in enumerate(control):
        print(f"   u[{i}]: {u:.4f}")
    
    # 5. Interpret results
    print(f"\n📈 Interpretation:")
    if H > 0.85:
        print("   ✅ System is HEALTHY - Good stability margin")
    elif H > 0.70:
        print("   ⚠️ System is WARNING - Monitor closely")
    else:
        print("   🔴 System is CRITICAL - Immediate action required")
    
    if omega.rho > 0.7:
        print("   ⚠️ High dissipation detected - Risk of collapse")
    if omega.Q > 0.3:
        print("   ⚠️ Elevated collapse probability - Quantum sensor active")
    if omega.N < 0.5:
        print("   ⚠️ Low network coherence - Desynchronization risk")


if __name__ == "__main__":
    main()
