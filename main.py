# from torch import mode
# from asyncio import tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()


#setup our model
model= ChatOpenAI(
    model="gpt-5-nano",
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

#connect to the fire from MCP server and specify the server model
server_params = StdioServerParameters(
   command="C:\\Program Files\\nodejs\\npx.cmd",
   env={ 
        "FIRECRAWL_API_KEY": os.getenv("FIRECRAWL_API_KEY"),
   },
    args=["firecrawl-mcp"]
)


# the main function :
#connect to the MCP server and start using it
async def main():
    #connect to the mcp(client) which is running on our local computer
    async with stdio_client(server_params)as (read,write):
        #create a new session
        async with ClientSession(read,write) as session:
            #initialize the session
            await session.initialize()
            #load the tool
            tools = await load_mcp_tools(session)
            #create the agent
            agent = create_agent(model, tools)

            #in order to use the agent we need to have a prompt
            messages = [
                {
                    "role":"system",
                    "content": "You are a helpful assistant that can scrape websites, crawl pages, and extract data using Firecrawl tools. Think step by step and use the appropriate tools to help the user."
                }
            ]

            print("Available Tools- ",*[tool.name for tool in tools])
            print("-" *60)

            while True:
                user_input = input("\nYou: ")
                if user_input == "quit":
                    print("Goodbye")
                    break
                
                messages.append({"role":"user",
                                 "content": user_input[:175000]})
                
                #calling the agent
                try:
                    agent_response = await agent.ainvoke({"messages": messages})

                    ai_message = agent_response["messages"][-1].content
                    print("\nAgent:", ai_message)
                except Exception as e:
                    print("Error:", e)

if __name__ == "__main__":
    asyncio.run(main())