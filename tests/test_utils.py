"""Tests for utils module."""

import pytest
from hypothesis import given, strategies as st

from src.utils import calculate_stats, fibonacci, process_data


def test_process_data():
    """Test data processing."""
    data = [{"a": 1, "b": 2}, {"a": 3, "b": 4}]
    df = process_data(data)
    assert len(df) == 2
    assert list(df.columns) == ["a", "b"]


def test_calculate_stats():
    """Test statistics calculation."""
    values = [1.0, 2.0, 3.0, 4.0, 5.0]
    stats = calculate_stats(values)
    assert stats["mean"] == 3.0
    assert stats["min"] == 1.0
    assert stats["max"] == 5.0


def test_fibonacci():
    """Test fibonacci calculation."""
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55


@given(st.lists(st.floats(min_value=-1e6, max_value=1e6, allow_nan=False), min_size=1))
def test_calculate_stats_property(values):
    """Property-based test for statistics."""
    stats = calculate_stats(values)
    assert stats["min"] <= stats["mean"] <= stats["max"]
