# PatternPulse

PatternPulse is a solo hobby project that toys with creating lightweight field blueprints for mock datasets. It is inspired by my work on noticing small signals inside noisy telemetry and aims to help me sketch data contracts before I reach for a real datastore.

## Features

- Craft a set of fields with varying shapes (text, number, flags, timestamps).
- Serialize the blueprint to JSON to share with teammates or drop into documentation.
- Sample one row of mock data from the blueprint to validate expectations.

## Usage

```bash
python -m patternpulse.cli --fields 8 --mix 0.9 --sample
```

Use `--output path.json` to write the blueprint to disk and share it as documentation.

## Testing

The project ships with a few smoke tests to keep the blueprint generator honest:

```bash
python -m pytest tests
```

## Development Notes

- `python -m patternpulse.cli --sample` gives quick feedback before I commit a feature.
- The `scripts/generate_snapshot.py` helper dumps `snapshot.json` so I can archive a blueprint without rerunning the CLI.
- Whenever something feels off, rerunning `python -m pytest tests` proves the smoke tests still pass before I push.
