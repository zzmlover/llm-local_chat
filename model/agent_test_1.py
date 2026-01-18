import requests
from langchain.agents import create_agent
from langchain_ollama import ChatOllama


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"{city}天气晴朗!"


model = ChatOllama(model='qwen3:8b', base_url='http://localhost:11434')
agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="你是一个智能助手",
)

if __name__ == "__main__":
    # Run the agent
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "北京天气如何"}]}
    )
    print(result)
