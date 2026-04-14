"""
ENTRO-OMEGA (E-LAB-10) - Composite Health Index Module

Equation 3: Composite Health Index H(t)
H(t) = 1 - sqrt(w_ρ·ρ² + w_P·(1-P)² + w_G·(1-G)² + w_Q·Q² + w_N·(1-N)²)

Author: Samir Baladi
DOI: 10.5281/zenodo.[E-LAB-10-DOI]
"""

import math
from typing import List, Tuple
from .omega_core import OmegaState


class HealthIndex:
    """
    Composite Health Index H(t) ∈ [0,1]
    
    Equation 3: H(t) = 1 - sqrt(Σ w_i · component_i²)
    """
    
    def __init__(self, weights: List[float] = None, eta0: float = 0.01, kappa: float = 0.005):
        # Health index weights w_i (sum to 1)
        self.weights = weights or [0.2, 0.2, 0.2, 0.2, 0.2]
        self.eta0 = eta0  # Initial learning rate
        self.kappa = kappa  # Decay coefficient
        self.step = 0
        self.history: List[float] = []
    
    def compute(self, omega: OmegaState) -> float:
        """
        Compute Composite Health Index H(t) (Equation 3)
        
        H(t) = 1 - sqrt(Σ w_i · component_i²)
        
        where component_i are:
        - ρ (dissipation) - lower is better
        - 1-P (pulse rest) - higher duty cycle reduces health
        - 1-G (ghost error) - lower fidelity reduces health
        - Q (collapse probability) - lower is better
        - 1-N (network decoherence) - lower coherence reduces health
        """
        # Squared components
        rho_sq = self.weights[0] * (omega.rho ** 2)
        P_sq = self.weights[1] * ((1 - omega.P) ** 2)
        G_sq = self.weights[2] * ((1 - omega.G) ** 2)
        Q_sq = self.weights[3] * (omega.Q ** 2)
        N_sq = self.weights[4] * ((1 - omega.N) ** 2)
        
        # Sum of squares
        sum_sq = rho_sq + P_sq + G_sq + Q_sq + N_sq
        
        # Health index
        H = 1.0 - math.sqrt(sum_sq)
        
        # Clamp to [0, 1]
        H = max(0.0, min(1.0, H))
        
        self.history.append(H)
        return H
    
    def update_weights(self, H: float, target: float = 0.80) -> List[float]:
        """
        AEW online gradient step (Section 2.4)
        
        w(t+1) = w(t) - η(t)·∇_w L(H(t))
        
        where L is hinge loss penalising H < H_min
        """
        self.step += 1
        
        # Decaying learning rate: η(t) = η0 / (1 + κ·t)
        eta = self.eta0 / (1.0 + self.kappa * self.step)
        
        # Hinge loss: L = max(0, H_min - H)
        H_min = target
        loss = max(0.0, H_min - H)
        
        # Gradient approximation (simplified)
        gradient = [-loss * w for w in self.weights]
        
        # Update weights
        for i in range(5):
            self.weights[i] -= eta * gradient[i]
        
        # Normalize weights to sum to 1
        total = sum(self.weights)
        if total > 0:
            self.weights = [w / total for w in self.weights]
        
        return self.weights
    
    def get_weights(self) -> List[float]:
        """Return current weights"""
        return self.weights.copy()
    
    def get_health(self) -> float:
        """Return last computed health index"""
        return self.history[-1] if self.history else 0.0
    
    def get_history(self) -> List[float]:
        """Return health history"""
        return self.history.copy()
    
    def reset(self):
        """Reset health index"""
        self.step = 0
        self.history = []
        self.weights = [0.2, 0.2, 0.2, 0.2, 0.2]
