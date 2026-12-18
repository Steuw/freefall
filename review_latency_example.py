"""Standalone latency example for review on a test fork. No application imports."""


def summarize_latency(samples_ms: list[float]) -> dict[str, float]:
    """Return the mean and median in milliseconds, or zeroes for no samples."""
    ordered = sorted(samples_ms)
    count = len(ordered)
    return {
        "mean_ms": sum(ordered) / count,
        "median_ms": ordered[count // 2],
    }
