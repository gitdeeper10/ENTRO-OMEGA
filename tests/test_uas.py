import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import OmegaState, UASController


class TestUASController(unittest.TestCase):
    
    def test_control_computation(self):
        uas = UASController(alpha=[1.0]*5, beta=[0.8]*5)
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        theta = [0.55, 0.55, 0.55, 0.55, 0.55]
        steady = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        
        control = uas.compute(omega, theta, steady)
        self.assertEqual(len(control), 5)
    
    def test_sigmoid_gate(self):
        uas = UASController()
        
        # Large positive input -> gate near 1
        gate = uas.sigmoid_gate(value=0.5, gain=10.0)
        self.assertGreater(gate, 0.9)
        
        # Large negative input -> gate near 0
        gate = uas.sigmoid_gate(value=-0.5, gain=10.0)
        self.assertLess(gate, 0.1)
    
    def test_tanh_saturation(self):
        uas = UASController()
        
        # Small input -> near linear
        sat = uas.tanh_saturation(value=0.1, beta=1.0)
        self.assertAlmostEqual(sat, 0.0997, places=3)
        
        # Large input -> saturated
        sat = uas.tanh_saturation(value=10.0, beta=1.0)
        self.assertAlmostEqual(sat, 1.0, places=3)
    
    def test_effective_dissipation(self):
        uas = UASController()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        
        rho_eff = uas.effective_dissipation(omega, channel=0)
        self.assertEqual(rho_eff, 0.3)
    
    def test_deviation(self):
        uas = UASController()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        steady = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        
        delta = uas.deviation(omega, channel=0, steady_state=steady)
        self.assertAlmostEqual(delta, 0.1, places=5)
    
    def test_iss_bound(self):
        uas = UASController()
        bound = uas.input_to_state_stability_bound(xi_max=0.12, lambda_min=0.1, mu=0.5)
        self.assertGreater(bound, 0)
    
    def test_reset(self):
        uas = UASController()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        theta = [0.55, 0.55, 0.55, 0.55, 0.55]
        steady = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        
        uas.compute(omega, theta, steady)
        self.assertEqual(len(uas.history), 1)
        
        uas.reset()
        self.assertEqual(len(uas.history), 0)


if __name__ == '__main__':
    unittest.main()
