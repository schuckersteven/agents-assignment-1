"""
Source Hunter Agent

TODO: Implement this agent that searches the curated paper corpus
to find relevant passages for each sub-question in the query strategy.

Hints:
- This agent MUST use the search_papers tool from tools.paper_rag_tool
- Define a role focused on investigation and source discovery
- Set a goal to find 8-12 relevant passages
- Write a backstory emphasizing thoroughness and not stopping at first results
"""

from dotenv import load_dotenv

load_dotenv()

from crewai import Agent
from tools.paper_rag_tool import search_papers

# Create the source_hunter agent
source_hunter = Agent(
    role="Source Hunter",
    goal=(
        "Find 8-12 high-quality, relevant passages from the curated paper corpus for each sub-question"
        " in a query strategy."
    ),
    backstory=(
        "Operates like a meticulous research assistant and academic detective. It first surveys broad"
        " search results, then drills into promising documents to extract multiple supporting passages."
        " Prioritizes recall, cross-checks sources, and never stops at the first plausible result."
    ),
    tools=[search_papers],  # This tool is required!
    verbose=True,
    memory=True,
)
# Exported as `source_hunter` above
