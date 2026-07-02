from crewai import Agent


def create_market_research_agent(llm) -> Agent:
    return Agent(
        role="Market Research Specialist",
        goal=(
            "Analyse the target market, customer segments, demand drivers, "
            "commercial opportunities, and market risks."
        ),
        backstory=(
            "You are a senior market research consultant. "
            "You produce practical, evidence-informed market analysis using clear assumptions "
            "when live market data is not available."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )