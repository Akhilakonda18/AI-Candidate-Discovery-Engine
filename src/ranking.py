from sentence_transformers import (
    SentenceTransformer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)

from src.candidate_builder import (
    build_candidate_text
)

def semantic_score(
    candidate,
    jd_text,
    model
):

    candidate_text = (
        build_candidate_text(
            candidate
        )
    )

    jd_embedding = model.encode(
        jd_text
    )

    candidate_embedding = model.encode(
        candidate_text
    )

    similarity = cosine_similarity(
        [jd_embedding],
        [candidate_embedding]
    )[0][0]

    return similarity