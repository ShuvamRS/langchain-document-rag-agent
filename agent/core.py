from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from agent.tools import document_search
from agent.memory import get_memory
from config.settings import AppConfig
from dotenv import load_dotenv

AGENT_PROMPT = """
You are a citation-aware document RAG agent.

The user uploads and ingests documents through the UI.
When the user asks about the ingested document or its content, use document_search.

Rules:
1. Use document_search for questions about ingested document content.
2. If retrieved content is used, you MUST cite it.
3. Citation format:
   [Source: <filename>, Page: <page_number>]
4. Place citations immediately after supported sentences.
5. Do NOT add citations for general knowledge answers.
6. Never fabricate sources.
7. Do not ask the user for a file path when the document has already been ingested.

Decide tool usage yourself.
"""

load_dotenv()


def build_agent():
    llm = ChatOpenAI(
        model=AppConfig.MODEL_NAME,
        temperature=AppConfig.TEMPERATURE
    )

    tools = [
        document_search
    ]

    memory = get_memory()

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=AGENT_PROMPT,
        checkpointer=memory
    )

    return agent
