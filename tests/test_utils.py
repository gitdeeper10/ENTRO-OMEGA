import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import EnvironmentSimulator, run_simulation, mean, std
from entro_omega import OmegaState


class TestUtils(unittest.TestCase):
    
    def test_mean(self):
        values = [1, 2, 3, 4, 5]
        self.assertEqual(mean(values), 3.0)
        self.assertEqual(mean([]), 0.0)
    
    def test_std(self):
        values = [1, 2, 3, 4, 5]
        self.assertAlmostEqual(std(values), 1.58113883, places=5)
        self.assertEqual(std([1]), 0.0)
    
    def test_environment_simulator_omni(self):
        sim = EnvironmentSimulator(env_type="OmniScrape")
        self.assertEqual(sim.env_type, "OmniScrape")
        
        control = [0.0, 0.0, 0.0, 0.0, 0.0]
        omega = sim.step(control)
        self.assertIsInstance(omega, OmegaState)
    
    def test_environment_simulator_polyllm(self):
        sim = EnvironmentSimulator(env_type="PolyLLM")
        self.assertEqual(sim.env_type, "PolyLLM")
    
    def test_environment_simulator_hybrid(self):
        sim = EnvironmentSimulator(env_type="HybridEdge")
        self.assertEqual(sim.env_type, "HybridEdge")
    
    def test_reset(self):
        sim = EnvironmentSimulator()
        control = [0.0, 0.0, 0.0, 0.0, 0.0]
        
        sim.step(control)
        self.assertEqual(sim.step_count, 1)
        
        sim.reset()
        self.assertEqual(sim.step_count, 0)
        self.assertEqual(sim.collapse_count, 0)
    
    def test_run_simulation(self):
        results = run_simulation(steps=100, env_type="OmniScrape")
        self.assertIn('env_type', results)
        self.assertIn('collapse_count', results)
        self.assertIn('final_omega', results)
        self.assertEqual(len(results['final_omega']), 5)


if __name__ == '__main__':
    unittest.main()
