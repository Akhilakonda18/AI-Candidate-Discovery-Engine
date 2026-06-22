def generate_reasoning(candidate):

    skills = [
        skill["name"]
        for skill in candidate["skills"][:5]
    ]

    years = candidate["profile"][
        "years_of_experience"
    ]

    return (
        f"{years} years of experience "
        f"with skills in "
        f"{', '.join(skills)}."
    )