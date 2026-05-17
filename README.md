# AI-Powered Resume Screening Analytics System

An intermediate to advanced HR analytics project that screens resumes against job descriptions, calculates ATS-style match scores, identifies skill gaps, ranks candidates, and visualizes hiring trends for recruiters.

## Features

- Upload one or more resume PDFs.
- Extract candidate name, email, phone, skills, education keywords, and experience signals.
- Compare each resume with a job description.
- Calculate ATS score using skills, keyword similarity, experience, and education signals.
- Rank candidates automatically.
- Show skill gap analysis for every candidate.
- Display hiring trend insights using a sample analytics dataset.
- Export screening results as CSV for Power BI or Tableau.

## Tech Stack

- Python
- Pandas
- NLP with spaCy tokenization and NLTK stopwords
- scikit-learn TF-IDF similarity
- PyPDF2 PDF extraction
- Plotly analytics charts
- Streamlit dashboard

## Project Structure

```text
.
|-- app.py
|-- requirements.txt
|-- data/
|   |-- hiring_trends.csv
|   `-- sample_jobs.csv
|-- src/
|   |-- analytics.py
|   |-- parser.py
|   |-- ranking.py
|   `-- skills.py
`-- exports/
```

## How To Run

On Windows, the easiest way is:

```powershell
.\run_app.bat
```

Or run it directly without activating the virtual environment:

```bash
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Resume Bullet Points

- Built an AI-powered resume screening dashboard using Python, NLP, pandas, and Streamlit to automate resume parsing, ATS scoring, candidate ranking, and skill gap analysis.
- Implemented PDF text extraction, skill matching, TF-IDF job description similarity, and weighted scoring logic to rank candidates for recruiter workflows.
- Designed HR analytics dashboards with hiring trend insights and CSV export support for downstream Power BI/Tableau reporting.

## Future Enhancements

- Add OCR support for scanned resumes.
- Integrate a database for historical screening results.
- Add Power BI dashboard file connected to exported CSV results.
- Fine-tune skill extraction using a domain-specific spaCy model.
