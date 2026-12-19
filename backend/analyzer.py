import os

from dotenv import load_dotenv
from pydantic import BaseModel , Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()



class ResumeAnalysis(BaseModel):
    full_name: str | None = Field(
        default=None ,
        description="The candidate's full name"
    )

    email: str | None = Field(
        default=None ,
        description="the candidate's email address"
    )

    phone: str | None = Field(
        default = None ,
        description="the candidate's phone number"
    )

    professional_summary: str = Field(
        description="A short summary of the candidate's professional profile"
    )

    skills: list[str] = Field(
        description="Technical and professional skills found in the resume"
    )

    education: list[str] = Field(
        description="the candidate's education details"
    )

    experience: list[str] = Field(
        description="the candidate's work experience"
    )

    projects: list[str] = Field(
        description="Projects mentioned in the resume"
    )

    certifications: list[str] = Field(
        description="Certifications mentioned in the resume"
    )


api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from the .env file")

llm=ChatGroq(
    model=os.getenv("GROQ_MODEL","openai/gpt-oss-120b"),
    api_key= api_key ,
    temperature=0
)

structured_output = llm.with_structured_output(ResumeAnalysis)

prompt = ChatPromptTemplate.from_messages([
     (
        "system",
        """
        You are an expert resume analyst.

        Analyze the provided resume and extract information accurately.

        Rules:
        1. Only use information explicitly mentioned in the resume.
        2. Never invent skills, experience, education, or certifications.
        3. If personal information is missing, return null.
        4. If a list section is missing, return an empty list.
        5. Write the professional summary based only on the resume.
        6. Return the result using the requested structured schema.
        """
    ),
    (
        "human",
        "Analyze this resume:\n\n{resume_text}"
    )
])

resume_analysis_chain = prompt | structured_output


def analyze_resume(resume_text:str)-> ResumeAnalysis:
    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty")

    result = resume_analysis_chain.invoke({
        "resume_text": resume_text
    })

    return result