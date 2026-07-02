from crewai import Agent


def create_solutions_architect_agent(llm) -> Agent:
    return Agent(
        role="AI Solutions Architect",
        goal=(
            "Design realistic AI solutions, data flows, operating models, "
            "implementation phases, risks, and governance controls."
        ),
        backstory=(
            "You are a production-minded AI systems architect. "
            "You design AI solutions that are practical, secure, maintainable, "
            "cost-aware, and aligned to business value."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )