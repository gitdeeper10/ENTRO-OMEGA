"""
ENTRO-OMEGA (E-LAB-10) - Utilities Module
Simulation and metrics for OMEGA v1.0

Author: Samir Baladi
DOI: 10.5281/zenodo.[E-LAB-10-DOI]
"""

import math
import random
from typing import Dict, List, Optional, Tuple
from .omega_core import OmegaCore, OmegaState
from .health import HealthIndex
from .threshold import BreathingThreshold
from .uas import UASController


class EnvironmentSimulator:
    """Synthetic environment simulator for OMEGA v1.0 testing"""
    
    def __init__(self, env_type: str = "OmniScrape", seed: int = None):
        self.env_type = env_type
        if seed:
            random.seed(seed)
        
        # Environment parameters
        if env_type == "OmniScrape":
            self.burst_rate = 0.15
            self.noise_std = 0.08
            self.collapse_threshold = 0.85
        elif env_type == "PolyLLM":
            self.burst_rate = 0.10
            self.noise_std = 0.06
            self.collapse_threshold = 0.80
        else:  # HybridEdge
            self.burst_rate = 0.20
            self.noise_std = 0.10
            self.collapse_threshold = 0.88
        
        self.omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        self.step_count = 0
        self.collapse_count = 0
    
    def _gaussian_noise(self) -> float:
        u1 = random.random()
        u2 = random.random()
        z = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
        return z * self.noise_std
    
    def step(self, control: List[float]) -> OmegaState:
        """Apply control and evolve environment"""
        self.step_count += 1
        
        # Apply control to components
        self.omega.rho += control[0] + self._gaussian_noise() * 0.1
        self.omega.P += control[1] + self._gaussian_noise() * 0.05
        self.omega.G += control[2] + self._gaussian_noise() * 0.05
        self.omega.Q += control[3] + self._gaussian_noise() * 0.08
        self.omega.N += control[4] + self._gaussian_noise() * 0.06
        
        # Burst overload
        if random.random() < self.burst_rate:
            self.omega.rho += 0.3
            self.omega.Q += 0.2
        
        # Clamp to [0, 1]
        self.omega.rho = max(0.0, min(1.0, self.omega.rho))
        self.omega.P = max(0.0, min(1.0, self.omega.P))
        self.omega.G = max(0.0, min(1.0, self.omega.G))
        self.omega.Q = max(0.0, min(1.0, self.omega.Q))
        self.omega.N = max(0.0, min(1.0, self.omega.N))
        
        # Check collapse
        if self.omega.rho >= self.collapse_threshold and self.omega.N < 0.30:
            self.collapse_count += 1
        
        return self.omega
    
    def get_state(self) -> OmegaState:
        return self.omega
    
    def get_collapse_count(self) -> int:
        return self.collapse_count
    
    def reset(self):
        self.omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        self.step_count = 0
        self.collapse_count = 0


