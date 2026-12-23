"""A free web search tool for the agent. No API key needed."""

from crewai.tools import BaseTool
from ddgs import DDGS
from pydantic import BaseModel, Field


class SearchInput(BaseModel):
    query: str = Field(description="Short search query, for example 'solar energy trends 2026'")


class WebSearchTool(BaseTool):
    name: str = "web_search"
    description: str = "Search the web. Returns titles, links and short summaries."
    args_schema: type[BaseModel] = SearchInput

    # Every link found is saved here, so the app can show the real sources
    sources: dict[str, str] = Field(default_factory=dict)

    def _run(self, query: str) -> str:
        try:
            results = DDGS().text(query, max_results=4)
        except Exception as error:
            return f"Search failed: {error}. Try a different query."

        lines = []
        for item in results:
            title = item.get("title", "No title")
            link = item.get("href", "")
            summary = item.get("body", "")[:300]  # short text saves tokens
            self.sources[link] = title
            lines.append(f"Title: {title}\nLink: {link}\nSummary: {summary}")

        return "\n\n".join(lines) or "No results found."
