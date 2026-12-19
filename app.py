
import streamlit as st
import requests


# 1. Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# 2. API configuration
API_URL = "http://127.0.0.1:8000/analyze"


# 3. Application title
st.title("📄 AI Resume Analyzer")
st.write(
    "Upload your resume and discover how well it matches your target job."
)


# 4. Sidebar
with st.sidebar:
    st.header("About the Project")
    st.write(
        "An AI-powered application that analyzes resumes, "
        "matches skills with job requirements, and provides "
        "career improvement recommendations."
    )

    st.divider()

    st.caption("Built with Python, Groq, LangChain, FastAPI and Streamlit.")


# 5. User inputs
st.header("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)


st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder="Paste the target job description..."
)


# 6. Analyze button
if st.button("Analyze Resume 🚀", type="primary"):

    if uploaded_file is None:
        st.error("Please upload a PDF resume.")

    elif not job_description.strip():
        st.error("Please enter a job description.")

    else:
        with st.spinner("AI is analyzing your resume..."):

            try:
                files = {
                    "resume": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "application/pdf"
                    )
                }

                data = {
                    "job_description": job_description
                }

                response = requests.post(
                    API_URL,
                    files=files,
                    data=data,
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                st.session_state["analysis_result"] = result

            except requests.exceptions.RequestException as error:
                st.error(f"API request failed: {error}")

            except ValueError:
                st.error("The API returned an invalid response.")


# 7. Display results

# 7. Display results
if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    resume = result["resume_analysis"]
    matching = result["job_matching"]
    advice = result["career_advice"]

    st.divider()
    st.header("Your Analysis Results")

    # Create three tabs
    resume_tab, matching_tab, advice_tab = st.tabs([
        "📄 Resume Analysis",
        "🎯 Job Matching",
        "🚀 Career Advice"
    ])

    # Tab 1: Resume Analysis
    with resume_tab:

        st.subheader(resume.get("full_name") or "Candidate")

        st.write(
            resume.get(
                "professional_summary",
                "No summary available."
            )
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Technical Skills")

            skills = resume.get("skills", [])

            if skills:
                for skill in skills:
                    st.write(f"✅ {skill}")
            else:
                st.info("No skills found.")

        with col2:
            st.subheader("Education")

            education = resume.get("education", [])

            if education:
                for item in education:
                    st.write(f"🎓 {item}")
            else:
                st.info("No education details found.")

        with st.expander("Experience, Projects and Certifications"):

            st.write("**Experience**")
            st.write(resume.get("experience", []) or "Not provided")

            st.write("**Projects**")
            st.write(resume.get("projects", []) or "Not provided")

            st.write("**Certifications**")
            st.write(
                resume.get("certifications", []) or "Not provided"
            )

    # Tab 2: Job Matching
    with matching_tab:

        score = matching["match_score"]

        st.subheader(matching["job_title"])

        st.metric(
            label="Required Skills Match",
            value=f"{score}%"
        )

        st.progress(max(0, min(int(score), 100)))

        st.caption(
            "This score measures matched required skill names only. "
            "It is not a prediction of hiring success."
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Required Skills")

            matched = matching["matched_required_skills"]

            if matched:
                for skill in matched:
                    st.success(skill)
            else:
                st.info("No required skills matched.")

        with col2:
            st.subheader("❌ Missing Required Skills")

            missing = matching["missing_required_skills"]

            if missing:
                for skill in missing:
                    st.warning(skill)
            else:
                st.success("No missing required skills!")

        st.divider()

        st.subheader("Preferred Skills")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Matched**")
            st.write(
                matching["matched_preferred_skills"] or "None"
            )

        with col2:
            st.write("**Missing**")
            st.write(
                matching["missing_preferred_skills"] or "None"
            )

    # Tab 3: Career Advice
    with advice_tab:

        st.subheader("📚 Learning Plan")

        for item in advice["learning_plan"]:
            st.write(f"• {item}")

        st.divider()

        st.subheader("📝 Resume Improvements")

        for item in advice["resume_improvements"]:
            st.write(f"• {item}")

        st.divider()

        st.subheader("💡 Recommended Projects")

        for item in advice["recommended_projects"]:
            st.write(f"• {item}")

        st.divider()

        st.subheader("🎯 Interview Questions")

        for index, question in enumerate(
            advice["interview_questions"],
            start=1
        ):
            st.write(f"{index}. {question}")

    # Clear previous results
    st.divider()

    if st.button("🗑️ Clear Results"):
        del st.session_state["analysis_result"]
        st.rerun()

