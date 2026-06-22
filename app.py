import streamlit as st
import pandas as pd

from docx import Document

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from src.load_data import load_candidates
from src.candidate_builder import build_candidate_text
from src.scoring import calculate_final_score_v4
from src.reasoning import generate_reasoning


st.set_page_config(
    page_title="AI Candidate Discovery Engine",
    layout="wide"
)

st.title("🚀 AI Candidate Discovery Engine")

st.write(
    "Upload a Job Description and rank candidates automatically."
)


def read_docx(uploaded_file):

    doc = Document(uploaded_file)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


uploaded_file = st.file_uploader(
    "Upload Job Description",
    type=["docx"]
)

if uploaded_file:

    st.success("Job Description Uploaded")

    if st.button("Rank Candidates"):

        jd_text = read_docx(
            uploaded_file
        )

        st.write("Loading model...")

        model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        st.write("Loading candidates...")

        df = load_candidates()

        jd_embedding = model.encode(
            jd_text
        )

        results = []

        TOTAL_CANDIDATES = 500

        progress = st.progress(0)

        for i in range(
            min(TOTAL_CANDIDATES, len(df))
        ):

            candidate = df.iloc[i]

            candidate_text = (
                build_candidate_text(
                    candidate
                )
            )

            candidate_embedding = (
                model.encode(
                    candidate_text
                )
            )

            similarity = (
                cosine_similarity(
                    [jd_embedding],
                    [candidate_embedding]
                )[0][0]
            )

            score = (
                calculate_final_score_v4(
                    candidate,
                    similarity
                )
            )

            results.append({

                "candidate_id":
                candidate["candidate_id"],

                "score":
                score,

                "reasoning":
                generate_reasoning(
                    candidate
                )

            })

            progress.progress(
                (i + 1) / TOTAL_CANDIDATES
            )

        results_df = pd.DataFrame(
            results
        )

        results_df = (
            results_df
            .sort_values(
                by="score",
                ascending=False
            )
            .reset_index(
                drop=True
            )
        )

        results_df["rank"] = (
            results_df.index + 1
        )

        top_100 = (
            results_df[
                [
                    "candidate_id",
                    "rank",
                    "score",
                    "reasoning"
                ]
            ]
            .head(100)
        )

        st.success(
            "Ranking Complete"
        )

        st.dataframe(
            top_100,
            use_container_width=True
        )

        csv = (
            top_100
            .to_csv(index=False)
            .encode("utf-8")
        )

        st.download_button(
            "📥 Download CSV",
            csv,
            "submission.csv",
            "text/csv"
        )