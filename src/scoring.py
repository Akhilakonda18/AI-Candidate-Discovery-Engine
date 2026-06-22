from src.behavior_score import calculate_behavior_score


def calculate_skill_relevance(candidate):

    weights = {

        "pinecone": 25,
        "faiss": 25,
        "milvus": 25,
        "weaviate": 25,

        "llm": 20,
        "fine-tuning llms": 20,
        "lora": 20,

        "nlp": 15,
        "machine learning": 15,
        "deep learning": 15,

        "rag": 15,
        "langchain": 15,

        "bentoml": 10,
        "mlflow": 10,
        "kubeflow": 10,
        "mlops": 10,

        "python": 10,
        "pytorch": 10,
        "tensorflow": 10
    }

    score = 0

    candidate_skills = [
        skill["name"].lower()
        for skill in candidate["skills"]
    ]

    for skill in candidate_skills:

        if skill in weights:
            score += weights[skill]

    return min(score, 100)


def calculate_experience_score(candidate):

    years = candidate["profile"][
        "years_of_experience"
    ]

    if 5 <= years <= 9:
        return 100

    elif years < 5:
        return years * 20

    else:
        return max(
            60,
            100 - (years - 9) * 5
        )


def calculate_availability_score(candidate):

    signals = candidate[
        "redrob_signals"
    ]

    score = 0

    if signals[
        "open_to_work_flag"
    ]:
        score += 50

    notice = signals[
        "notice_period_days"
    ]

    if notice <= 30:
        score += 50

    elif notice <= 60:
        score += 30

    else:
        score += 10

    return score


def calculate_profile_quality_score(
    candidate
):

    signals = candidate[
        "redrob_signals"
    ]

    score = (
        signals[
            "profile_completeness_score"
        ] * 0.7
    )

    if signals[
        "verified_email"
    ]:
        score += 10

    if signals[
        "verified_phone"
    ]:
        score += 10

    if signals[
        "linkedin_connected"
    ]:
        score += 10

    return min(score, 100)


def calculate_final_score_v4(
    candidate,
    semantic_score
):

    skill_score = (
        calculate_skill_relevance(
            candidate
        )
    )

    behavior = (
        calculate_behavior_score(
            candidate
        )
    )

    experience = (
        calculate_experience_score(
            candidate
        )
    )

    availability = (
        calculate_availability_score(
            candidate
        )
    )

    final_score = (

        semantic_score * 35 +

        skill_score * 0.40 +

        behavior * 0.15 +

        experience * 0.05 +

        availability * 0.05

    )

    return round(
        final_score,
        2
    )