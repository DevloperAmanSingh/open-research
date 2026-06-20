import os

import litellm

from openresearch.providers.base import Message
from openresearch.providers.config import LLMSettings


class LiteLLM:
    """LLM provider backed by LiteLLM. Routes role -> model and traces via Langfuse."""

    def __init__(self, settings: LLMSettings | None = None) -> None:
        self.settings = settings or LLMSettings()
        if os.getenv("OPENRESEARCH_LANGFUSE__PUBLIC_KEY"):
            litellm.success_callback = ["langfuse"]
            litellm.failure_callback = ["langfuse"]

    async def acomplete(self, role: str, messages: list[Message], **kwargs: object) -> str:
        model = self.settings.model_for(role)
        resp = await litellm.acompletion(model=model, messages=messages, **kwargs)
        return resp.choices[0].message.content or ""
