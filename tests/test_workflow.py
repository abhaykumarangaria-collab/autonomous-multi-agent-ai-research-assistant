import research_assistant.agents.analysis_agent as analysis_module
import research_assistant.agents.report_agent as report_module
import research_assistant.agents.research_agent as research_module
import research_assistant.agents.verification_agent as verification_module
from research_assistant.workflow.graph import build_research_graph


def test_complete_research_workflow(monkeypatch):

    # Mock web research
    monkeypatch.setattr(
        research_module,
        "search_web",
        lambda query, max_results: [
            {
                "title": "Test Research",
                "url": "https://example.com/research",
                "content": "Example research evidence.",
                "score": 0.95,
            }
        ],
    )

    # Mock LLM calls
    class FakeLLM:
        pass

    for module in [
        analysis_module,
        verification_module,
        report_module,
    ]:
        monkeypatch.setattr(
            module,
            "get_llm",
            lambda **kwargs: FakeLLM(),
        )

    monkeypatch.setattr(
        analysis_module,
        "get_response",
        lambda llm, prompt: "Test analysis completed.",
    )

    monkeypatch.setattr(
        verification_module,
        "get_response",
        lambda llm, prompt: "SUPPORTED: Test claim.",
    )

    monkeypatch.setattr(
        report_module,
        "get_response",
        lambda llm, prompt: "# Test Research Report",
    )

    # Build and execute graph
    graph = build_research_graph()

    result = graph.invoke(
        {
            "topic": "Artificial Intelligence in Education",
            "sources": [],
            "analysis": "",
            "verification": "",
            "report": "",
            "errors": [],
        }
    )

    assert len(result["sources"]) == 1

    assert result["analysis"] == "Test analysis completed."

    assert "SUPPORTED" in result["verification"]

    assert result["report"] == "# Test Research Report"
