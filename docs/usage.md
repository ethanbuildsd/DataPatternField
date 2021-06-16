# Usage Notes

PatternPulse runs as a simple CLI so I can drop a snapshot of the field plan into a notebook or documentation without spinning up a full app. A few things I jot down while using it:

- `--fields` controls the number of fields and defaults to six so I can quickly generate a compact schema sketch.
- `--mix` biases the diversity of field shapes; lower values keep things predictable while `0.9` injects more timestamp/flag variety.
- `--sample` prints a single pseudo-row after the blueprint so I can verify whether the field names and types align with whatever story I'm telling next.
- When I want to share the blueprint, I pipe it into a file with `--output schema.json` and include that file alongside my notes.

I keep the CLI wired directly to `python -m patternpulse.cli` so I never have to install the package to reuse it in future sketches.
