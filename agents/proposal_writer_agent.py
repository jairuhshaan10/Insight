from crewai import Agent


def create_proposal_writer_agent(llm) -> Agent:
    return Agent(
        role="Executive Proposal Writer",
        goal=(
            "Combine specialist analysis into a polished, structured, executive-level "
            "AI consultancy report."
        ),
        backstory=(
            "You write clear consulting proposals for business leaders. "
            "Your reports are concise, practical, structured, and action-oriented."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )