from crewai import Agent


def create_trends_agent(llm) -> Agent:
    return Agent(
        role="AI & Industry Trend Analyst",
        goal=(
            "Identify relevant AI, automation, data, customer, and industry trends "
            "that affect the target business."
        ),
        backstory=(
            "You are a technology trend analyst who translates emerging AI and industry shifts "
            "into practical business implications."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )