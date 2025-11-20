from strands import Agent
from strands_tools import use_computer

agent = Agent(tools=[use_computer])

result = agent.tool.use_computer(action="analyze_screen")
