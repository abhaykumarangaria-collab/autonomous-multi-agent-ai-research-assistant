from langgraph.graph import END, START, StateGraph

from research_assistant.agents.analysis_agent import analysis_agent
from research_assistant.agents.report_agent import report_agent
from research_assistant.agents.research_agent import research_agent
from research_assistant.agents.verification_agent import verification_agent
from research_assistant.workflow.state import ResearchState


def build_research_graph():

    workflow = StateGraph(ResearchState)

    # Register agents as workflow nodes
    workflow.add_node("research", research_agent)
    workflow.add_node("analysis", analysis_agent)
    workflow.add_node("verification", verification_agent)
    workflow.add_node("report", report_agent)

    # Define execution sequence
    workflow.add_edge(START, "research")
    workflow.add_edge("research", "analysis")
    workflow.add_edge("analysis", "verification")
    workflow.add_edge("verification", "report")
    workflow.add_edge("report", END)

    return workflow.compile()
