"""
ENTRO-OMEGA (E-LAB-10) - Omega State Function Module

Equation 1: Omega State Function
Ω_core(t) = [ρ(t), P(t), G(t), Q(t), N(t)]^T

Equation 2: Unified Field Equation (UFE)
dΩ_core/dt = E(Ω_core, u, ε) - Λ·Ω_core + ξ(t)

Author: Samir Baladi
DOI: 10.5281/zenodo.[E-LAB-10-DOI]
"""

import math
from typing import List, Tuple, Dict
from dataclasses import dataclass


@dataclass
class OmegaState:
    """Omega State Function Ω_core(t) - Five-component entropic state vector"""
    rho: float      # Dissipation index (E-LAB-01)
    P: float        # Pulse phase (E-LAB-09)
    G: float        # Ghost recall fidelity (E-LAB-08)
    Q: float        # Quantum collapse probability (E-LAB-07)
    N: float        # Network coherence (E-LAB-06)
    
    def to_array(self) -> List[float]:
        return [self.rho, self.P, self.G, self.Q, self.N]
    
    def from_array(arr: List[float]) -> 'OmegaState':
        return OmegaState(rho=arr[0], P=arr[1], G=arr[2], Q=arr[3], N=arr[4])


class OmegaCore:
    """
    OMEGA v1.0 Core Engine - Implements Unified Field Equation
    
    Equation 2: dΩ_core/dt = E(Ω_core, u, ε) - Λ·Ω_core + ξ(t)
    """
    
    def __init__(
        self,
        lambda_decay: List[float] = None,
        theta_base: float = 0.55,
        gamma: float = 0.40,
        delta: float = 0.15,
        xi_max: float = 0.12
    ):
        # Natural decay matrix Λ = diag(λ1, λ2, λ3, λ4, λ5)
        self.lambda_decay = lambda_decay or [0.1, 0.1, 0.1, 0.1, 0.1]
        self.theta_base = theta_base
        self.gamma = gamma
        self.delta = delta
        self.xi_max = xi_max
        
        # Omega star (Absolute Steady State)
        self.omega_star: OmegaState = None
        
        # State history
        self.history: List[OmegaState] = []
    
    def unified_field_equation(
        self,
        omega: OmegaState,
        control: List[float],
        disturbance: List[float]
    ) -> List[float]:
        """
        Unified Field Equation (Equation 2)
        
        dΩ_core/dt = E(Ω_core, u, ε) - Λ·Ω_core + ξ(t)
        
        where:
        - E(·) is the nonlinear coupling operator
        - u is the UAS control vector
        - Λ is natural decay matrix
        - ξ(t) is bounded stochastic disturbance
        """
        omega_arr = omega.to_array()
        
        # Nonlinear coupling operator E(Ω_core, u, ε)
        E = [
            self._coupling_rho(omega, control[0]),
            self._coupling_P(omega, control[1]),
            self._coupling_G(omega, control[2]),
            self._coupling_Q(omega, control[3]),
            self._coupling_N(omega, control[4])
        ]
        
        # Natural decay term -Λ·Ω_core
        decay = [-self.lambda_decay[i] * omega_arr[i] for i in range(5)]
        
        # Disturbance term ξ(t)
        xi = disturbance
        
        # Combined derivative
        domega = [E[i] + decay[i] + xi[i] for i in range(5)]
        
        return domega
    
    def _coupling_rho(self, omega: OmegaState, u: float) -> float:
        """Dissipation coupling operator"""
        return -omega.rho * (1 - omega.N) + u
    
    def _coupling_P(self, omega: OmegaState, u: float) -> float:
        """Pulse phase coupling operator"""
        return omega.P * (1 - omega.P) * omega.N + u
    
    def _coupling_G(self, omega: OmegaState, u: float) -> float:
        """Ghost recall coupling operator"""
        return (1 - omega.G) * omega.rho + u
    
    def _coupling_Q(self, omega: OmegaState, u: float) -> float:
        """Quantum probability coupling operator"""
        return -omega.Q * (1 - omega.rho) + u
    
    def _coupling_N(self, omega: OmegaState, u: float) -> float:
        """Network coherence coupling operator"""
        return omega.N * (1 - omega.N) * (1 - omega.Q) + u
    
    def euler_step(
        self,
        omega: OmegaState,
        control: List[float],
        disturbance: List[float],
        dt: float = 0.01
    ) -> OmegaState:
        """Euler integration of UFE"""
        domega = self.unified_field_equation(omega, control, disturbance)
        
        new_omega = OmegaState(
            rho=omega.rho + domega[0] * dt,
            P=omega.P + domega[1] * dt,
            G=omega.G + domega[2] * dt,
            Q=omega.Q + domega[3] * dt,
            N=omega.N + domega[4] * dt
        )
        
        # Clamp to [0, 1]
        new_omega.rho = max(0.0, min(1.0, new_omega.rho))
        new_omega.P = max(0.0, min(1.0, new_omega.P))
        new_omega.G = max(0.0, min(1.0, new_omega.G))
        new_omega.Q = max(0.0, min(1.0, new_omega.Q))
        new_omega.N = max(0.0, min(1.0, new_omega.N))
        
        self.history.append(new_omega)
        return new_omega
    
    def convergence_index(self, omega: OmegaState) -> float:
        """
        Convergence index Ω_conv (Section 6.2)
        
        Ω_conv = 1 - ||Ω_core(t) - Ω*|| / ||Ω_core(0) - Ω*||
        """
        if self.omega_star is None:
            return 0.0
        
        omega_arr = omega.to_array()
        star_arr = self.omega_star.to_array()
        
        diff = sum((omega_arr[i] - star_arr[i]) ** 2 for i in range(5))
        diff_initial = 1.0  # Assuming initial distance normalized
        
        if diff_initial == 0:
            return 1.0
        
        return 1.0 - math.sqrt(diff) / math.sqrt(diff_initial)
    
    def set_steady_state(self, omega_star: OmegaState):
        """Set Absolute Steady State (ASS) Ω*"""
        self.omega_star = omega_star
    
    def get_steady_state(self) -> OmegaState:
        """Get Absolute Steady State"""
        return self.omega_star
    
    def reset(self):
        """Reset state history"""
        self.history = []

    # ============================================
    # Lyapunov Stability Analysis
    # ============================================
    
    def lyapunov_function(self, omega: OmegaState) -> float:
        """
        Lyapunov Function V(t) = ||Ω_core(t) - Ω*||²
        
        V(t) ≥ 0, V(t)=0 only at Ω_core = Ω*
        """
        if self.omega_star is None:
            return 0.0
        
        diff = [
            omega.rho - self.omega_star.rho,
            omega.P - self.omega_star.P,
            omega.G - self.omega_star.G,
            omega.Q - self.omega_star.Q,
            omega.N - self.omega_star.N
        ]
        
        return sum(d ** 2 for d in diff)
    
    def lyapunov_derivative(self, omega: OmegaState, domega: List[float]) -> float:
        """
        Time derivative of Lyapunov function: dV/dt = 2·(Ω - Ω*)·dΩ/dt
        
        For stability: dV/dt < 0
        """
        if self.omega_star is None:
            return 0.0
        
        diff = [
            omega.rho - self.omega_star.rho,
            omega.P - self.omega_star.P,
            omega.G - self.omega_star.G,
            omega.Q - self.omega_star.Q,
            omega.N - self.omega_star.N
        ]
        
        return 2.0 * sum(diff[i] * domega[i] for i in range(5))
    
    def check_stability(self, omega: OmegaState, domega: List[float], tolerance: float = 1e-6) -> bool:
        """
        Check Lyapunov stability condition: dV/dt < 0
        Returns True if system is stable
        """
        dV = self.lyapunov_derivative(omega, domega)
        return dV < tolerance
    
    def convergence_rate_bound(self, mu: float, V0: float, xi_max: float, lambda_min: float) -> float:
        """
        Exponential convergence bound (Equation 8)
        
        V(t) ≤ V(0)·e^{-μt} + ξ_max²/(2μ·λ_min)
        """
        steady_state_bound = (xi_max ** 2) / (2.0 * mu * lambda_min)
        return steady_state_bound

    # ============================================
    # Fixed Convergence Index with initial state
    # ============================================
    
    def set_initial_state(self, omega: OmegaState):
        """Store initial state for convergence index calculation"""
        self.initial_state = omega
    
    def convergence_index_fixed(self, omega: OmegaState) -> float:
        """
        Corrected convergence index (Equation from paper)
        
        Ω_conv = 1 - ||Ω(t) - Ω*|| / ||Ω(0) - Ω*||
        """
        if self.omega_star is None or not hasattr(self, 'initial_state'):
            return 0.0
        
        omega_arr = omega.to_array()
        star_arr = self.omega_star.to_array()
        initial_arr = self.initial_state.to_array()
        
        diff_current = math.sqrt(sum((omega_arr[i] - star_arr[i]) ** 2 for i in range(5)))
        diff_initial = math.sqrt(sum((initial_arr[i] - star_arr[i]) ** 2 for i in range(5)))
        
        if diff_initial < 1e-6:
            return 1.0
        
        return 1.0 - diff_current / diff_initial
