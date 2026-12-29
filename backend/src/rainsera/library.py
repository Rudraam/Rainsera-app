"""The verse library. People chose these verses. The app reads them and never changes them."""

from functools import cache
from importlib.resources import files
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, ConfigDict, TypeAdapter, field_validator

from rainsera.reader import Language, Theme

LANGUAGE_NAMES = {
    "Punjabi": Language.punjabi,
    "Hindi": Language.hindi,
    "Urdu": Language.urdu,
    "English": Language.english,
}


class Verse(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: str
    poet: str
    died: int
    language: Language
    source: str
    meaning: str
    scripts: dict[str, str]
    first: list[Theme]  # situations where this verse can comfort
    second: list[Theme]  # situations where this verse can lift

    @field_validator("language", mode="before")
    @classmethod
    def use_language_code(cls, value: str) -> str:
        return LANGUAGE_NAMES.get(value, value)


class VersePage(BaseModel):
    total: int
    items: list[Verse]


@cache
def all_verses() -> dict[str, Verse]:
    """Read once. A mistake in the file stops the server instead of reaching a person."""
    raw = files("rainsera").joinpath("data/verses.json").read_bytes()
    verses = TypeAdapter(list[Verse]).validate_json(raw)
    by_id = {verse.id: verse for verse in verses}
    if len(by_id) != len(verses):
        raise ValueError("two verses have the same id")
    return by_id


router = APIRouter(prefix="/v1/verses", tags=["verses"])


@router.get("")
async def list_verses(
    language: Language | None = None,
    theme: Theme | None = None,
    poet: str | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> VersePage:
    found = [
        verse
        for verse in all_verses().values()
        if (language is None or verse.language is language)
        and (theme is None or theme in verse.first or theme in verse.second)
        and (poet is None or poet.casefold() in verse.poet.casefold())
    ]
    return VersePage(total=len(found), items=found[offset : offset + limit])


@router.get("/{verse_id}")
async def get_verse(verse_id: str) -> Verse:
    verse = all_verses().get(verse_id)
    if verse is None:
        raise HTTPException(status_code=404, detail="Verse not found")
    return verse
