def build_candidate_text(candidate):

    profile = candidate["profile"]

    skills = [
        skill["name"]
        for skill in candidate["skills"]
    ]

    career_text = ""

    for job in candidate["career_history"]:

        career_text += (
            job["title"] + " "
        )

        career_text += (
            job["description"] + " "
        )

    candidate_text = f"""
    Headline:
    {profile['headline']}

    Summary:
    {profile['summary']}

    Skills:
    {' '.join(skills)}

    Career:
    {career_text}
    """

    return candidate_text