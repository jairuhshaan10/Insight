from crewai import Task

from models.business_case import BusinessCase


def create_consultancy_tasks(case: BusinessCase, agents: dict) -> list[Task]:
    context = case.to_prompt_context()

    market_task = Task(
        description=(
            f"{context}\n"
            "Prepare a market analysis. Include customer segments, demand drivers, "
            "buying triggers, market opportunities, risks, and reasonable assumptions."
        ),
        expected_output=(
            "A structured Market Analysis section with customer segments, demand drivers, "
            "opportunities, risks, and assumptions."
        ),
        agent=agents["market"],
    )

    competitor_task = Task(
        description=(
            f"{context}\n"
            "Using the market analysis, prepare competitor intelligence. "
            "Identify direct, indirect, and substitute competitors. "
            "Compare likely positioning, strengths, weaknesses, and strategic gaps."
        ),
        expected_output=(
            "A structured Competitor Analysis section with competitor categories, "
            "positioning comparison, weaknesses, and strategic gaps."
        ),
        agent=agents["competitor"],
        context=[market_task],
    )

    trends_task = Task(
        description=(
            f"{context}\n"
            "Identify relevant AI and industry trends. "
            "Explain how each trend affects the company, its customers, operations, "
            "cost structure, or competitive position."
        ),
        expected_output=(
            "A structured Industry Trends section covering AI trends, customer trends, "
            "operational trends, and business implications."
        ),
        agent=agents["trends"],
        context=[market_task, competitor_task],
    )

    strategy_task = Task(
        description=(
            f"{context}\n"
            "Diagnose the main business problems and strategic opportunities. "
            "Prioritise them based on likely value, urgency, and feasibility. "
            "Define success metrics."
        ),
        expected_output=(
            "A structured Business Problems section with root causes, priorities, "
            "strategic opportunities, and success metrics."
        ),
        agent=agents["strategy"],
        context=[market_task, competitor_task, trends_task],
    )

    architecture_task = Task(
        description=(
            f"{context}\n"
            "Design practical AI recommendations. Include recommended AI use cases, "
            "data requirements, system architecture, implementation stages, risks, "
            "governance, and a realistic roadmap."
        ),
        expected_output=(
            "A structured AI Recommendations and Implementation Roadmap draft with "
            "use cases, architecture, data needs, timeline, risks, and governance."
        ),
        agent=agents["architect"],
        context=[market_task, competitor_task, trends_task, strategy_task],
    )

    proposal_task = Task(
        description=(
            f"{context}\n"
            "Write the final consultancy report in Markdown. "
            "Use exactly these top-level sections:\n"
            "1. Executive Summary\n"
            "2. Market Analysis\n"
            "3. Competitor Analysis\n"
            "4. Industry Trends\n"
            "5. Business Problems\n"
            "6. AI Recommendations\n"
            "7. Implementation Roadmap\n\n"
            "Make the report practical, professional, and suitable for a business audience."
        ),
        expected_output=(
            "A complete Markdown consultancy report with all seven required sections."
        ),
        agent=agents["writer"],
        context=[
            market_task,
            competitor_task,
            trends_task,
            strategy_task,
            architecture_task,
        ],
    )

    return [
        market_task,
        competitor_task,
        trends_task,
        strategy_task,
        architecture_task,
        proposal_task,
    ]