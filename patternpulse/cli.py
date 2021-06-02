"""Simple CLI for PatternPulse."""
from __future__ import annotations

import argparse
import json
from typing import Optional

from .generator import PatternPulse


def main(args: Optional[argparse.Namespace] = None) -> None:
    parser = argparse.ArgumentParser(
        description="Generate synthetic field inventories for rapid prototyping."
    )
    parser.add_argument("--fields", "-f", type=int, default=6, help="Number of fields to craft")
    parser.add_argument("--mix", "-m", type=float, default=0.7, help="Diversity level between 0 and 1")
    parser.add_argument("--seed", "-s", type=int, help="Optional random seed to reproduce a pattern")
    parser.add_argument("--output", "-o", help="Write the pattern blueprint to a JSON file")
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Display a single sampled payload in addition to the blueprint",
    )
    parsed = parser.parse_args(args=args)
    pulse = PatternPulse(seed=parsed.seed)
    blueprint = pulse.build_pattern(field_count=parsed.fields, mix_level=parsed.mix)

    print("Blueprint: " + pulse.describe(blueprint))
    if parsed.output:
        pulse.dump(blueprint, parsed.output)
        print(f"Saved blueprint to {parsed.output}")

    if parsed.sample:
        sample = pulse.sample_values(blueprint)
        print("Sample payload:")
        print(json.dumps(sample, indent=2))


if __name__ == "__main__":
    main()
