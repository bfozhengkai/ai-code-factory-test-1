"""Tests for goodbye_ai_factory.farewell."""

from goodbye_ai_factory import farewell


def test_farewell_returns_expected_string():
    assert farewell() == 'goodbye ai factory'
