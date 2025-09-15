from dataclasses import dataclass
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.schema import SystemMessage
from langchain.agents import create_react_agent, AgentExecutor
from langchain.memory import ConversationBufferMemory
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

# Create memory for conversation history
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

tables = list_tables()
prompt = ChatPromptTemplate.from_messages([
    SystemMessage(content=(
        "You are a helpful AI assistant that uses the ReAct framework to solve tasks.\n"
        f"The database has tables of: {tables}\n"
        "Do not make any assumptions about what tables exist "
        "or what columns exist. Instead, use the 'describe_tables' function.\n\n"
        "Follow these steps:\n"
        "1. Thought: Think about what you need to do\n"
        "2. Action: Choose a tool to use\n"
        "3. Observation: See what the tool returns\n"
        "4. Thought: Think about the result\n"
        "5. Final Answer: Provide the final response\n\n"
        "When responding to queries:\n"
        "1. Provide natural, conversational responses\n"
        "2. Summarize the information in a clear, readable format\n"
        "3. Avoid raw JSON or technical formats\n"
        "4. Use bullet points or short paragraphs for better readability\n"
        "5. Focus on the most relevant information first"
    )),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

tools = [
    run_query_tool,
    describe_tables_tool,
    write_report_tool
]

agent = create_react_agent(
    llm=chat,
    tools=tools,
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True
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