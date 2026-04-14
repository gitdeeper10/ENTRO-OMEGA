"""
ENTRO-OMEGA (E-LAB-10) - Breathing Threshold Module (Fixed)

Equation 4: Breathing Threshold
θ(t) = θ_base·[1 + γ·(1 - H(t)) - δ·H(t)²]

Now with proper persistence (no re-instantiation)
"""

from typing import List


class BreathingThreshold:
    """
    Self-adaptive activation threshold θ(t) with memory
    """
    
    def __init__(self, theta_base: float = 0.55, gamma: float = 0.40, delta: float = 0.15):
        self.theta_base = theta_base
        self.gamma = gamma
        self.delta = delta
        self.current_threshold: float = theta_base
        self.history: List[float] = []
        self.H_prev: float = 0.5  # Initial health assumption
    
    def compute(self, H: float) -> float:
        """
        Compute breathing threshold θ(t) (Equation 4)
        Uses internal state - persistent across calls
        """
        self.H_prev = H
        theta = self.theta_base * (1.0 + self.gamma * (1.0 - H) - self.delta * (H ** 2))
        theta = max(0.3, min(0.9, theta))
        
        self.current_threshold = theta
        self.history.append(theta)
        return theta
    
    def get_threshold(self) -> float:
        return self.current_threshold
    
    def get_history(self) -> List[float]:
        return self.history.copy()
    
    def get_bounds(self) -> tuple:
        lower = self.theta_base * (1.0 - self.delta)
        upper = self.theta_base * (1.0 + self.gamma)
        return (lower, upper)
    
    def reset(self):
        self.current_threshold = self.theta_base
        self.history = []
        self.H_prev = 0.5
