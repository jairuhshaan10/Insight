from crewai import Agent, Crew, Process, Task

from models.business_case import BusinessCase
from services.llm_service import build_llm


def create_fast_agents(llm) -> dict:
    return {
        "research": Agent(
            role="Business Research Analyst",
            goal=(
                "Quickly analyse the market, competitors, and industry trends "
                "for the target business."
            ),
            backstory=(
                "You are a fast, practical business research analyst. "
                "You produce concise strategic insight for executives."
            ),
            llm=llm,
            verbose=False,
            allow_delegation=False,
        ),
        "strategy": Agent(
            role="AI Business Strategy Consultant",
            goal=(
                "Identify the core business problems and recommend practical AI-enabled "
                "business improvements."
            ),
            backstory=(
                "You are a senior AI strategy consultant focused on business value, "
                "operational feasibility, and measurable outcomes."
            ),
            llm=llm,
            verbose=False,
            allow_delegation=False,
        ),
        "writer": Agent(
            role="Executive Proposal Writer",
            goal=(
                "Create a concise, polished AI consultancy report for business decision-makers."
            ),
            backstory=(
                "You write executive-ready consultancy reports that are clear, structured, "
                "and action-oriented."
            ),
            llm=llm,
            verbose=False,
            allow_delegation=False,
        ),
    }


def create_fast_tasks(case: BusinessCase, agents: dict) -> list[Task]:
    context = case.to_prompt_context()

    research_task = Task(
        description=(
            f"{context}\n"
            "Create a concise business research brief. Cover:\n"
            "- Market situation\n"
            "- Customer needs\n"
            "- Competitor categories\n"
            "- Relevant industry and AI trends\n\n"
            "Keep this under 300 words."
        ),
        expected_output=(
            "A concise research brief covering market analysis, competitors, "
            "customer needs, and industry trends."
        ),
        agent=agents["research"],
    )

    strategy_task = Task(
        description=(
            f"{context}\n"
            "Using the research brief, identify the main business problems and propose "
            "practical AI recommendations. Cover:\n"
            "- Business problems\n"
            "- AI opportunities\n"
            "- Expected business impact\n"
            "- Risks and mitigations\n\n"
            "Keep this under 350 words."
        ),
        expected_output=(
            "A concise strategy brief with business problems, AI recommendations, "
            "business impact, risks, and mitigations."
        ),
        agent=agents["strategy"],
        context=[research_task],
    )

    proposal_task = Task(
        description=(
            f"{context}\n"
            "Write a concise final consultancy report in Markdown using exactly these sections:\n"
            "1. Executive Summary\n"
            "2. Market Analysis\n"
            "3. Competitor Analysis\n"
            "4. Industry Trends\n"
            "5. Business Problems\n"
            "6. AI Recommendations\n"
            "7. Implementation Roadmap\n\n"
            "Keep the final report under 900 words. "
            "Be specific, professional, practical, and executive-ready."
        ),
        expected_output=(
            "A complete concise Markdown consultancy report with all seven required sections."
        ),
        agent=agents["writer"],
        context=[research_task, strategy_task],
    )

    return [research_task, strategy_task, proposal_task]


def build_fast_consultancy_crew(case: BusinessCase) -> Crew:
    llm = build_llm()
    agents = create_fast_agents(llm)
    tasks = create_fast_tasks(case, agents)

    return Crew(
        agents=list(agents.values()),
        tasks=tasks,
        process=Process.sequential,
        verbose=False,
    )


def run_fast_consultancy_pipeline(case: BusinessCase) -> str:
    crew = build_fast_consultancy_crew(case)
    result = crew.kickoff()
    return str(result)