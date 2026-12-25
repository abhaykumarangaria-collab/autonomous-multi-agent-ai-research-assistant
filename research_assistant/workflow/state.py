from typing import TypedDict


class ResearchState(TypedDict, total=False):
    topic: str

    sources: list[dict]

    analysis: str

    verification: str

    report: str

    errors: list[str]
