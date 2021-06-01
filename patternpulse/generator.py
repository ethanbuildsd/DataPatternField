"""Core utilities for generating data patterns."""
from __future__ import annotations

import json
import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class FieldShape(Enum):
    TEXT = "text"
    NUMBER = "number"
    FLAG = "flag"
    TIMESTAMP = "timestamp"


@dataclass
class FieldPattern:
    name: str
    shape: FieldShape
    params: Dict[str, Any] = field(default_factory=dict)
    importance: float = 1.0


class PatternPulse:
    """Builds a lightweight blueprint of field patterns."""

    def __init__(self, seed: Optional[int] = None) -> None:
        self.random = random.Random(seed)
        self._shape_pool = list(FieldShape)
        self._base_names = [
            "signal",
            "trace",
            "marker",
            "tick",
            "drift",
            "echo",
            "phase",
            "pulse",
        ]

    def build_pattern(
        self, field_count: int = 5, mix_level: float = 0.7
    ) -> List[FieldPattern]:
        """Produce a pseudo-random set of field blueprints."""
        if field_count < 1:
            raise ValueError("field_count must be at least 1")
        mix_level = max(0.0, min(1.0, mix_level))
        pattern: List[FieldPattern] = []
        candidates = self._make_shape_candidates(mix_level)
        for idx in range(field_count):
            shape = self.random.choice(candidates)
            name = self._build_name(shape, idx)
            params = self._shape_defaults(shape, mix_level)
            pattern.append(FieldPattern(name=name, shape=shape, params=params))
        return pattern

    def to_dict(self, pattern: List[FieldPattern]) -> List[Dict[str, Any]]:
        return [
            {
                "name": field.name,
                "shape": field.shape.value,
                "importance": round(field.importance, 2),
                "params": field.params,
            }
            for field in pattern
        ]

    def describe(self, pattern: List[FieldPattern]) -> str:
        overview = [
            f"{field.name} ({field.shape.value})" for field in pattern
        ]
        return " -> ".join(overview)

    def dump(self, pattern: List[FieldPattern], path: str) -> None:
        data = {"pattern": self.to_dict(pattern)}
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False)

    def _make_shape_candidates(self, mix_level: float) -> List[FieldShape]:
        candidates: List[FieldShape] = []
        for shape in self._shape_pool:
            weight = 1 + self.random.random() * mix_level * 4
            duplicates = max(1, int(weight * 5))
            candidates.extend([shape] * duplicates)
        return candidates

    def _build_name(self, shape: FieldShape, idx: int) -> str:
        base = self.random.choice(self._base_names)
        suffix = self.random.randint(1, 99)
        return f"{base}_{shape.value}_{suffix}_{idx}"

    def _shape_defaults(self, shape: FieldShape, mix_level: float) -> Dict[str, Any]:
        common_length = 8 + int(mix_level * 16)
        if shape is FieldShape.TEXT:
            return {
                "length": common_length,
                "vocabulary": ["alpha", "beta", "gamma", "pulse", "rift"],
            }
        if shape is FieldShape.NUMBER:
            scale = 1000 + int(mix_level * 500)
            return {"min": 0, "max": scale, "step": max(1, int(scale / 10))}
        if shape is FieldShape.FLAG:
            return {"options": [True, False], "confidence": round(0.5 + mix_level * 0.5, 2)}
        return {
            "resolution": "ms",
            "drift": round(self.random.uniform(0.1, 5.0), 2),
            "window": common_length,
        }

    def sample_values(self, pattern: List[FieldPattern]) -> Dict[str, Any]:
        result: Dict[str, Any] = {}
        for field in pattern:
            result[field.name] = self._sample_value(field)
        return result

    def _sample_value(self, field: FieldPattern) -> Any:
        shape = field.shape
        params = field.params
        if shape is FieldShape.TEXT:
            words = params.get("vocabulary", ["flux", "trail"])
            length = params.get("length", 12)
            return " ".join(self.random.choices(words, k=max(1, length // 4)))
        if shape is FieldShape.NUMBER:
            low = params.get("min", 0)
            high = params.get("max", 100)
            step = max(1, params.get("step", 1))
            return self.random.randrange(low, high + 1, step)
        if shape is FieldShape.FLAG:
            return self.random.choice(params.get("options", [True, False]))
        return int(self.random.uniform(1, params.get("window", 60)))
