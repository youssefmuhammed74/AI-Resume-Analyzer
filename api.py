from check_advisor import career_advice
from h11._abnf import status_code
from pathlib import Path
from tempfile import NamedTemporaryFile

from fastapi import FastAPI , UploadFile , File , Form , HTTPException

from backend.resume_parser import extract_text_from_pdf
from backend.analyzer import analyze_resume
from backend.matcher import match_resume_to_job
from backend.advisor import generate_career_advice




app = FastAPI(
    title="AI Resume Analyzer API",
    description="AI-powered resume analysis and job matching",
    version="1.0.0"
)


MAX_FILE_SIZE = 5 * 1024 * 1024


@app.get("/")

def home():
    return {
        "message":"AI Resume Analyzer API is running!"
    }

@app.post("/analyze")
async def analyze (
    resume: UploadFile = File(...) ,
    job_description : str = Form(...)
):
    if not job_description.strip():
        raise HTTPException(
            status_code=400 ,
            detail = "Job description cannot be empty."
        )
    if not resume.filename or Path(resume.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code = 400 ,
            detail = "Please upload a PDF resume."
        )

    file_content = await resume.read(MAX_FILE_SIZE +1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413 ,
            detail="Resume file is too large. Maximum size is 5 MB"
        )
    if not file_content.startswith(b"%PDF-"):
        raise HTTPException (
            status_code = 400 ,
            detail = "The uploaded file does not appear to be a valid PDF."
        )

    temp_path = None

    try:
        with NamedTemporaryFile(
            suffix = ".pdf" ,
            delete = False
        ) as temp_file:
                temp_file.write(file_content)
                temp_path = temp_file.name

        resume_text = extract_text_from_pdf(temp_path)

        resume_analysis = analyze_resume(resume_text)

        match_result = match_resume_to_job (
            resume = resume_analysis ,
            job_description= job_description
        ) 

        career_advice = generate_career_advice(
            resume = resume_analysis ,
            job_description= job_description ,
            match_result= match_result
        )

        return {
            "resume_analysis": resume_analysis.model_dump(),
            "job_matching": match_result ,
            "career_advice": career_advice.model_dump()
        }

    except  ValueError as error :
        raise HTTPException(
            status_code =400 ,
            detail = str(error)
        )
    
    except Exception:
        raise HTTPException (
            status_code = 500,
            detail = "An unexpected error occurred during resume analysis."
        )
    finally:
        if temp_path and Path(temp_path).exists():
            Path(temp_path).unlink()

        await resume.close()