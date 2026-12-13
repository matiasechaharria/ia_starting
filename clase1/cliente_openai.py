"""Cliente real de OpenAI."""

from openai import AsyncOpenAI

from base import BaseLLMClient
from config import settings
from schemas import ModelResponse


class OpenAIClient(BaseLLMClient):
    def __init__(self):
        # AsyncOpenAI es la versión asíncrona del SDK (la que se usa con await)
        self.client = AsyncOpenAI(api_key=settings.openai_api_key.get_secret_value())
        self.model = settings.openai_model

    async def generate(self, messages, params):
        resp = await self.client.chat.completions.create(
            model=self.model,
            messages=[m.model_dump() for m in messages],  # Pydantic → dict
            temperature=params.temperature,
            max_completion_tokens=params.max_tokens,
        )
        texto = resp.choices[
            0
        ].message.content  # en OpenAI el texto viene en choices[0].message.content
        return ModelResponse(provider="openai", content=texto)

    async def stream(self, messages, params):
        respuesta = await self.client.chat.completions.create(
            model=self.model,
            messages=[m.model_dump() for m in messages],
            temperature=params.temperature,
            max_completion_tokens=params.max_tokens,
            stream=True,  # pedimos la respuesta de a pedazos
        )
        async for chunk in respuesta:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
