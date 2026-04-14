#!/usr/bin/env python3
"""
Example 2: OMEGA v1.0 Simulation

Demonstrates running a complete simulation with multiple steps.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import (
    OmegaState, OmegaCore, HealthIndex, 
    BreathingThreshold, UASController, EnvironmentSimulator
)


def main():
    print("=" * 60)
    print("ENTRO-OMEGA Example 2: Full Simulation")
    print("=" * 60)
    
    # Initialize components
    core = OmegaCore(theta_base=0.55, gamma=0.40, delta=0.15)
    health = HealthIndex()
    threshold = BreathingThreshold(theta_base=0.55, gamma=0.40, delta=0.15)
    uas = UASController(alpha=[1.0]*5, beta=[0.8]*5)
    sim = EnvironmentSimulator(env_type="OmniScrape")
    
    # Target steady state
    steady_state = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
    core.set_steady_state(steady_state)
    
    # Store initial state for convergence
    initial_state = sim.get_state()
    core.set_initial_state(initial_state)
    
    # Simulation parameters
    steps = 100
    history = []
    
    print(f"\n🔬 Running simulation for {steps} steps...")
    print("-" * 60)
    
    for step in range(steps):
        omega = sim.get_state()
        
        # Compute health and threshold
        H = health.compute(omega)
        theta_val = threshold.compute(H)
        theta = [theta_val] * 5
        
        # Compute control
        control = uas.compute(omega, theta, steady_state)
        
        # Apply control and step environment
        sim.step(control)
        
        # Store history
        history.append({
            'step': step,
            'omega': omega,
            'H': H,
            'theta': theta_val
        })
        
        # Print progress every 20 steps
        if step % 20 == 0:
            print(f"  Step {step:3d}: H={H:.4f}, ρ={omega.rho:.3f}, N={omega.N:.3f}")
    
    # Calculate final metrics
    final_omega = sim.get_state()
    final_H = health.compute(final_omega)
    collapse_count = sim.get_collapse_count()
    
    print("-" * 60)
    print(f"\n📊 Simulation Results:")
    print(f"   Final Health Index:     {final_H:.4f}")
    print(f"   Final Omega State:      [{final_omega.rho:.3f}, {final_omega.P:.3f}, {final_omega.G:.3f}, {final_omega.Q:.3f}, {final_omega.N:.3f}]")
    print(f"   Collapse Events:        {collapse_count}")
    print(f"   System Status:          {'✅ STABLE' if collapse_count == 0 else '❌ COLLAPSED'}")
    
    # Convergence analysis
    if hasattr(core, 'convergence_index_fixed'):
        conv = core.convergence_index_fixed(final_omega)
        print(f"   Convergence Index:      {conv:.6f}")


if __name__ == "__main__":
    main()
