from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

load_dotenv()


# 🔹 Structured Output Schema
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


# 🔹 LLM (OpenAI)
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

parser = PydanticOutputParser(pydantic_object=ResearchResponse)


# 🔹 Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a research assistant.
Answer the query using tools if needed.

IMPORTANT:
Return ONLY valid JSON in this format:
{format_instructions}
""",
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())


# 🔹 Tools
tools = [search_tool, wiki_tool, save_tool]


# 🔹 Agent
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)


# 🔹 Function for frontend
def run_research(query: str):
    raw_response = agent_executor.invoke({"query": query})

    try:
        structured_response = parser.parse(raw_response.get("output"))
        return structured_response
    except Exception as e:
        return {"error": str(e), "raw": raw_response}