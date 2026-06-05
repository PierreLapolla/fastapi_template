import pytest

from app.core.config import Settings, get_settings


def test_settings_defaults() -> None:
    settings = Settings()

    assert settings.api_key == "changeme"


def test_settings_env_override(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("API_KEY", "secret-value")
    settings = Settings()

    assert settings.api_key == "secret-value"


def test_get_settings_returns_cached_instance() -> None:
    get_settings.cache_clear()

    s1 = get_settings()
    s2 = get_settings()

    assert s1 is s2
