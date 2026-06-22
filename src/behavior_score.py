def calculate_behavior_score(candidate):

    signals = candidate["redrob_signals"]

    score = 0

    if signals["open_to_work_flag"]:
        score += 15

    score += (
        signals["recruiter_response_rate"]
        * 20
    )

    score += (
        signals["interview_completion_rate"]
        * 15
    )

    score += (
        signals["profile_completeness_score"]
        / 10
    )

    score += min(
        signals["search_appearance_30d"],
        100
    ) / 10

    score += min(
        signals["saved_by_recruiters_30d"],
        50
    ) / 5

    return score