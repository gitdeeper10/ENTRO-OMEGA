import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import BreathingThreshold


class TestBreathingThreshold(unittest.TestCase):
    
    def test_threshold_computation(self):
        threshold = BreathingThreshold(theta_base=0.55, gamma=0.40, delta=0.15)
        
        # Low health (H=0) -> threshold should increase
        theta_low = threshold.compute(H=0.0)
        self.assertGreater(theta_low, 0.55)
        
        # High health (H=1) -> threshold should decrease
        theta_high = threshold.compute(H=1.0)
        self.assertLess(theta_high, 0.55)
    
    def test_threshold_bounds(self):
        threshold = BreathingThreshold(theta_base=0.55, gamma=0.40, delta=0.15)
        
        lower, upper = threshold.get_bounds()
        self.assertAlmostEqual(lower, 0.55 * (1 - 0.15), places=5)
        self.assertAlmostEqual(upper, 0.55 * (1 + 0.40), places=5)
    
    def test_threshold_clamping(self):
        threshold = BreathingThreshold(theta_base=0.55, gamma=2.0, delta=0.0)
        
        # Should clamp to max 0.9
        theta = threshold.compute(H=0.0)
        self.assertLessEqual(theta, 0.9)
    
    def test_history(self):
        threshold = BreathingThreshold()
        
        threshold.compute(H=0.5)
        threshold.compute(H=0.6)
        threshold.compute(H=0.7)
        
        self.assertEqual(len(threshold.get_history()), 3)
    
    def test_reset(self):
        threshold = BreathingThreshold()
        threshold.compute(H=0.5)
        self.assertEqual(len(threshold.history), 1)
        
        threshold.reset()
        self.assertEqual(len(threshold.history), 0)
        self.assertEqual(threshold.current_threshold, threshold.theta_base)


if __name__ == '__main__':
    unittest.main()
