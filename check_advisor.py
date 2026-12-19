
import json

from backend.resume_parser import extract_text_from_pdf
from backend.analyzer import analyze_resume
from backend.matcher import match_resume_to_job
from backend.advisor import generate_career_advice


# Step 1: Extract resume text
resume_text = extract_text_from_pdf("YOUSSEF_MOHAMED_AI_ENGINEER.pdf")


# Step 2: Analyze resume
resume_analysis = analyze_resume(resume_text)


# Step 3: Define job description
job_description = """
Junior AI Engineer

Required Skills:
- Python
- LangChain
- FastAPI
- SQL
- Machine Learning

Preferred Skills:
- Docker
- AWS
- LangGraph
"""


# Step 4: Match resume with job
match_result = match_resume_to_job(
    resume=resume_analysis,
    job_description=job_description
)


# Step 5: Generate career advice
career_advice = generate_career_advice(
    resume=resume_analysis,
    job_description=job_description,
    match_result=match_result
)


# Step 6: Display results
print("\n========== CAREER IMPROVEMENT PLAN ==========")

print(
    json.dumps(
        career_advice.model_dump(),
        indent=2,
        ensure_ascii=False
    )
)
