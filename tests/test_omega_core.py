import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import OmegaState, OmegaCore


class TestOmegaCore(unittest.TestCase):
    
    def test_omega_state_creation(self):
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        self.assertEqual(omega.rho, 0.3)
        self.assertEqual(omega.P, 0.5)
        self.assertEqual(omega.G, 0.7)
        self.assertEqual(omega.Q, 0.1)
        self.assertEqual(omega.N, 0.6)
    
    def test_omega_state_to_array(self):
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        arr = omega.to_array()
        self.assertEqual(len(arr), 5)
        self.assertEqual(arr[0], 0.3)
        self.assertEqual(arr[4], 0.6)
    
    def test_unified_field_equation(self):
        core = OmegaCore()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        control = [0.0, 0.0, 0.0, 0.0, 0.0]
        disturbance = [0.0, 0.0, 0.0, 0.0, 0.0]
        
        domega = core.unified_field_equation(omega, control, disturbance)
        self.assertEqual(len(domega), 5)
    
    def test_euler_step(self):
        core = OmegaCore()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        control = [0.0, 0.0, 0.0, 0.0, 0.0]
        disturbance = [0.0, 0.0, 0.0, 0.0, 0.0]
        
        new_omega = core.euler_step(omega, control, disturbance, dt=0.01)
        self.assertIsNotNone(new_omega)
    
    def test_convergence_index(self):
        core = OmegaCore()
        steady = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        core.set_steady_state(steady)
        
        omega = OmegaState(rho=0.2, P=0.6, G=0.8, Q=0.05, N=0.7)
        conv = core.convergence_index(omega)
        self.assertGreaterEqual(conv, 0)
    
    def test_reset(self):
        core = OmegaCore()
        omega = OmegaState(rho=0.3, P=0.5, G=0.7, Q=0.1, N=0.6)
        control = [0.0, 0.0, 0.0, 0.0, 0.0]
        disturbance = [0.0, 0.0, 0.0, 0.0, 0.0]
        
        core.euler_step(omega, control, disturbance)
        self.assertEqual(len(core.history), 1)
        
        core.reset()
        self.assertEqual(len(core.history), 0)


if __name__ == '__main__':
    unittest.main()
