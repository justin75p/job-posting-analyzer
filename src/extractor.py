import re

import spacy

from skills import KNOWN_SKILLS


def extract_skills(text):
    """
    Extracts technical skills from text from either job postings or resumes.

    Workflow:
        1. Custom spaCy NER model — identifies skills in text (TODO)
        2. KNOWN_SKILLS keyword matching — catches anything NER missed
        3. spaCy dependency parsing — classifies each skill as required or preferred (TODO)
        4. LLM fallback — catches edge cases (TODO)

    Parameters:
        text (str): Raw text from either a job posting or a resume.

    Returns:
        dict: {
            "required": ["Python", "AWS"],
            "preferred": ["Docker", "React"]
        }
    Note: when used on a resume, all skills returned under "required"
    """
    # Step 2 of the workflow: keyword matching.
    # Steps 1, 3, and 4 are not built yet, so everything found goes under "required" for now.
    found = []

    for skill in KNOWN_SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return {"required": found, "preferred": []}