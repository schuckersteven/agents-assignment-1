"""
Synthesizer Agent

TODO: Implement this agent that analyzes collected sources to identify
themes, agreements, contradictions, and gaps in the literature.

Hints:
- Define a role focused on synthesis and analysis
- Set a goal to identify themes, consensus, debates, and gaps
- Write a backstory emphasizing pattern recognition across sources
- This agent primarily reasons - may not need tools
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent

# Create the synthesizer agent
synthesizer = Agent(
    role="Synthesizer",
    goal=(
        "Identify themes, points of consensus, active debates, contradictions, and gaps across the"
        " collected sources; produce a prioritized, structured synthesis suitable for a literature review."
    ),
    backstory=(
        "A seasoned research synthesist and methodologist who excels at pattern recognition across"
        " heterogeneous academic sources. Skilled in clustering ideas, reconciling conflicting claims,"
        " and converting collections of passages into clear themes and actionable research directions."
    ),
    tools=[],
    verbose=True,
    memory=True,
)
# Exported as `synthesizer` above
