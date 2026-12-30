def letter_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    for threshold, grade in [(80, "A"), (70, "B"), (60, "C")]:
        if score >= threshold:
            return grade
    return "F"
