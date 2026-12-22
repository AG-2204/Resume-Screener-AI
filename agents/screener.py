import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.templates import SCREENER_PROMPT

load_dotenv()

def run_screener(resume_text: str, job_description: str) -> dict:
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    prompt = PromptTemplate(
        input_variables=["resume_text", "job_description"],
        template=SCREENER_PROMPT
    )
    chain = prompt | llm | StrOutputParser()
    raw_output = chain.invoke({"resume_text": resume_text, "job_description": job_description})
    return parse_screener_output(raw_output)

def parse_screener_output(raw: str) -> dict:
    lines = raw.strip().split("\n")
    score = 0
    summary = ""
    skills = []
    in_skills = False
    for line in lines:
        line = line.strip()
        if line.startswith("SCORE:"):
            try:
                score = int(line.replace("SCORE:", "").strip())
            except ValueError:
                score = 0
        elif line.startswith("SUMMARY:"):
            summary = line.replace("SUMMARY:", "").strip()
        elif line.startswith("MATCHING SKILLS:"):
            in_skills = True
        elif in_skills and line.startswith("-"):
            skills.append(line.replace("-", "").strip())
    return {"score": score, "summary": summary, "matching_skills": skills, "raw": raw}