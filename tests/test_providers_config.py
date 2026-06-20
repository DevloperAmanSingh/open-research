from openresearch.providers.config import LLMSettings, resolve_device


def test_model_for_role():
    s = LLMSettings(synthesis="anthropic/claude-opus-4-8",
                    router="anthropic/claude-haiku-4-5-20251001")
    assert s.model_for("synthesis") == "anthropic/claude-opus-4-8"
    assert s.model_for("router") == "anthropic/claude-haiku-4-5-20251001"


def test_model_for_unknown_role_raises():
    import pytest
    with pytest.raises(KeyError):
        LLMSettings().model_for("nonexistent")


def test_resolve_device_explicit_wins():
    assert resolve_device("cpu") == "cpu"
