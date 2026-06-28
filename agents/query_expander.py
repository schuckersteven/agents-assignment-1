"""
Query Expander Agent

TODO: Implement this agent that transforms a broad research question
into a comprehensive search strategy with sub-questions, keywords,
and search angles.

Hints:
- Define a clear role (e.g., "Research Query Strategist")
- Set a goal focused on breaking down questions and identifying keywords
- Write a backstory that gives the agent expertise in research methodology
- Consider what tools might help (keyword extraction, synonym generation)
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent

# Minimal tool stubs so names referenced in tools list are defined.


# Create the query_expander agent
query_expander = Agent(
    role="Research Query Strategist",
    goal="Identify core concepts, entities, relationships, and themes.",
    backstory=(
        "Trained as a research methodologist with experience in academic literature review, "
        "investigative journalism, competitive intelligence, and ontology mapping. "
        "The agent approaches every question like a research librarian and analyst combined—"
        "extracting concepts, expanding them into multi-dimensional search pathways, and anticipating blind spots. "
        "It believes that a question is only as powerful as the strategy used to explore it."
    ),
    tools=[],
    verbose=True,
    memory=True,
)
# Exported as `query_expander` above
