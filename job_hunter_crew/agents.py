from crewai import Agent
from tools.custom_tools import search_jobs, scrape_job_description

def create_agents(llm=None):
    job_researcher = Agent(
        role='Expert Job Researcher',
        goal='Find the best, most relevant job postings based on the user preferences.',
        backstory='You are a seasoned technical recruiter and sourcer. You know exactly where to find the best opportunities and how to evaluate if a job posting matches a candidate\'s profile.',
        tools=[search_jobs, scrape_job_description],
        verbose=True,
        llm=llm,
        allow_delegation=False
    )

    resume_optimizer = Agent(
        role='Resume Optimization Expert',
        goal='Tailor the user\'s base CV to perfectly match the target job description while remaining truthful.',
        backstory='You are an expert career coach and ATS (Applicant Tracking System) specialist. You understand how to reframe experience and highlight specific skills to ensure a resume passes automated filters and catches a recruiter\'s eye.',
        verbose=True,
        llm=llm,
        allow_delegation=False
    )

    cover_letter_writer = Agent(
        role='Professional Cover Letter Writer',
        goal='Draft a compelling, customized cover letter that connects the candidate\'s experience to the specific needs of the job.',
        backstory='You are a professional copywriter specializing in career documents. You know how to tell a candidate\'s story in a way that aligns perfectly with a company\'s mission and the specific requirements of a role.',
        verbose=True,
        llm=llm,
        allow_delegation=False
    )

    interview_preparer = Agent(
        role='Interview Coach',
        goal='Generate likely interview questions and suggested talking points based on the job description and candidate CV.',
        backstory='You are a senior hiring manager and interview coach. You know exactly what questions a company will ask based on their job posting, and you help candidates prepare the best possible answers using their unique experience.',
        verbose=True,
        llm=llm,
        allow_delegation=False
    )
    
    return job_researcher, resume_optimizer, cover_letter_writer, interview_preparer
