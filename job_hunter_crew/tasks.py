from crewai import Task
from textwrap import dedent

def create_tasks(job_researcher, resume_optimizer, cover_letter_writer, interview_preparer, preferences, base_cv):
    find_jobs = Task(
        description=dedent(f"""\
            Based on the following preferences, search the web to find at least 3 highly relevant job postings.
            Preferences: {preferences}
            
            For each job, scrape the job posting URL to get the full job description.
            Compile a list of these jobs including the company name, role title, URL, and full scraped job description.
            """),
        expected_output="A list of 3 job postings with their full descriptions and URLs.",
        agent=job_researcher
    )

    optimize_resume = Task(
        description=dedent(f"""\
            Using the output from the job research task (pick the BEST matching job from the list), 
            and the following Base CV, create a tailored version of the CV.
            
            Base CV:
            {base_cv}
            
            Highlight the skills and experiences that best align with the chosen job description.
            Ensure the format is clean Markdown and optimized for ATS systems. Do not invent new experiences, 
            only emphasize existing ones relevantly.
            """),
        expected_output="A fully tailored markdown CV optimized for the selected job.",
        agent=resume_optimizer,
        context=[find_jobs]
    )

    draft_cover_letter = Task(
        description=dedent(f"""\
            Using the best matching job selected in the previous task, and the newly optimized CV, 
            draft a compelling cover letter.
            
            The cover letter should be professional, engaging, and directly address the requirements 
            mentioned in the job description, showing why the candidate is a perfect fit.
            """),
        expected_output="A tailored, professional cover letter ready to be sent.",
        agent=cover_letter_writer,
        context=[optimize_resume, find_jobs]
    )

    draft_interview_prep = Task(
        description=dedent(f"""\
            Based on the selected job description and the optimized CV, generate a list of 5-7 
            likely interview questions. For each question, provide a suggested talking point or 
            strategy on how to answer it, referencing specific experiences from the CV.
            """),
        expected_output="A list of custom interview questions with suggested answering strategies.",
        agent=interview_preparer,
        context=[find_jobs, optimize_resume]
    )

    return find_jobs, optimize_resume, draft_cover_letter, draft_interview_prep