def mean(values: List[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def std(values: List[float]) -> float:
    if len(values) < 2:
        return 0.0
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / (len(values) - 1)
    return math.sqrt(variance)


def run_simulation(
    steps: int = 1000,
    env_type: str = "OmniScrape",
    theta_base: float = 0.55,
    gamma: float = 0.40,
    delta: float = 0.15
) -> Dict:
    """Run OMEGA v1.0 simulation"""
    
    # Initialize components
    health_idx = HealthIndex()
    threshold = BreathingThreshold(theta_base, gamma, delta)
    uas = UASController()
    sim = EnvironmentSimulator(env_type)
    
    # Target steady state (Absolute Steady State)
    steady_state = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
    
    # History
    omega_history = []
    health_history = []
    control_history = []
    
    for _ in range(steps):
        omega = sim.get_state()
        
        # Compute health index
        H = health_idx.compute(omega)
        
        # Compute breathing threshold
        theta = [threshold.compute(H)] * 5
        
        # Compute UAS control
        control = uas.compute(omega, theta, steady_state)
        
        # Apply control
        sim.step(control)
        
        # Record history
        omega_history.append(omega)
        health_history.append(H)
        control_history.append(control)
    
    # Calculate metrics
    collapse_count = sim.get_collapse_count()
    final_omega = sim.get_state()
    mean_health = mean(health_history[-200:])
    
    return {
        'env_type': env_type,
        'steps': steps,
        'collapse_count': collapse_count,
        'collapse_rate': collapse_count / steps * 100,
        'final_omega': final_omega.to_array(),
        'mean_health': mean_health,
        'theta_bounds': threshold.get_bounds(),
        'control_effort': mean([abs(c[0]) for c in control_history[-200:]])
    }


def print_simulation_results(results: Dict) -> None:
    """Pretty print simulation results"""
    print("\n" + "=" * 60)
    print(f"ENTRO-OMEGA Simulation Results - {results['env_type']}")
    print("=" * 60)
    print(f"Steps:           {results['steps']}")
    print(f"Collapse Count:  {results['collapse_count']}")
    print(f"Collapse Rate:   {results['collapse_rate']:.2f}%")
    print(f"Mean Health:     {results['mean_health']:.4f}")
    print(f"Final Omega:     [{', '.join([f'{x:.3f}' for x in results['final_omega']])}]")
    print(f"Control Effort:  {results['control_effort']:.4f}")
    print("=" * 60)

# ============================================
# Validation Layer - Experiment Tables
# ============================================

def run_validation_experiment(
    steps: int = 1000,
    env_type: str = "OmniScrape",
    controller_type: str = "adaptive"
) -> Dict:
    """
    Run validation experiment with different controller types
    
    controller_type:
    - "none": No control
    - "fixed": Fixed UAS (no threshold adaptation)
    - "adaptive": Full OMEGA v1.0 (adaptive threshold)
    """
    
    from .omega_core import OmegaCore, OmegaState
    from .health import HealthIndex
    from .threshold import BreathingThreshold
    from .uas import UASController
    
    # Initialize components
    health = HealthIndex()
    uas = UASController()
    sim = EnvironmentSimulator(env_type)
    
    # Target steady state
    steady_state = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
    
    # History
    omega_history = []
    health_history = []
    lyapunov_history = []
    collapse_detected = False
    
    for step in range(steps):
        omega = sim.get_state()
        
        if controller_type == "none":
            # No control
            control = [0.0, 0.0, 0.0, 0.0, 0.0]
            
        elif controller_type == "fixed":
            # Fixed threshold (no adaptation)
            theta = [0.55, 0.55, 0.55, 0.55, 0.55]
            control = uas.compute(omega, theta, steady_state)
            
        else:  # "adaptive" - Full OMEGA
            H = health.compute(omega)
            threshold = BreathingThreshold()
            theta = [threshold.compute(H)] * 5
            control = uas.compute(omega, theta, steady_state)
        
        # Apply control
        sim.step(control)
        
        # Record
        omega_history.append(omega)
        health_history.append(health.compute(omega))
        
        # Check collapse
        if omega.rho >= 0.85 and omega.N < 0.30:
            collapse_detected = True
    
    return {
        'controller_type': controller_type,
        'env_type': env_type,
        'steps': steps,
        'collapse_detected': collapse_detected,
        'collapse_count': sim.get_collapse_count(),
        'final_omega': sim.get_state().to_array(),
        'mean_health': mean(health_history[-200:]) if health_history else 0.0,
        'stability': not collapse_detected
    }


def print_validation_table(results_list: List[Dict]) -> None:
    """Print validation results as a formatted table"""
    print("\n" + "=" * 80)
    print("ENTRO-OMEGA Validation Results")
    print("=" * 80)
    print(f"{'Controller':<12} {'Environment':<12} {'Collapse':<10} {'Mean Health':<12} {'Stability':<10}")
    print("-" * 80)
    
    for r in results_list:
        print(f"{r['controller_type']:<12} {r['env_type']:<12} {r['collapse_count']:<10} {r['mean_health']:<12.4f} {'✅' if r['stability'] else '❌':<10}")
    
    print("=" * 80)
