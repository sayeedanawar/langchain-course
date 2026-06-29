from main import llm
from main import tools
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage




def test():
    agent=create_agent(model=llm,tools=tools)
    result=agent.invoke(
        {
            "messages":[
                HumanMessage(content="Search job in kolkata Gen AI + Java, 4.5+ YoE")
            ]
        }
    )
    print(result)



if __name__ == "__main__":
    test()