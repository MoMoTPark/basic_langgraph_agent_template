import asyncio
from app.graphs.chat_agent import agent_builder
from langchain.messages import HumanMessage


async def main():
    agent = agent_builder()

    usr_mssg = "What can you help me with?"
    query = HumanMessage(content=usr_mssg)

    response = await agent.ainvoke({"messages": [query]})

    final_message = response["messages"][-1]
    print(final_message.content)


if __name__ == "__main__":
    asyncio.run(main())