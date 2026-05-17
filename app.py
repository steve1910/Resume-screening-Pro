from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.analytics import load_hiring_trends, missing_skill_frequency, summarize_screening
from src.parser import parse_resume
from src.ranking import rank_candidates
from src.skills import extract_skills


st.set_page_config(
    page_title="Resume Screening Analytics",
    page_icon=":bar_chart:",
    layout="wide",
)


def load_sample_jobs() -> pd.DataFrame:
    return pd.read_csv("data/sample_jobs.csv")


def render_metric_cards(summary: dict[str, float]) -> None:
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Candidates", summary["total_candidates"])
    col2.metric("Average ATS", f'{summary["avg_ats_score"]:.1f}')
    col3.metric("Top Score", f'{summary["top_score"]:.1f}')
    col4.metric("Shortlisted", summary["shortlist_count"])


def render_hiring_trends() -> None:
    trends = load_hiring_trends()
    st.subheader("Hiring Trend Insights")

    role_filter = st.multiselect(
        "Roles",
        options=sorted(trends["role"].unique()),
        default=sorted(trends["role"].unique()),
    )
    filtered = trends[trends["role"].isin(role_filter)]

    col1, col2 = st.columns(2)
    with col1:
        fig = px.line(
            filtered,
            x="month",
            y="applications",
            color="role",
            markers=True,
            title="Applications Over Time",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            filtered,
            x="role",
            y="applications_per_opening",
            color="role",
            title="Applications Per Opening",
        )
        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        fig = px.line(
            filtered,
            x="month",
            y="avg_ats_score",
            color="role",
            markers=True,
            title="Average ATS Score Trend",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        top_skills = filtered["top_skill"].value_counts().reset_index()
        top_skills.columns = ["Skill", "Demand Count"]
        fig = px.bar(top_skills, x="Skill", y="Demand Count", title="Most Frequent In-Demand Skills")
        st.plotly_chart(fig, use_container_width=True)


def render_screening_dashboard(results: pd.DataFrame) -> None:
    summary = summarize_screening(results)
    render_metric_cards(summary)

    st.subheader("Candidate Ranking")
    st.dataframe(
        results,
        hide_index=True,
        use_container_width=True,
        column_config={
            "ATS Score": st.column_config.ProgressColumn("ATS Score", min_value=0, max_value=100),
            "Skill Match %": st.column_config.ProgressColumn("Skill Match %", min_value=0, max_value=100),
            "JD Similarity %": st.column_config.ProgressColumn("JD Similarity %", min_value=0, max_value=100),
        },
    )

    col1, col2 = st.columns([1.1, 0.9])
    with col1:
        fig = px.bar(
            results,
            x="Candidate",
            y="ATS Score",
            color="ATS Score",
            color_continuous_scale="Blues",
            title="ATS Score by Candidate",
            range_y=[0, 100],
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        gaps = missing_skill_frequency(results)
        if gaps.empty:
            st.info("No missing skills found for the uploaded resumes.")
        else:
            fig = px.bar(gaps.head(10), x="Count", y="Skill", orientation="h", title="Skill Gap Frequency")
            st.plotly_chart(fig, use_container_width=True)

    csv = results.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download screening results CSV",
        data=csv,
        file_name="resume_screening_results.csv",
        mime="text/csv",
    )


def main() -> None:
    st.title("AI-Powered Resume Screening Analytics System")

    sample_jobs = load_sample_jobs()

    with st.sidebar:
        st.header("Screening Setup")
        selected_role = st.selectbox("Job role template", sample_jobs["role"].tolist())
        selected_jd = sample_jobs.loc[sample_jobs["role"] == selected_role, "job_description"].iloc[0]
        required_experience = st.slider("Required experience", min_value=0, max_value=10, value=2)

        st.divider()
        st.caption("Upload PDF resumes and compare them with the selected or custom job description.")

    job_description = st.text_area(
        "Job Description",
        value=selected_jd,
        height=150,
    )

    required_skills = extract_skills(job_description)
    st.write(
        "**Required skills detected:** "
        + (", ".join(skill.skill for skill in required_skills) if required_skills else "No known skills detected")
    )

    uploaded_files = st.file_uploader(
        "Upload resume PDFs",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if uploaded_files:
        profiles = []
        for uploaded_file in uploaded_files:
            try:
                profiles.append(parse_resume(uploaded_file.name, uploaded_file.getvalue()))
            except Exception as exc:
                st.warning(f"Could not parse {uploaded_file.name}: {exc}")

        results = rank_candidates(profiles, job_description, required_experience)
        if results.empty:
            st.error("No candidate text could be extracted from the uploaded PDFs.")
        else:
            render_screening_dashboard(results)
    else:
        st.info("Upload PDF resumes to generate ATS scores, rankings, and skill gap insights.")

    st.divider()
    render_hiring_trends()

    Path("exports").mkdir(exist_ok=True)


if __name__ == "__main__":
    main()
