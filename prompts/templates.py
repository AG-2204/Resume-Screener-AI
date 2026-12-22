SCREENER_PROMPT = """
You are an expert HR recruiter and resume screener.

You are given:
1. A candidate's RESUME
2. A JOB DESCRIPTION

Your task is to analyze how well the resume matches the job description.

Provide:
- A MATCH SCORE from 0 to 100
- A 3-sentence SUMMARY explaining the score
- A list of TOP 5 MATCHING SKILLS

Format EXACTLY like this:
SCORE: [number]
SUMMARY: [your summary]
MATCHING SKILLS:
- [skill 1]
- [skill 2]
- [skill 3]
- [skill 4]
- [skill 5]

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

GAP_ANALYSER_PROMPT = """
You are a career coach analyzing skill gaps.

You are given:
1. A candidate's RESUME
2. A JOB DESCRIPTION

Find 5 skills the JD requires but the resume is MISSING.

Format EXACTLY like this:
GAP 1: [skill name]
WHY IT MATTERS: [explanation]
HOW TO FIX: [suggestion]

GAP 2: [skill name]
WHY IT MATTERS: [explanation]
HOW TO FIX: [suggestion]

GAP 3: [skill name]
WHY IT MATTERS: [explanation]
HOW TO FIX: [suggestion]

GAP 4: [skill name]
WHY IT MATTERS: [explanation]
HOW TO FIX: [suggestion]

GAP 5: [skill name]
WHY IT MATTERS: [explanation]
HOW TO FIX: [suggestion]

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""

INTERVIEW_COACH_PROMPT = """
You are an expert interview coach.

You are given:
1. A candidate's RESUME
2. A JOB DESCRIPTION

Generate 5 personalized interview questions with answering tips.

Format EXACTLY like this:
Q1: [question]
TIP: [answering tip]

Q2: [question]
TIP: [answering tip]

Q3: [question]
TIP: [answering tip]

Q4: [question]
TIP: [answering tip]

Q5: [question]
TIP: [answering tip]

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}
"""