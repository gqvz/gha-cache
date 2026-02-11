"""Utility functions for testing."""

import pandas as pd
import numpy as np
from typing import Any


def process_data(data: list[dict[str, Any]]) -> pd.DataFrame:
    """Process some data into a DataFrame."""
    df = pd.DataFrame(data)
    return df


def calculate_stats(values: list[float]) -> dict[str, float]:
    """Calculate basic statistics."""
    arr = np.array(values)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def fibonacci(n: int) -> int:
    """Calculate fibonacci number (for testing)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
