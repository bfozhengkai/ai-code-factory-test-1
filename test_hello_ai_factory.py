"""Tests for hello_ai_factory module."""

from hello_ai_factory import greet


def test_greet_returns_hello_ai_factory():
    assert greet() == 'hello ai factory'
