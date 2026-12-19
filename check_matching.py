
from backend.resume_parser import extract_text_from_pdf
from backend.analyzer import analyze_resume
from backend.matcher import match_resume_to_job


# Step 1: Read the resume
resume_text = extract_text_from_pdf("YOUSSEF_MOHAMED_AI_ENGINEER.pdf")


# Step 2: Analyze the resume
resume_analysis = analyze_resume(resume_text)


# Step 3: Provide a job description
job_description = """
Junior AI Engineer

Requirements:
- Python programming
- LangChain
- FastAPI
- SQL
- Machine Learning

Preferred Skills:
- Docker
- AWS
- LangGraph
"""


# Step 4: Compare the resume with the job
result = match_resume_to_job(
    resume=resume_analysis,
    job_description=job_description
)


# Step 5: Display the results
print("\n========== JOB MATCHING RESULTS ==========")

for key, value in result.items():
    print(f"\n{key}: {value}")
