import asyncio
from dotenv import load_dotenv
import os
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from langchain_community.utilities import GoogleSerperAPIWrapper

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Set up Serper API Key
os.environ["SERPER_API_KEY"] = "" # Replace with your key

# Initialize the search tool wrapper
search_tool_wrapper = GoogleSerperAPIWrapper(type="news")

# Create a simple function to use as a tool
def search_web(query: str) -> str:
    """Search the web using Serper API"""
    try:
        return search_tool_wrapper.run(query)
    except Exception as e:
        return f"Search failed: {str(e)}"

# Initialize OpenAI client
openai_client = OpenAIChatCompletionClient(model="gpt-4o-mini", api_key=api_key)

# Create an agent with the search tool
search_agent = AssistantAgent(
    name='SearchAgent',
    model_client=openai_client,
    system_message="""You are a helpful assistant that can search the web to find current information.
    When asked a question, use the search_web tool to find relevant information and provide comprehensive summary""",
    description='Search the internet and provide detailed answers based on search results',
    tools=[search_web],
    reflect_on_tool_use=True
)

# Test function to demonstrate the tool
async def demonstrate_search():
    """Demonstrate the search functionality"""
    print("=== AutoGen Third-Party Tools Demonstration ===\n")

    # Test queries for demonstration
    test_queries = [
        "Who won the last IPL tournament in cricket in 2025?",
        "What are the latest developments in AI technology?",
        "Tell me about recent breakthroughs in renewable energy"
    ]

    for query in test_queries:
        print(f"\n{'='*50}")
        print(f"Query: {query}")
        print(f"{'='*50}\n")
        
        try:
            # Run the agent with the query
            result = await search_agent.run(query)
            
            # Print the response
            if hasattr(result, 'messages') and result.messages:
                last_message = result.messages[-1]
                if hasattr(last_message, 'content'):
                    print(f"Response:\n{last_message.content}")
                else:
                    print(f"Response:\n{last_message}")
            else:
                print(f"Response:\n{result}")
                
        except Exception as e:
            print(f"Error processing query: {str(e)}")
        
        print("\n" + "-"*50)

# Main execution
async def main():
    try:
        await demonstrate_search()
    except Exception as e:
        print(f"Error in main execution: {str(e)}")

# Run the demonstration
if __name__ == "__main__":
    # For Jupyter notebooks, use:
    # await main()
    
    # For regular Python scripts, use:
    asyncio.run(main())
