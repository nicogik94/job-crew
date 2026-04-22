import os
import yaml
from dotenv import load_dotenv
from crewai import Crew, Process
from langchain_openai import ChatOpenAI

from agents import create_agents
from tasks import create_tasks

def run_job_hunter(api_key, preferences, base_cv):
    os.environ["OPENAI_API_KEY"] = api_key
    
    # Initialize LLM
    # Note: CrewAI automatically uses the OPENAI_API_KEY environment variable
    llm = "gpt-4o-mini"

    # Create Agents
    job_researcher, resume_optimizer, cover_letter_writer, interview_preparer = create_agents(llm)

    # Create Tasks
    find_jobs, optimize_resume, draft_cover_letter, draft_interview_prep = create_tasks(
        job_researcher, resume_optimizer, cover_letter_writer, interview_preparer, preferences, base_cv
    )

    # Assemble Crew
    job_hunter_crew = Crew(
        agents=[job_researcher, resume_optimizer, cover_letter_writer, interview_preparer],
        tasks=[find_jobs, optimize_resume, draft_cover_letter, draft_interview_prep],
        process=Process.sequential,
        verbose=True
    )

    print("Starting the Job Hunter Crew...")
    try:
        result = job_hunter_crew.kickoff()
        return str(result)
    except Exception as e:
        return f"An error occurred during execution: {e}"
