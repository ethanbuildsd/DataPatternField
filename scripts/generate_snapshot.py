"""Helper to dump a blueprint snapshot for quick reference."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from patternpulse.generator import PatternPulse


def main() -> None:
    pulse = PatternPulse(seed=987)
    blueprint = pulse.build_pattern(field_count=5, mix_level=0.6)
    output = Path("snapshot.json")
    payload = {"blueprint": pulse.to_dict(blueprint), "captured_at": datetime.utcnow().isoformat()}
    output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote quick snapshot to {output}")


if __name__ == "__main__":
    main()
