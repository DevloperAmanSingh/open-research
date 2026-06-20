import pytest

from openresearch.providers.config import LLMSettings
from openresearch.providers.llm import LiteLLM


@pytest.mark.asyncio
async def test_acomplete_routes_role_to_model(monkeypatch):
    captured = {}

    async def fake_acompletion(*, model, messages, **kw):
        captured["model"] = model
        captured["messages"] = messages
        return type("R", (), {"choices": [type("C", (), {"message": type(
            "M", (), {"content": "hello"})()})()]})()

    import openresearch.providers.llm as llm_mod
    monkeypatch.setattr(llm_mod.litellm, "acompletion", fake_acompletion)

    llm = LiteLLM(LLMSettings(router="anthropic/claude-haiku-4-5-20251001"))
    out = await llm.acomplete("router", [{"role": "user", "content": "hi"}])

    assert out == "hello"
    assert captured["model"] == "anthropic/claude-haiku-4-5-20251001"
