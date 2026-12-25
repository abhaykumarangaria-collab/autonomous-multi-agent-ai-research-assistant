from research_assistant.services.search import search_web


def research_agent(state: dict) -> dict:

    topic = state["topic"]

    print("\n[Research Agent] Searching the web...")

    sources = search_web(
        query=topic,
        max_results=5,
    )

    if not sources:
        raise RuntimeError("Research Agent could not find any sources.")

    print(f"[Research Agent] Found {len(sources)} sources.")

    return {"sources": sources}
