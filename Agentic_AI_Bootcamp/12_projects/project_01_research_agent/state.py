"""
State Definition for Multi-Agent Research Assistant
===================================================
This module defines the shared state schema passed across nodes:
- Researcher Node: Fetches raw research literature and web data.
- Analyst Node: Extracts key quantitative insights, trends, and implications.
- Formatter Node: Synthesizes final polished executive briefing.
"""

from typing import Annotated, List, Optional
import operator
from pydantic import BaseModel, Field
from typing_extensions import TypedDict

class ResearchTopic(BaseModel):
    """Input specification for research topic."""
    topic: str = Field(..., description="The domain or subject to research")
    depth: str = Field(default="deep", description="Research depth: 'brief' or 'deep'")

class ResearchState(TypedDict):
    """Shared state dictionary representing the lifecycle of a research task."""
    topic: str
    depth: str
    raw_findings: Annotated[List[str], operator.add]
    key_takeaways: Annotated[List[str], operator.add]
    executive_summary: str
    status_log: Annotated[List[str], operator.add]
    is_complete: bool
