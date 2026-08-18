# 📊 AI Product Planning Tool

A data-driven feature prioritization dashboard built with **Python**, **SQL (SQLite)**, and **Streamlit**.
Designed as a resume/portfolio project for Product Management placements.

## What it does

- Lets you add feature requests with customer votes, business impact, and engineering effort.
- Automatically calculates a **Priority Score** (0–100) for each feature.
- Shows a live dashboard: total features, high-priority count, average score.
- Gives an **AI Recommendation** on which feature to build next, with reasons.

## Project structure

```
AI-Product-Planning-Tool/
│── data/              # SQLite database file lives here (features.db)
│── docs/              # Notes / documentation
│── images/            # Screenshots for README / resume
│── powerbi/           # Power BI dashboard file (.pbix) - optional next phase
│── presentation/       # Slides for demos / interviews
│── python/
│     │── db_utils.py   # Database + priority score logic
│     └── seed_data.py  # Loads sample features
│── sql/
│     └── schema.sql    # Table definition
│── streamlit/
│     └── app.py        # The web application
└── requirements.txt
```

## How to run it

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. (Optional) Load sample data:
   ```bash
   cd python
   python seed_data.py
   cd ..
   ```

3. Run the app:
   ```bash
   cd streamlit
   streamlit run app.py
   ```

4. Your browser will open automatically at `http://localhost:8501`.

## Priority Score Algorithm

```
priority_score = (votes_score * 0.3) + (impact_score * 0.4) + (effort_score * 0.3)

votes_score  = min(customer_votes, 100)
impact_score = business_impact * 10        (business_impact is 1-10)
effort_score = (10 - engineering_effort) * 10   (engineering_effort is 1-10, inverted)
```

High customer demand, high business value, and low engineering effort all push
the score up — mirroring how real Product Managers reason about a backlog.

## Next phases (roadmap)

- [ ] Deploy on Streamlit Community Cloud and add the live link to your resume
- [ ] Build a Power BI dashboard on top of `features.db`
- [ ] Push to GitHub with a polished README and screenshots
- [ ] Write up interview talking points (why this architecture, trade-offs, what you'd improve)

## Tech stack

`Python` · `SQLite` · `Streamlit` · `Power BI` (planned) · `GitHub` (planned)
