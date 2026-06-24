def scoring(a, b):
    score = 0
    if a["school"] == b["school"]:
        score += 3
    if a["major"] == b["major"]:
        score += 3
    if a["study_style"] == b["study_style"]:
        score += 1
    shared = set(a["courses"]) & set(b["courses"])
    score += 2 * len(shared)

    return score 
            
jane = {"name": "john", "school": "UCLA", "major": "CS", "study_style": "quiet", "courses": ["CS111"]}
john = {"name": "jane", "school": "UCLA", "major": "CS", "study_style": "Loud", "courses": ["CS111", "CS112"]}
print(scoring(jane, john))