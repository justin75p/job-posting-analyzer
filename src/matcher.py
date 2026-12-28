def calculate_match(posting_skills, resume_skills):
    # Compares a postings skills against a resume's skills, and returns a score based on matching skills

    matching = []
    missing = []

    for required_skill in posting_skills:
        if required_skill in resume_skills:
            matching.append(required_skill)
        else:
            missing.append(required_skill)

    if len(posting_skills) == 0:
        score = 0
    else:
        score = round((len(matching) / len(posting_skills))* 100)

    return {"score" : score, "matching" : matching, "missing" : missing}
    