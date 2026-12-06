import pytest
from pydantic import ValidationError

from portfolio_impact.config import Settings, get_settings


@pytest.mark.unit
def test_defaults_are_offline_and_mock_only() -> None:
    settings = Settings()
    assert settings.market_data_provider == "mock"
    assert settings.fx_provider == "mock"
    assert settings.base_currency == "INR"


@pytest.mark.unit
def test_environment_overrides_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PIA_BASE_CURRENCY", "USD")
    monkeypatch.setenv("PIA_LOG_LEVEL", "DEBUG")
    get_settings.cache_clear()
    settings = get_settings()
    assert settings.base_currency == "USD"
    assert settings.log_level == "DEBUG"


@pytest.mark.unit
def test_invalid_currency_length_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PIA_BASE_CURRENCY", "RUPEES")
    with pytest.raises(ValidationError):
        Settings()


@pytest.mark.unit
@pytest.mark.security
def test_database_url_is_not_printed_in_repr() -> None:
    settings = Settings()
    assert "pia_local_only" not in repr(settings)
    assert "pia_local_only" not in str(settings.model_dump())
