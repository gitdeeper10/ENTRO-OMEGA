#!/usr/bin/env python3
"""
ENTRO-OMEGA (E-LAB-10) Simulation Runner

Usage:
    python bin/run_simulation.py --steps 1000 --env OmniScrape
    python bin/run_simulation.py --steps 500 --env PolyLLM --theta-base 0.60
"""

import sys
import os
import argparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega import run_simulation, print_simulation_results


def main():
    parser = argparse.ArgumentParser(description="ENTRO-OMEGA v1.0 Simulation")
    parser.add_argument("--steps", "-s", type=int, default=1000, help="Number of steps")
    parser.add_argument("--env", "-e", type=str, default="OmniScrape", 
                        choices=["OmniScrape", "PolyLLM", "HybridEdge"],
                        help="Environment type")
    parser.add_argument("--theta-base", "-t", type=float, default=0.55, help="Base threshold")
    parser.add_argument("--gamma", "-g", type=float, default=0.40, help="Threshold inflation")
    parser.add_argument("--delta", "-d", type=float, default=0.15, help="Threshold deflation")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    results = run_simulation(
        steps=args.steps,
        env_type=args.env,
        theta_base=args.theta_base,
        gamma=args.gamma,
        delta=args.delta
    )
    
    print_simulation_results(results)
    
    if args.verbose:
        print("\n📊 Theoretical Bounds:")
        print(f"   Threshold bounds: [{results['theta_bounds'][0]:.3f}, {results['theta_bounds'][1]:.3f}]")
        print(f"   Health target: 0.80")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
