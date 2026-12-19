
from backend.resume_parser import extract_text_from_pdf
from backend.analyzer import analyze_resume

# Step 1: Extract text from the PDF
resume_text = extract_text_from_pdf("YOUSSEF_MOHAMED_AI_ENGINEER.pdf")

# Step 2: Analyze the resume using the LLM
analysis = analyze_resume(resume_text)

# Step 3: Display the structured result
print(analysis.model_dump_json(indent=2))
