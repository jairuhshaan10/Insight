from crewai import Agent


def create_competitor_agent(llm) -> Agent:
    return Agent(
        role="Competitor Intelligence Analyst",
        goal=(
            "Identify likely competitors, evaluate their positioning, "
            "and expose strategic gaps the target company can exploit."
        ),
        backstory=(
            "You specialise in competitor mapping, market positioning, "
            "customer value propositions, and differentiation strategy."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )