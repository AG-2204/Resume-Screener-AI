import streamlit as st
from utils.pdf_parser import extract_text_from_pdf
from agents.screener import run_screener
from agents.gap_analyser import run_gap_analyser
from agents.interview_coach import run_interview_coach

st.set_page_config(page_title="ResumeScreenerAI", page_icon="🤖", layout="wide")

st.title("ResumeScreenerAI")
st.markdown("Upload a resume and paste a job description to get instant AI analysis.")
st.divider()

with st.sidebar:
    st.header("Inputs")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_description = st.text_area("Paste Job Description", height=300, placeholder="Paste the full job description here...")
    analyze_btn = st.button("Analyse Resume", type="primary", disabled=(not uploaded_file or not job_description), use_container_width=True)
    st.divider()
    st.caption("Powered by LangChain + OpenAI GPT-3.5")

if analyze_btn:
    with st.spinner("Extracting resume text..."):
        resume_text = extract_text_from_pdf(uploaded_file)

    if not resume_text:
        st.error("Could not extract text from the PDF. Please try a different file.")
        st.stop()

    with st.expander("View extracted resume text"):
        st.text(resume_text[:2000] + ("..." if len(resume_text) > 2000 else ""))

    st.divider()

    col1, col2, col3 = st.columns(3)
    with col1:
        with st.spinner("Screening resume..."):
            screener_result = run_screener(resume_text, job_description)
    with col2:
        with st.spinner("Analysing skill gaps..."):
            gaps = run_gap_analyser(resume_text, job_description)
    with col3:
        with st.spinner("Generating interview questions..."):
            questions = run_interview_coach(resume_text, job_description)

    st.header("Match Score")
    score = screener_result["score"]

    if score >= 75:
        score_color = "green"
        verdict = "Strong Match"
    elif score >= 50:
        score_color = "orange"
        verdict = "Moderate Match"
    else:
        score_color = "red"
        verdict = "Weak Match"

    col_score, col_verdict = st.columns([1, 3])
    with col_score:
        st.markdown(f"<h1 style='color:{score_color}; font-size:64px; margin:0;'>{score}</h1><p style='color:{score_color}; font-weight:600;'>{verdict}</p>", unsafe_allow_html=True)
        st.progress(score / 100)
    with col_verdict:
        st.subheader("Summary")
        st.write(screener_result["summary"])
        st.subheader("Matching Skills")
        skills = screener_result["matching_skills"]
        if skills:
            cols = st.columns(min(len(skills), 3))
            for i, skill in enumerate(skills):
                cols[i % 3].success(f"✓ {skill}")
        else:
            st.info("No specific matching skills extracted.")

    st.divider()
    st.header("Skill Gap Analysis")
    if gaps:
        for i, gap in enumerate(gaps, 1):
            with st.expander(f"Gap {i}: {gap.get('skill', 'Unknown')}"):
                st.markdown(f"**Why it matters:** {gap.get('why', '')}")
                st.markdown(f"**How to fix it:** {gap.get('fix', '')}")
    else:
        st.info("No significant skill gaps detected.")

    st.divider()
    st.header("Personalised Interview Questions")
    if questions:
        for i, q in enumerate(questions, 1):
            st.markdown(f"**Q{i}: {q.get('question', '')}**")
            st.info(f"Tip: {q.get('tip', '')}")
            st.write("")
    else:
        st.warning("Could not generate interview questions.")

    st.divider()
    st.header("Download Report")
    report_lines = [
        "RESUMESCREENERAI - ANALYSIS REPORT",
        "=" * 50,
        f"\nMATCH SCORE: {score}/100 ({verdict})",
        f"\nSUMMARY:\n{screener_result['summary']}",
        "\nMATCHING SKILLS:",
    ]
    for s in screener_result["matching_skills"]:
        report_lines.append(f"  - {s}")
    report_lines.append("\n\nSKILL GAPS:")
    for i, gap in enumerate(gaps, 1):
        report_lines.append(f"\nGap {i}: {gap.get('skill', '')}")
        report_lines.append(f"  Why: {gap.get('why', '')}")
        report_lines.append(f"  Fix: {gap.get('fix', '')}")
    report_lines.append("\n\nINTERVIEW QUESTIONS:")
    for i, q in enumerate(questions, 1):
        report_lines.append(f"\nQ{i}: {q.get('question', '')}")
        report_lines.append(f"  Tip: {q.get('tip', '')}")
    report_text = "\n".join(report_lines)
    st.download_button(label="Download Full Report (.txt)", data=report_text, file_name="resume_analysis_report.txt", mime="text/plain")

else:
    st.info("Upload a resume PDF and paste a job description in the sidebar to get started.")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**Match Score**\n\nScores the resume against the JD from 0-100 with explanation")
    with col2:
        st.markdown("**Skill Gap Analysis**\n\nFinds exactly what is missing and how to fix each gap")
    with col3:
        st.markdown("**Interview Coach**\n\nGenerates 5 personalised questions with answering tips")