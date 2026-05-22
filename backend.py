import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from crewai import LLM
from langchain_community.tools import DuckDuckGoSearchRun
from crewai.tools import tool  # <-- We added this import!

# 1. Securely load the API key from your .env file
load_dotenv()

# 2. CREATE THE TRANSLATOR WRAPPER FOR DUCKDUCKGO
@tool("Web Search Tool")
def search_tool(query: str) -> str:
    """Search the web for information on a given topic to gather current data."""
    return DuckDuckGoSearchRun().invoke(query)

def run_cofounder_crew(project_idea: str) -> str:
    """Executes the AI co-founder crew and returns their strategy."""
    
    # Initialize Llama 3.1  #earlier it was gemini 1.5 pro
    llm = LLM(
        model="groq/llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        max_tokens=600
    )

    # 3. Define the Agents
    researcher = Agent(
        role='Lead Market Researcher',
        goal='Identify competitor weaknesses and genuine user pain points.',
        backstory='You are a seasoned market analyst obsessed with finding gaps in the market. You rely on hard data and user feedback.',
        allow_delegation=False,
        tools=[search_tool],  # <-- We are now using the wrapped tool here!
        llm=llm,
        verbose=False
    )

    pm = Agent(
        role='Chief Product Officer',
        goal='Synthesize market research into a lean, actionable MVP specification.',
        backstory='You are a ruthless prioritizer. You focus only on features that solve immediate, high-value problems.',
        allow_delegation=False,
        llm=llm,
        verbose=True
    )

    # 4. Define the Tasks
    task_research = Task(
        description=f'Analyze the market for this specific idea/module: {project_idea}. Find current alternatives, their major flaws, and what users actually complain about.',
        expected_output='A bulleted report of 3-5 major market gaps and user pain points.',
        agent=researcher
    )

    task_product_spec = Task(
        description='Based on the market research, define the top 3 core features for an MVP. Explain why these specific features address the identified gaps.',
        expected_output='A brief MVP spec focusing strictly on the highest-ROI features.',
        agent=pm
    )

    # 5. Assemble and Run the Crew
    crew = Crew(
        agents=[researcher, pm],
        tasks=[task_research, task_product_spec],
        process=Process.sequential 
    )

    # Kickoff the process and return the result
    result = crew.kickoff()
    return str(result)