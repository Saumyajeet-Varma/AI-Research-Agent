from langchain.agents import create_tool_calling_agent, AgentExecutor

from app.llm import get_llm
from app.prompts import get_prompt
from app.tools import search_tool, wiki_tool, save_tool


def get_agent_executor():
    llm = get_llm()
    prompt = get_prompt()

    tools = [search_tool, wiki_tool, save_tool]

    agent = create_tool_calling_agent(
        llm=llm,
        prompt=prompt,
        tools=tools
    )

    return AgentExecutor(agent=agent, tools=tools, verbose=True)