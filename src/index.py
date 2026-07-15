import os
from dotenv import load_dotenv
from langchain.agents import create_agent

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
if openai_api_key is None:
    raise RuntimeError("OPENAI_API_KEY is not set in environment or .env file")

os.environ["OPENAI_API_KEY"] = openai_api_key


def get_weather(location: str) -> str:
    """Get the current weather for a given location."""
    return f"The current weather in {location} is sunny with a temperature of 25°C."


agent = create_agent(
    model="gpt-4o",
    tools=[get_weather],
    system_prompt="You are a helpful assistant.",
    debug=True,
)
response = agent.invoke(
    {"messages": [{"role": "user", "content": "What is the weather like in New York?"}]}
)
print(response["messages"][-1].content)
