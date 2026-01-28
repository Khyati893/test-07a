"""
DeltaProcessor module
"""
from __future__ import annotations
from typing import Iterable, Dict, List
from Testing_demo.utils import utils_compute_checksum, utils_summarize_numbers


class DeltaProcessor:
    """Demonstration processor (Delta).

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

    def scale_numbers(self, nums: Iterable[float], factor: float) -> List[float]:
        """Delta-specific logic: scale numbers by a factor."""
        return [float(x * factor) for x in nums]
