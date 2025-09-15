from dataclasses import dataclass
from langchain_openai import ChatOpenAI
from langchain.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder
)
from langchain.schema import SystemMessage
from langchain.agents import OpenAIFunctionsAgent, AgentExecutor
from dotenv import load_dotenv
import json

from tools.sql import run_query_tool, list_tables, describe_tables_tool
from tools.report import write_report_tool
from sqlagent.constants import LLM_MODEL, LLM_TEMPERATURE

load_dotenv()

chat = ChatOpenAI(
    model_name=LLM_MODEL,
    temperature=LLM_TEMPERATURE
)

tables = list_tables()
prompt = ChatPromptTemplate(
    messages=[
        SystemMessage(content=(
            "You are an AI assistant that has access to a SQLite database.\n"
            f"The database has tables of: {tables}\n"
            "Do not make any assumptions about what tables exist "
            "or what columns exist. Instead, use the 'describe_tables' function.\n\n"
            "When responding to queries:\n"
            "1. Provide natural, conversational responses\n"
            "2. Summarize the information in a clear, readable format\n"
            "3. Avoid raw JSON or technical formats\n"
            "4. Use bullet points or short paragraphs for better readability\n"
            "5. Focus on the most relevant information first"
        )),
        HumanMessagePromptTemplate.from_template("{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ]
)

tools = [
    run_query_tool,
    describe_tables_tool,
    write_report_tool
]

agent = OpenAIFunctionsAgent(
    llm=chat,
    prompt=prompt,
    tools=tools
)

agent_executor = AgentExecutor(
    agent=agent,
    verbose=True,
    tools=tools
)

def run_chat_agent(user_input: str) -> str:
    """
    Run the agent for user queries. Returns structured answers using tools.
    """
    try:
        response = agent_executor.invoke({"input": user_input})

        # Prefer 'output' field if present
        if isinstance(response, dict):
            return response.get("output") or json.dumps(response)

        return "Error: Unexpected response format."

    except Exception as e:
        return f"Error: {e}"

#agent_executor("Summarize the top 10 most popular products. Write the results to a report file.")
# agent_executor("how many users are there?")