#!/usr/bin/env python3
"""
Example 4: Health Monitoring Dashboard

Demonstrates real-time health monitoring and threshold adaptation.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import OmegaState, HealthIndex, BreathingThreshold


def main():
    print("=" * 60)
    print("ENTRO-OMEGA Example 4: Health Monitoring")
    print("=" * 60)
    
    health = HealthIndex(weights=[0.2, 0.2, 0.2, 0.2, 0.2])
    threshold = BreathingThreshold(theta_base=0.55, gamma=0.40, delta=0.15)
    
    # Simulate different system states
    test_states = [
        ("Healthy", OmegaState(rho=0.15, P=0.65, G=0.92, Q=0.02, N=0.88)),
        ("Moderate", OmegaState(rho=0.35, P=0.55, G=0.78, Q=0.08, N=0.72)),
        ("Stressed", OmegaState(rho=0.55, P=0.45, G=0.62, Q=0.15, N=0.58)),
        ("Critical", OmegaState(rho=0.78, P=0.32, G=0.45, Q=0.28, N=0.38)),
        ("Collapsing", OmegaState(rho=0.92, P=0.21, G=0.28, Q=0.45, N=0.22))
    ]
    
    print("\n📊 Health Monitoring Results:")
    print("-" * 70)
    print(f"{'State':<12} {'ρ':<6} {'P':<6} {'G':<6} {'Q':<6} {'N':<6} {'H':<8} {'θ':<8} {'Status':<10}")
    print("-" * 70)
    
    for name, omega in test_states:
        H = health.compute(omega)
        theta = threshold.compute(H)
        
        if H >= 0.85:
            status = "🟢 HEALTHY"
        elif H >= 0.70:
            status = "🟡 WARNING"
        elif H >= 0.50:
            status = "🟠 STRESSED"
        else:
            status = "🔴 CRITICAL"
        
        print(f"{name:<12} {omega.rho:<6.2f} {omega.P:<6.2f} {omega.G:<6.2f} {omega.Q:<6.2f} {omega.N:<6.2f} {H:<8.3f} {theta:<8.3f} {status:<10}")
    
    print("-" * 70)
    print("\n💡 Interpretation:")
    print("   • H > 0.85: Normal operation, low threshold (tight control)")
    print("   • H < 0.70: Elevated risk, threshold increases (more tolerant)")
    print("   • θ increases as health degrades - automatic adaptation")


if __name__ == "__main__":
    main()
