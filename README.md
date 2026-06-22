🚀 AI Candidate Discovery Engine

 📌 Problem Statement

Recruiters often spend significant time manually reviewing large candidate databases to identify suitable candidates for a job opening. Traditional keyword-based filtering fails to capture semantic meaning, behavioral signals, and overall candidate quality.

The objective of this project is to build an AI-powered candidate ranking system that intelligently matches candidates to a Job Description (JD) using semantic similarity, skill relevance, experience, and behavioral indicators.



🎯 Project Objective
Develop a candidate discovery engine that:
* Accepts a Job Description (JD)
* Analyzes candidate profiles
* Computes relevance scores
* Ranks candidates based on multiple factors
* Returns the Top 100 most suitable candidates
* Generates a downloadable submission CSV



🏗️ Solution Overview
The system uses a hybrid ranking approach combining:
1. Semantic Matching
* Converts Job Description and candidate profiles into embeddings using Sentence Transformers.
* Computes similarity using cosine similarity.
2. Skill Relevance Scoring
* Evaluates candidate skills against AI/ML and technical keywords.
* Higher weights are assigned to highly relevant technologies.
3. Behavioral Signal Scoring
Behavioral indicators include:
* Open to Work Status
* Recruiter Response Rate
* Interview Completion Rate
* Profile Completeness
* Search Appearances
* Recruiter Saves
4. Experience Scoring
* Considers years of experience.
* Rewards candidates within the ideal experience range.
5. Availability Scoring
* Uses notice period and availability information.
* Prioritizes candidates who can join sooner.



⚙️ Ranking Formula
Final candidate score is calculated using:
Final Score =
35% Semantic Similarity +
40% Skill Relevance +
15% Behavioral Score +
5% Experience Score +
5% Availability Score
This approach balances technical relevance with candidate engagement and availability.



📂 Project Structure

DATA&AI CHALLENGE
├── app.py
├── README.md
├── requirements.txt
├── submission.csv
│
├── data/
│ └── candidates.jsonl
| |── candidates_schema.jsonl 
│ ├──job_description.docx
| ├──sample_submission.csv
├── src/
│ ├── __init__.py
│ ├── load_data.py
│ ├── candidate_builder.py
| ├── ranking.py
│ ├── behavior_score.py
│ ├── scoring.py
│ └── reasoning.py


🛠️ Technologies Used

Programming Language
* Python
Framework
* Streamlit
 Machine Learning
* Sentence Transformers
* Cosine Similarity
Data Processing
* Pandas
* NumPy
NLP
* all-MiniLM-L6-v2


🔄 Workflow
1. Upload Job Description (.docx)
2. Extract Job Description text
3. Load candidate dataset
4. Generate candidate profile representation
5. Compute semantic similarity
6. Calculate skill relevance score
7. Calculate behavioral score
8. Calculate experience score
9. Calculate availability score
10. Generate final ranking score
11. Rank all candidates
12. Display Top 100 candidates
13. Export submission CSV



📊 Output
The system produces:

Candidate Ranking Table
* Candidate ID
* Rank
* Score
* Reasoning

CSV Export
submission.csv



💡 Key Features
✅ AI-powered candidate ranking
✅ Semantic Job Description matching
✅ Skill-based relevance scoring
✅ Behavioral signal integration
✅ Experience-aware ranking
✅ Explainable recommendations
✅ Streamlit user interface
✅ CSV export support



▶️ How To Run

Install Dependencies
pip install -r requirements.txt

Run Application
streamlit run app.py

Open Browser
http://localhost:8501



📈 Future Improvements
* Resume upload support
* Real-time candidate recommendations
* Advanced explainable AI (XAI)
* LLM-powered candidate summaries
* Vector database integration
* Multi-job ranking support


👨‍💻 Author
Akhila Konda
B.Tech - Artificial Intelligence & Machine Learning
AI Candidate Discovery Engine – Data & AI Challenge Submission
