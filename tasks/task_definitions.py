"""
Task Definitions for Research Crew

TODO: Define the four sequential tasks:
1. Query Expansion - Break down the research question
2. Source Hunting - Search the paper corpus
3. Synthesis - Analyze and synthesize findings
4. Report Writing - Generate the literature review

Each task should:
- Have a clear description telling the agent what to do
- Specify the agent responsible
- Define expected_output format
- Use context parameter to pass information between tasks
"""

from agents import query_expander, report_writer, source_hunter, synthesizer
from crewai import Task


def create_research_tasks(research_question: str) -> list[Task]:
    """
    Create the task pipeline for a research question.

    Args:
        research_question: The user's research question

    Returns:
        List of 4 tasks in execution order

    TODO: Implement the four tasks below
    """

    # =========================================
    # Task 1: Query Expansion
    # =========================================
    # Break down the research question into sub-questions, keywords, and search angles
    expand_task = Task(
        description=(
            f"Expand the research question into a comprehensive search strategy: '{research_question}'."
            " Produce sub-questions, prioritized keywords, and several search angles to explore."
        ),
        agent=query_expander,
        expected_output=(
            "dict with keys: 'subquestions' (list of strings), 'keywords' (list of strings),"
            " and 'search_angles' (list of short descriptions)"
        ),
    )

    # =========================================
    # Task 2: Source Hunting
    # =========================================
    # Use the query strategy from the expansion task to find relevant passages
    search_task = Task(
        description=(
            "Search the curated paper corpus for relevant passages for each sub-question from the"
            " query strategy. Return multiple high-quality passages and metadata for each sub-question."
        ),
        agent=source_hunter,
        context=[expand_task],
        expected_output=(
            "list of passage records, each with keys: 'paper_id', 'passage', 'location', 'score'."
            " Aim for 8-12 relevant passages overall (or per sub-question where applicable)."
        ),
    )

    # =========================================
    # Task 3: Synthesis
    # =========================================
    # Analyze collected passages to identify themes, consensus, debates, contradictions, and gaps
    synthesis_task = Task(
        description=(
            "Synthesize the collected passages and the query strategy to identify major themes,"
            " points of agreement, active debates or contradictions, and gaps that suggest future work."
        ),
        agent=synthesizer,
        context=[expand_task, search_task],
        expected_output=(
            "dict with keys: 'themes' (list of {name, supporting_passages}), 'agreements',"
            " 'contradictions', and 'gaps' (each a list or structured summary)."
        ),
    )

    # =========================================
    # Task 4: Report Writing
    # =========================================
    # Produce a final literature review in Markdown using outputs from prior tasks
    report_task = Task(
        description=(
            "Write a well-structured literature review in Markdown using the expanded queries,"
            " sourced passages, and synthesis. Include Executive Summary, Introduction, Methodology,"
            " Findings (by theme), Discussion, Conclusion, and References."
        ),
        agent=report_writer,
        context=[expand_task, search_task, synthesis_task],
        expected_output=(
            "string containing Markdown-formatted literature review with sections: Executive Summary,"
            " Introduction, Methodology, Findings, Discussion, Conclusion, References."
        ),
    )

    # Return tasks in execution order
    return [expand_task, search_task, synthesis_task, report_task]
