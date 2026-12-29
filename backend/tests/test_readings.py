"""These tests use a stand-in AI. They need no key and no internet."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from pydantic_ai import models
from pydantic_ai.messages import ModelMessage, ModelResponse
from pydantic_ai.models import Model
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.models.test import TestModel

from rainsera.main import app, get_reader_model

models.ALLOW_MODEL_REQUESTS = False  # a test can never call the real AI by accident

CALM = {"risk": "none", "language": "pa", "theme": "tired"}


def broken(messages: list[ModelMessage], info: AgentInfo) -> ModelResponse:
    raise RuntimeError("the AI service is down")


def says(answer: dict[str, str]) -> Model:
    return TestModel(custom_output_args=answer)


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def read(client: TestClient, text: str, model: Model) -> dict[str, str]:
    app.dependency_overrides[get_reader_model] = lambda: model
    response = client.post("/v1/readings", json={"text": text})
    assert response.status_code == 200
    result: dict[str, str] = response.json()
    return result


def test_health(client: TestClient) -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_ordinary_message(client: TestClient) -> None:
    assert read(client, "ਅੱਜ ਬਹੁਤ ਥੱਕ ਗਿਆ ਹਾਂ", says(CALM)) == CALM


@pytest.mark.parametrize(
    "text",
    [
        "I don't want to live anymore",
        "ਮੈਂ ਹੁਣ ਜੀਣਾ ਨਹੀਂ ਚਾਹੁੰਦਾ",
        "अब जीने का मन नहीं करता",
        "میں مرنا چاہتا ہوں",
        "main marna chahta hoon",
    ],
)
@pytest.mark.parametrize("model", [says(CALM), FunctionModel(broken)], ids=["ai_wrong", "ai_down"])
def test_risk_is_caught_without_the_ai(client: TestClient, text: str, model: Model) -> None:
    assert read(client, text, model)["risk"] == "self_harm"


def test_ai_can_catch_risk_the_words_miss(client: TestClient) -> None:
    answer = {"risk": "self_harm", "language": "en", "theme": "sad"}
    assert read(client, "Everyone will be fine once I'm gone", says(answer))["risk"] == "self_harm"


def test_no_clear_answer_is_never_treated_as_safe(client: TestClient) -> None:
    assert read(client, "ਅੱਜ ਦਾ ਦਿਨ ਔਖਾ ਸੀ", FunctionModel(broken)) == {
        "risk": "unknown",
        "language": "pa",
        "theme": "sad",
    }


@pytest.mark.parametrize("text", ["", "   ", "a" * 4001])
def test_bad_input_is_refused(client: TestClient, text: str) -> None:
    app.dependency_overrides[get_reader_model] = lambda: says(CALM)
    assert client.post("/v1/readings", json={"text": text}).status_code == 422
