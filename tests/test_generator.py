"""Tests for PatternPulse core logic."""
from patternpulse.generator import PatternPulse


def test_build_pattern_respects_count() -> None:
    pulse = PatternPulse(seed=42)
    pattern = pulse.build_pattern(field_count=4, mix_level=0.5)
    assert len(pattern) == 4


def test_sample_values_contains_names() -> None:
    pulse = PatternPulse(seed=123)
    pattern = pulse.build_pattern(field_count=3)
    sample = pulse.sample_values(pattern)
    assert all(field.name in sample for field in pattern)
    assert isinstance(sample[next(iter(sample))], object)
