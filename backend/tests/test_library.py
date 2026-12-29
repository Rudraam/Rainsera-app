from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from rainsera.library import all_verses
from rainsera.main import app
from rainsera.reader import Language, Theme


@pytest.fixture
def client() -> Iterator[TestClient]:
    with TestClient(app) as test_client:
        yield test_client


def test_every_verse_is_complete() -> None:
    assert len(all_verses()) == 224
    for verse in all_verses().values():
        assert verse.poet and verse.source and verse.meaning
        assert verse.scripts and all(text.strip() for text in verse.scripts.values())


def test_no_verse_that_needs_permission() -> None:
    assert not [v.id for v in all_verses().values() if "batalvi" in (v.poet + v.source).lower()]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize("theme", list(Theme))
def test_every_situation_has_a_comforting_verse(language: Language, theme: Theme) -> None:
    # Hindi readers may also be shown Urdu verses, because Ghalib is stored in both scripts.
    allowed = {language, Language.urdu} if language is Language.hindi else {language}
    assert any(theme in v.first for v in all_verses().values() if v.language in allowed)


def test_grief_never_gets_a_cheerful_verse() -> None:
    assert not [v.id for v in all_verses().values() if Theme.loss in v.second]


def test_filters_work_together(client: TestClient) -> None:
    body = client.get("/v1/verses", params={"language": "pa", "theme": "tired"}).json()
    assert 0 < body["total"] < 137
    for verse in body["items"]:
        assert verse["language"] == "pa"
        assert "tired" in verse["first"] + verse["second"]


def test_poet_search_ignores_capitals(client: TestClient) -> None:
    body = client.get("/v1/verses", params={"poet": "ghalib"}).json()
    assert body["total"] == 38


def test_pages_do_not_overlap(client: TestClient) -> None:
    one = client.get("/v1/verses", params={"limit": 5}).json()
    two = client.get("/v1/verses", params={"limit": 5, "offset": 5}).json()
    assert one["total"] == 224
    ids = {v["id"] for v in one["items"] + two["items"]}
    assert len(ids) == 10


def test_read_one(client: TestClient) -> None:
    verse = client.get("/v1/verses", params={"limit": 1}).json()["items"][0]
    assert client.get(f"/v1/verses/{verse['id']}").json() == verse
    assert client.get("/v1/verses/not-a-verse").status_code == 404


@pytest.mark.parametrize(
    "query", ["language=fr", "theme=angry", "limit=0", "limit=101", "offset=-1"]
)
def test_bad_filters_are_refused(client: TestClient, query: str) -> None:
    assert client.get(f"/v1/verses?{query}").status_code == 422


def test_library_is_read_only(client: TestClient) -> None:
    verse_id = next(iter(all_verses()))
    assert client.post("/v1/verses", json={}).status_code == 405
    assert client.delete(f"/v1/verses/{verse_id}").status_code == 405
