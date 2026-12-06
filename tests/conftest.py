"""Shared pytest fixtures.

Network guard: tests must run offline. Any attempt to open a real socket fails
the test, so an accidental live call cannot slip into the suite.
"""

from __future__ import annotations

import socket
from collections.abc import Iterator

import pytest

from portfolio_impact.config import get_settings


@pytest.fixture(autouse=True)
def _block_network(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    def _blocked(*args: object, **kwargs: object) -> None:
        raise RuntimeError("Network access is blocked in tests. Use a mock provider.")

    monkeypatch.setattr(socket.socket, "connect", _blocked)
    monkeypatch.setattr(socket, "create_connection", _blocked)
    yield


@pytest.fixture(autouse=True)
def _fresh_settings(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Each test starts with a clean settings cache and the 'test' environment."""
    monkeypatch.setenv("PIA_APP_ENV", "test")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
