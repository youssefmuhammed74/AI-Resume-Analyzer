# AI Resume Analyzer & Job Matcher
<img width="1919" height="905" alt="image" src="https://github.com/user-attachments/assets/f3f03bd6-e8ef-4054-903b-ca813e459377" />


An AI-powered application that analyzes resumes, matches candidate skills against job descriptions, and generates personalized career improvement recommendations.

Built with Python, Groq, LangChain, FastAPI, and Streamlit.

## Overview

The AI Resume Analyzer helps job seekers understand how well their resumes align with specific job opportunities.

Users can upload a PDF resume and paste a target job description. The application extracts resume information, identifies job requirements, calculates a skill-based matching score, and generates actionable career recommendations.

## Key Features

- **PDF Resume Parsing:** Extracts text from uploaded PDF resumes.
- **AI Resume Analysis:** Extracts candidate information, skills, education, experience, projects, and certifications.
- **Job Description Analysis:** Identifies required and preferred skills.
- **Skill Matching Engine:** Compares resume skills against job requirements.
- **Match Score:** Calculates the percentage of matched required skills.
- **Career Advisor:** Generates personalized learning recommendations and resume improvement suggestions.
- **Project Recommendations:** Suggests portfolio projects to help candidates address skill gaps.
- **Interview Preparation:** Generates relevant interview questions.
- **REST API:** Exposes the application functionality through FastAPI.
- **Interactive UI:** Provides a user-friendly interface using Streamlit.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq | LLM inference |
| Open-source LLM | Resume and job analysis |
| LangChain | LLM orchestration and structured outputs |
| Pydantic | Data validation and structured schemas |
| PyPDF | PDF text extraction |
| FastAPI | Backend REST API |
| Streamlit | Frontend interface |
| Pytest | Automated testing |

## Project Architecture

```text
AI-Resume-Analyzer/
│
├── backend/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── analyzer.py
│   ├── matcher.py
│   └── advisor.py
│
├── tests/
│   ├── test_parser.py
│   ├── test_matcher.py
│   └── test_advisor.py
│
├── data/
│
├── app.py
├── api.py
├── requirements.txt
├── .env
└── .gitignore
```

## How It Works

The application follows a multi-step processing pipeline:

1. The user uploads a PDF resume.
2. PyPDF extracts the resume text.
3. LangChain and the LLM analyze the resume and return structured information.
4. The job description is analyzed to extract required and preferred skills.
5. The matching engine compares the extracted skills.
6. The Career Advisor generates personalized recommendations.
7. FastAPI returns the results to the Streamlit frontend.

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder with your own Groq API key and use a model currently supported by your Groq account.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the Backend

```bash
uvicorn api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run app.py
```

The application will open in your browser.

## API Endpoint

### POST `/analyze`

Analyzes a resume and matches it against a job description.

**Request:**
- `resume`: PDF file.
- `job_description`: Target job description as form data.

**Response:**

The API returns three main sections:

- `resume_analysis`
- `job_matching`
- `career_advice`

## Matching Score

The matching score is calculated using the percentage of matched required skills:

```text
Match Score =
(Matched Required Skills / Total Required Skills) * 100
```

The score measures skill-name overlap only. It is not a prediction of hiring success or a complete assessment of candidate suitability.

## Testing

Run the automated tests using:

```bash
pytest -v
```

Tests are designed to validate core application behavior and help identify regressions.

## Security & Privacy

- API keys are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- Uploaded resume files are temporarily processed and deleted after the API request.
- Resume PDFs are subject to a 5 MB upload limit.

**Privacy notice:** Resume content is sent to the configured Groq API for LLM processing. Do not upload confidential documents unless you understand and accept the applicable data-handling terms.

## Current Limitations

- Only text-based PDF resumes are supported.
- Scanned/image-based PDFs require OCR support, which is not currently implemented.
- Matching is based on normalized skill names rather than a comprehensive semantic evaluation.
- The matching score should not be used as an automated hiring decision.
- This project is a learning and portfolio prototype, not a production HR system.

## Future Improvements

- Add OCR support for scanned resumes.
- Implement semantic skill matching using embeddings.
- Introduce weighted matching for required and preferred skills.
- Add downloadable PDF reports.
- Expand automated API and integration tests.
- Improve error logging and application monitoring.
- Add user authentication and persistent storage.

## Author

**YOUR NAME**

Computer Science Graduate | Aspiring AI Engineer / LLM Engineer

GitHub: https://github.com/YOUR_USERNAME

---

If you find this project useful, feel free to ⭐ the repository!
