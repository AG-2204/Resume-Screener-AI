import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.templates import GAP_ANALYSER_PROMPT

load_dotenv()

def run_gap_analyser(resume_text: str, job_description: str) -> list:
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
    prompt = PromptTemplate(
        input_variables=["resume_text", "job_description"],
        template=GAP_ANALYSER_PROMPT
    )
    chain = prompt | llm | StrOutputParser()
    raw_output = chain.invoke({"resume_text": resume_text, "job_description": job_description})
    return parse_gaps(raw_output)

def parse_gaps(raw: str) -> list:
    gaps = []
    lines = raw.strip().split("\n")
    current_gap = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line.startswith("GAP"):
            if current_gap:
                gaps.append(current_gap)
            skill_name = line.split(":", 1)[-1].strip()
            current_gap = {"skill": skill_name, "why": "", "fix": ""}
        elif line.startswith("WHY IT MATTERS:"):
            current_gap["why"] = line.replace("WHY IT MATTERS:", "").strip()
        elif line.startswith("HOW TO FIX:"):
            current_gap["fix"] = line.replace("HOW TO FIX:", "").strip()
    if current_gap:
        gaps.append(current_gap)
    return gaps