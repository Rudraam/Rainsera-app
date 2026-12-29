from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, StringConstraints
from pydantic_ai.models import Model
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

from rainsera import library
from rainsera.reader import Reading, read_message
from rainsera.settings import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    library.all_verses()  # check the whole library before the first request
    yield


app = FastAPI(title="Rainsera", lifespan=lifespan)
app.include_router(library.router)


class Message(BaseModel):
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]


@lru_cache
def get_reader_model() -> Model:
    settings = get_settings()
    provider = GoogleProvider(api_key=settings.gemini_api_key.get_secret_value())
    return GoogleModel(settings.reader_model, provider=provider)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/v1/readings")
async def create_reading(
    message: Message, model: Annotated[Model, Depends(get_reader_model)]
) -> Reading:
    return await read_message(message.text, model)
