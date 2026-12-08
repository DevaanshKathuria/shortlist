def normalize(text):
    return " ".join(text.lower().split())


def check_quotes(candidate, resume_text):
    normalized_resume = normalize(resume_text)
    flagged = []

    for skill in candidate.skills:
        skill.verified = bool(skill.source_quotes) and all(
            normalize(q) and normalize(q) in normalized_resume
            for q in skill.source_quotes
        )
        if not skill.verified:
            flagged.append(skill)

    return flagged