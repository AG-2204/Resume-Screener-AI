import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.templates import INTERVIEW_COACH_PROMPT

load_dotenv()

def run_interview_coach(resume_text: str, job_description: str) -> list:
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    prompt = PromptTemplate(
        input_variables=["resume_text", "job_description"],
        template=INTERVIEW_COACH_PROMPT
    )
    chain = prompt | llm | StrOutputParser()
    raw_output = chain.invoke({"resume_text": resume_text, "job_description": job_description})
    return parse_questions(raw_output)

def parse_questions(raw: str) -> list:
    questions = []
    lines = raw.strip().split("\n")
    current = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("Q") and ":" in line and len(line.split(":")[0]) <= 3:
            if current:
                questions.append(current)
            current = {"question": line.split(":", 1)[-1].strip(), "tip": ""}
        elif line.startswith("TIP:"):
            current["tip"] = line.replace("TIP:", "").strip()
    if current:
        questions.append(current)
    return questions