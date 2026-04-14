"""
ENTRO-OMEGA (E-LAB-10) - Universal Adaptive Stabiliser (UAS) Module

Equation 5: UAS Control Law
u_i(t) = -α_i·ρ_eff,i(t)·tanh(β_i·Δ_i(t))·φ_i(t)

Equation 6: Sigmoid Gating Function
φ_i(t) = σ(x_i·(Ω_core,i(t) - θ_i(t)))

Author: Samir Baladi
DOI: 10.5281/zenodo.[E-LAB-10-DOI]
"""

import math
from typing import List, Tuple
from .omega_core import OmegaState


class UASController:
    """
    Universal Adaptive Stabiliser (UAS)
    
    Equation 5: u_i(t) = -α_i·ρ_eff,i(t)·tanh(β_i·Δ_i(t))·φ_i(t)
    Equation 6: φ_i(t) = σ(x_i·(Ω_core,i(t) - θ_i(t)))
    """
    
    def __init__(
        self,
        alpha: List[float] = None,
        beta: List[float] = None,
        x_gain: List[float] = None,
        saturation: float = 10.0
    ):
        # UAS gains α_i (per-channel control authority)
        self.alpha = alpha or [1.0, 1.0, 1.0, 1.0, 1.0]
        
        # Saturation steepness β_i (tanh kernel)
        self.beta = beta or [0.8, 0.8, 0.8, 0.8, 0.8]
        
        # Gating gain x_i
        self.x_gain = x_gain or [10.0, 10.0, 10.0, 10.0, 10.0]
        
        # Sigmoid saturation parameter
        self.saturation = saturation
        
        # Control history
        self.history: List[List[float]] = []
    
    def effective_dissipation(self, omega: OmegaState, channel: int) -> float:
        """
        Effective dissipation ρ_eff,i(t) for channel i
        
        Mapped from corresponding Ω_core component
        """
        components = omega.to_array()
        return abs(components[channel])
    
    def deviation(self, omega: OmegaState, channel: int, steady_state: OmegaState) -> float:
        """
        Deviation Δ_i = Ω_core,i - Ω*_i from Absolute Steady State
        """
        omega_arr = omega.to_array()
        star_arr = steady_state.to_array()
        return omega_arr[channel] - star_arr[channel]
    
    def sigmoid_gate(self, value: float, gain: float) -> float:
        """
        Sigmoid gating function φ_i(t) (Equation 6)
        
        φ_i(t) = σ(x_i·(Ω_core,i(t) - θ_i(t)))
        where σ(x) = 1 / (1 + exp(-x))
        """
        return 1.0 / (1.0 + math.exp(-gain * value))
    
    def tanh_saturation(self, value: float, beta: float) -> float:
        """
        Hyperbolic tangent saturation (bounded control effort)
        """
        return math.tanh(beta * value)
    
    def compute(
        self,
        omega: OmegaState,
        theta: List[float],
        steady_state: OmegaState
    ) -> List[float]:
        """
        Compute UAS control vector u(t) (Equation 5)
        
        u_i(t) = -α_i·ρ_eff,i(t)·tanh(β_i·Δ_i(t))·φ_i(t)
        """
        control = []
        
        for i in range(5):
            # Effective dissipation
            rho_eff = self.effective_dissipation(omega, i)
            
            # Deviation from steady state
            delta = self.deviation(omega, i, steady_state)
            
            # Gating function (Equation 6)
            gate_input = omega.to_array()[i] - theta[i]
            phi = self.sigmoid_gate(gate_input, self.x_gain[i])
            
            # Saturated control
            sat = self.tanh_saturation(delta, self.beta[i])
            
            # UAS control law
            u_i = -self.alpha[i] * rho_eff * sat * phi
            
            control.append(u_i)
        
        self.history.append(control)
        return control
    
    def get_control(self) -> List[float]:
        """Return last control vector"""
        return self.history[-1] if self.history else [0.0] * 5
    
    def get_history(self) -> List[List[float]]:
        """Return control history"""
        return self.history.copy()
    
    def input_to_state_stability_bound(self, xi_max: float, lambda_min: float, mu: float) -> float:
        """
        ISS bound for control system (Equation 7)
        
        V(t) is ultimately bounded by ξ_max² / (2μ·λ_min(Λ))
        """
        return (xi_max ** 2) / (2.0 * mu * lambda_min)
    
    def convergence_time_bound(
        self,
        V0: float,
        epsilon: float,
        xi_max: float,
        mu: float,
        lambda_min: float
    ) -> float:
        """
        Convergence time bound (Equation 8)
        
        T_conv ≤ (1/μ)·ln[V(0) / (ε + ξ_max²/(2μ·λ_min(λ)))]
        """
        denominator = epsilon + (xi_max ** 2) / (2.0 * mu * lambda_min)
        if denominator <= 0:
            return float('inf')
        return (1.0 / mu) * math.log(V0 / denominator)
    
    def reset(self):
        """Reset control history"""
        self.history = []

    # ============================================
    # Fixed effective dissipation (deviation-based)
    # ============================================
    
    def effective_dissipation_deviation(self, omega: OmegaState, channel: int, steady_state: OmegaState) -> float:
        """
        Corrected effective dissipation: ρ_eff ~ |Ω - Ω*|
        
        This makes the controller Lyapunov-consistent
        """
        omega_arr = omega.to_array()
        star_arr = steady_state.to_array()
        return abs(omega_arr[channel] - star_arr[channel])
    
    def compute_lyapunov_consistent(
        self,
        omega: OmegaState,
        theta: List[float],
        steady_state: OmegaState
    ) -> List[float]:
        """
        Lyapunov-consistent UAS control law
        
        u_i = -α_i·|Ω_i - Ω*_i|·tanh(β_i·Δ_i)·φ_i
        """
        control = []
        
        for i in range(5):
            # Deviation-based effective dissipation
            rho_eff = self.effective_dissipation_deviation(omega, i, steady_state)
            
            # Deviation from steady state
            delta = self.deviation(omega, i, steady_state)
            
            # Gating function
            gate_input = omega.to_array()[i] - theta[i]
            phi = self.sigmoid_gate(gate_input, self.x_gain[i])
            
            # Saturated control
            sat = self.tanh_saturation(delta, self.beta[i])
            
            # Lyapunov-consistent control
            u_i = -self.alpha[i] * rho_eff * sat * phi
            
            control.append(u_i)
        
        self.history.append(control)
        return control
