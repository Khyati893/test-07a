"""
EpsilonProcessor module
"""
from __future__ import annotations
from typing import Iterable, Dict
from Testing_demo.utils import utils_compute_checksum, utils_summarize_numbers


class EpsilonProcessor:
    """Demonstration processor (Epsilon).

    Common utilities used:
    - utils_compute_checksum
    - utils_summarize_numbers
    """

    def compute_checksum(self, data: bytes) -> str:
        """Delegates checksum computation to shared utility."""
        return utils_compute_checksum(data)

    def summarize_numbers(self, nums: Iterable[float]) -> Dict[str, float]:
        """Delegates numeric summary computation to shared utility."""
        return utils_summarize_numbers(nums)

    def max_difference(self, nums: Iterable[float]) -> float:
        """Epsilon-specific logic: difference between max and min."""
        values = list(nums)
        if not values:
            raise ValueError("nums must not be empty")
        return float(max(values) - min(values))
