from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from pydantic import BaseModel, Field

# from tavily import TavilyClient

# tavily = TavilyClient()

from langchain_tavily import TavilySearch

# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet
#     Args:
#         query: The query to search for
#     Return:
#         The search result

#     """
#     print(f"searching for {query}")
#     return tavily.search(query=query)


class Source(BaseModel):
    """Schema for a source used by agent"""

    url: str = Field(description="The url of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and source"""

    answer: str = Field(description="The agent's answer to the query")


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)
# tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")

    result = agent.invoke(
        {
            "messages": HumanMessage(
                content="Search job in kolkata Gen AI + Java, 4.5+ YoE"
            )
        }
    )

    print(result)


if __name__ == "__main__":
    main()
