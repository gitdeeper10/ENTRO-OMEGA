#!/usr/bin/env python3
"""
ENTRO-OMEGA Validation Script

Compares different controller types across environments
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from entro_omega.utils import run_validation_experiment, print_validation_table


def main():
    print("\n" + "=" * 80)
    print("ENTRO-OMEGA v1.0 - Validation Experiment")
    print("=" * 80)
    
    environments = ["OmniScrape", "PolyLLM", "HybridEdge"]
    controllers = ["none", "fixed", "adaptive"]
    
    results = []
    
    for env in environments:
        for ctrl in controllers:
            print(f"\n📊 Running: {ctrl} controller on {env}...")
            result = run_validation_experiment(
                steps=500,
                env_type=env,
                controller_type=ctrl
            )
            results.append(result)
            print(f"   Collapse: {result['collapse_count']}, Health: {result['mean_health']:.4f}")
    
    print_validation_table(results)
    
    # Summary
    print("\n" + "=" * 80)
    print("📊 Summary")
    print("=" * 80)
    
    adaptive_results = [r for r in results if r['controller_type'] == 'adaptive']
    adaptive_stable = sum(1 for r in adaptive_results if r['stability'])
    
    print(f"✅ Adaptive controller stability rate: {adaptive_stable}/{len(adaptive_results)}")
    print(f"📈 Mean health (adaptive): {sum(r['mean_health'] for r in adaptive_results)/len(adaptive_results):.4f}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
