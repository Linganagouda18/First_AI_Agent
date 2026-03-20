from langchain.tools import StructuredTool
import wikipedia


# ✅ Wikipedia Tool
def wiki_search(query: str) -> str:
    try:
        return wikipedia.summary(query, sentences=3)
    except Exception as e:
        return f"Wiki error: {str(e)}"


wiki_tool = StructuredTool.from_function(
    func=wiki_search,
    name="wiki_tool",
    description="Search Wikipedia for information about a topic"
)


# ✅ Search Tool
def search_tool_func(query: str) -> str:
    return f"Search results for '{query}' (mock data)"


search_tool = StructuredTool.from_function(
    func=search_tool_func,
    name="search_tool",
    description="Search the web for latest information"
)


# ✅ Save Tool
def save_tool_func(data: str) -> str:
    with open("output.txt", "a", encoding="utf-8") as f:
        f.write(data + "\n")
    return "Saved successfully"


save_tool = StructuredTool.from_function(
    func=save_tool_func,
    name="save_tool",
    description="Save content to a file"
)