"""Small, dependency-free helpers for reproducible inference profiling."""

from __future__ import annotations

import statistics
import time
from typing import Any, Callable, Iterable

import torch


def is_cuda_device(device: str | torch.device) -> bool:
    return torch.device(device).type == "cuda" and torch.cuda.is_available()


def synchronize(device: str | torch.device) -> None:
    if is_cuda_device(device):
        torch.cuda.synchronize(torch.device(device))


def reset_peak_memory(device: str | torch.device) -> None:
    if is_cuda_device(device):
        target = torch.device(device)
        synchronize(target)
        torch.cuda.reset_peak_memory_stats(target)


def current_memory_mib(device: str | torch.device) -> dict[str, float | None]:
    if not is_cuda_device(device):
        return {
            "allocated_mib": None,
            "reserved_mib": None,
            "peak_allocated_mib": None,
            "peak_reserved_mib": None,
        }

    target = torch.device(device)
    scale = 1024.0 ** 2
    return {
        "allocated_mib": torch.cuda.memory_allocated(target) / scale,
        "reserved_mib": torch.cuda.memory_reserved(target) / scale,
        "peak_allocated_mib": torch.cuda.max_memory_allocated(target) / scale,
        "peak_reserved_mib": torch.cuda.max_memory_reserved(target) / scale,
    }


def measure_call(
    fn: Callable[[], Any],
    device: str | torch.device,
) -> tuple[Any, float]:
    """Run ``fn`` once and return its result plus synchronized wall time."""
    synchronize(device)
    started = time.perf_counter()
    result = fn()
    synchronize(device)
    return result, time.perf_counter() - started


def summarize_seconds(values: Iterable[float]) -> dict[str, float | int | None]:
    samples = [float(value) for value in values]
    if not samples:
        return {
            "count": 0,
            "mean_seconds": None,
            "std_seconds": None,
            "median_seconds": None,
            "min_seconds": None,
            "max_seconds": None,
        }

    return {
        "count": len(samples),
        "mean_seconds": statistics.fmean(samples),
        "std_seconds": statistics.stdev(samples) if len(samples) > 1 else 0.0,
        "median_seconds": statistics.median(samples),
        "min_seconds": min(samples),
        "max_seconds": max(samples),
    }
