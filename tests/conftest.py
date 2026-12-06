"""Shared pytest fixtures.

Network guard: tests must run offline. Outbound connections to non-loopback
addresses fail the test. Loopback (127.0.0.1 / ::1) stays allowed because the
Windows asyncio event loop uses a local socket pair internally.
"""

from __future__ import annotations

import socket
from collections.abc import Iterator
from typing import Any

import pytest

from portfolio_impact.config import get_settings

_LOOPBACK_HOSTS = frozenset({"127.0.0.1", "::1", "localhost"})


def _is_loopback(address: Any) -> bool:
    host = address[0] if isinstance(address, tuple) and address else address
    return isinstance(host, str) and host in _LOOPBACK_HOSTS


@pytest.fixture(autouse=True)
def _block_network(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    real_connect = socket.socket.connect
    real_create_connection = socket.create_connection

    def _guarded_connect(self: socket.socket, address: Any) -> None:
        if _is_loopback(address):
            real_connect(self, address)
            return
        raise RuntimeError("Network access is blocked in tests. Use a mock provider.")

    def _guarded_create_connection(address: Any, *args: Any, **kwargs: Any) -> socket.socket:
        if _is_loopback(address):
            return real_create_connection(address, *args, **kwargs)
        raise RuntimeError("Network access is blocked in tests. Use a mock provider.")

    monkeypatch.setattr(socket.socket, "connect", _guarded_connect)
    monkeypatch.setattr(socket, "create_connection", _guarded_create_connection)
    yield


@pytest.fixture(autouse=True)
def _fresh_settings(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """Each test starts with a clean settings cache and the 'test' environment."""
    monkeypatch.setenv("PIA_APP_ENV", "test")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()