"""Scores for a continuous control task.

These functions compare a command stream with the path it was supposed to
follow, for example a mini-car's steering against the lane center. They do
not score EEG. No session has been recorded yet.
"""

from __future__ import annotations


def tracking_rmse(command: list[float], path: list[float]) -> float:
    """Root mean squared error between a command and the target path.

    Lower is better. A perfect track scores 0. ``command`` and ``path`` are
    paired samples of the same length, in the same units.
    """
    if len(command) == 0 or len(command) != len(path):
        raise ValueError("command and path must be non-empty and the same length")
    squared = [(left - right) ** 2 for left, right in zip(command, path)]
    return (sum(squared) / len(squared)) ** 0.5


def fraction_inside(samples: list[float], low: float, high: float) -> float:
    """Share of samples that fall inside the closed interval [low, high].

    Higher is better. Use this for time-in-lane once samples are evenly spaced
    in time: the fraction is then the fraction of time inside the lane.
    """
    if low > high:
        raise ValueError("low must be less than or equal to high")
    if len(samples) == 0:
        raise ValueError("samples must be non-empty")
    inside = sum(1 for sample in samples if low <= sample <= high)
    return inside / len(samples)
