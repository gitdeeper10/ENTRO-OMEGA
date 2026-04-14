import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import OmegaState, HealthIndex


class TestHealthIndex(unittest.TestCase):
    
    def test_health_computation(self):
        health = HealthIndex(weights=[0.2, 0.2, 0.2, 0.2, 0.2])
        omega = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        
        H = health.compute(omega)
        self.assertGreaterEqual(H, 0)
        self.assertLessEqual(H, 1)
    
    def test_health_bounds(self):
        health = HealthIndex()
        
        # Perfect health
        omega_perfect = OmegaState(rho=0.0, P=1.0, G=1.0, Q=0.0, N=1.0)
        H = health.compute(omega_perfect)
        self.assertAlmostEqual(H, 1.0, places=5)
        
        # Poor health
        omega_poor = OmegaState(rho=1.0, P=0.0, G=0.0, Q=1.0, N=0.0)
        H = health.compute(omega_poor)
        self.assertLess(H, 0.3)
    
    def test_weight_update(self):
        health = HealthIndex(eta0=0.01, kappa=0.005)
        omega = OmegaState(rho=0.5, P=0.5, G=0.5, Q=0.5, N=0.5)
        
        H = health.compute(omega)
        weights_before = health.get_weights().copy()
        
        health.update_weights(H, target=0.80)
        weights_after = health.get_weights()
        
        # Weights should have changed
        self.assertNotEqual(weights_before, weights_after)
    
    def test_reset(self):
        health = HealthIndex()
        omega = OmegaState(rho=0.5, P=0.5, G=0.5, Q=0.5, N=0.5)
        
        health.compute(omega)
        self.assertEqual(len(health.history), 1)
        
        health.reset()
        self.assertEqual(len(health.history), 0)
        self.assertEqual(health.weights, [0.2, 0.2, 0.2, 0.2, 0.2])


if __name__ == '__main__':
    unittest.main()
