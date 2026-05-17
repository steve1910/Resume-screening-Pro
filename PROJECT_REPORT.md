# Project Report: AI-Powered Resume Screening Analytics System

## Problem Statement

Recruiters often review large numbers of resumes manually, which is slow and inconsistent. This project automates the first screening stage by comparing resumes with job descriptions and producing ATS-style scores, candidate rankings, and skill gap analytics.

## Objective

Build a recruiter dashboard that can:

- Extract text and skills from uploaded PDF resumes.
- Compare resumes with a selected or custom job description.
- Calculate ATS score and rank candidates.
- Show missing skills for each candidate.
- Visualize hiring trends and screening insights.
- Export results for Power BI or Tableau reporting.

## Methodology

1. PDF resumes are parsed using PyPDF2.
2. Contact information, education signals, and experience signals are extracted with regular expressions.
3. Skills are extracted using a curated skill taxonomy.
4. spaCy tokenization and NLTK stopwords support the TF-IDF similarity pipeline.
5. Candidate score is calculated using weighted factors:
   - Skill match: 45%
   - Job description similarity: 25%
   - Experience: 20%
   - Education: 10%
6. Pandas and Plotly generate ranking tables and analytics charts.

## Key Outputs

- ATS score per candidate.
- Candidate ranking table.
- Matched skills and missing skills.
- Recruiter dashboard in Streamlit.
- Hiring trend charts.
- Exportable CSV screening results.

## Business Value

The system reduces manual screening time, standardizes shortlisting decisions, and gives recruiters a clearer view of talent supply, candidate quality, and skill gaps.

## Interview Explanation

"I built an AI-powered resume screening analytics system using Python, pandas, NLP, and Streamlit. It parses resume PDFs, extracts skills, compares candidates against job descriptions using skill matching and TF-IDF similarity, calculates ATS-style scores, ranks candidates, and provides recruiter dashboards with hiring trend insights. The project demonstrates NLP, analytics, BI readiness, and real-world HR automation."
