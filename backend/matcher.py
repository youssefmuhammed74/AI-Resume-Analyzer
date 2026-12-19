from pydantic import BaseModel , Field
from langchain_core.prompts import ChatPromptTemplate

from backend.analyzer import llm , ResumeAnalysis

class JobRequirements(BaseModel):
    job_title: str = Field(
        description="The job title mentioned in the job description"
    )

    required_skills: list[str] = Field(
        description="Skills explicitly required for this job"
    )

    preferred_skills: list[str] = Field(
        description="Skills mentioned as preferred or nice to have"
    )



structured_job_llm = llm.with_structured_output(JobRequirements)


job_prompt = ChatPromptTemplate.from_messages([
     (
        "system",
        """
        You are an expert job description analyzer.

        Extract skills from the provided job description.

        Rules:
        1. Only extract skills explicitly mentioned.
        2. Separate required skills from preferred skills.
        3. Do not invent requirements.
        4. If a category is missing, return an empty list.
        5. Return the requested structured output.
        """
    ),
    (
        "human",
        "Analyze this job description:\n\n{job_description}"
    )
])

job_analysis_chain = job_prompt | structured_job_llm

SKILL_ALIASES = {
    "python": "python",
    "python programming": "python",
    "fast api": "fastapi",
    "fastapi": "fastapi",
    "lang chain": "langchain",
    "langchain": "langchain",
    "lang graph": "langgraph",
    "langgraph": "langgraph",
    "sql": "sql",
    "structured query language": "sql",
    "machine learning": "machine learning",
    "ml": "machine learning",
    "natural language processing": "nlp",
    "nlp": "nlp",
    "large language models": "llm",
    "large language model": "llm",
    "llms": "llm",
    "llm": "llm",
}

def normalize_skill (skill:str) -> str:
    cleaned_skill = " ".join(skill.casefold().strip().split())

    return SKILL_ALIASES.get(cleaned_skill , cleaned_skill)

def match_resume_to_job (
    resume: ResumeAnalysis,
    job_description: str
)-> dict:
    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    job_requirements = job_analysis_chain.invoke({
        "job_description": job_description
    })  

    resume_skills = {
        normalize_skill(skill)
        for skill in resume.skills
    }
    required_skills = {
        normalize_skill(skill)
        for skill in job_requirements.required_skills
    }

    preferred_skills = {
        normalize_skill(skill)
        for skill in job_requirements.preferred_skills
    }


    matched_required = resume_skills & required_skills
    missing_required = required_skills - resume_skills

    matched_preferred = resume_skills & preferred_skills
    missing_preferred = preferred_skills - resume_skills

    if required_skills:
        match_score = round(
            len(matched_required) / len(required_skills) * 100,
            2
        )
    else:
        match_score = 0.0

    return {
        "job_title": job_requirements.job_title,
        "match_score": match_score,
        "matched_required_skills": sorted(matched_required),
        "missing_required_skills": sorted(missing_required),
        "matched_preferred_skills": sorted(matched_preferred),
        "missing_preferred_skills": sorted(missing_preferred),
        "resume_skills": sorted(resume_skills),
    }



