from crewai import Crew, Process

from agents import (
    create_competitor_agent,
    create_market_research_agent,
    create_proposal_writer_agent,
    create_solutions_architect_agent,
    create_strategy_agent,
    create_trends_agent,
)
from models.business_case import BusinessCase
from services.llm_service import build_llm
from tasks.consultancy_tasks import create_consultancy_tasks


def create_agents(llm) -> dict:
    return {
        "market": create_market_research_agent(llm),
        "competitor": create_competitor_agent(llm),
        "trends": create_trends_agent(llm),
        "strategy": create_strategy_agent(llm),
        "architect": create_solutions_architect_agent(llm),
        "writer": create_proposal_writer_agent(llm),
    }


def build_consultancy_crew(case: BusinessCase) -> Crew:
    llm = build_llm()
    agents = create_agents(llm)
    tasks = create_consultancy_tasks(case, agents)

    return Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=True,
    )


def run_consultancy_pipeline(case: BusinessCase) -> str:
    crew = build_consultancy_crew(case)
    result = crew.kickoff()
    return str(result)