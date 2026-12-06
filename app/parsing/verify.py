def normalize(text):
    return " ".join(text.lower().split())


def check_quotes(candidate, resume_text):
    normalized_resume = normalize(resume_text)
    flagged = []

    for skill in candidate.skills:
        for quote in skill.source_quotes:
            if normalize(quote) not in normalized_resume:
                flagged.append(skill)
                break

    return flagged