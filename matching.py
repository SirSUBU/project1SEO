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
            
#jane = {"name": "john", "school": "UCLA", "major": "CS", "study_style": "quiet", "courses": ["CS111"]}
#john = {"name": "jane", "school": "UCLA", "major": "CS", "study_style": "Loud", "courses": ["CS111", "CS112"]}
#print(scoring(jane, john))


def find_matches(target, others):
    result = []
    for other in others:
        if other["name"] == target["name"]:
            continue
        s = scoring(target, other)
        result.append((other["name"], s))
    result.sort(key=lambda x: x[1], reverse=True)
    return result
#print(find_matches(jane, [john]))

if __name__ == "__main__":
    jane = {
        "name": "Jane",
        "school": "UIC",
        "major": "Computer Science",
        "study_style": "quiet review",
        "courses": ["Intro to Computer Science"],
    }
    john = {
        "name": "John",
        "school": "UIC",
        "major": "Computer Science",
        "study_style": "group practice",
        "courses": ["Intro to Computer Science", "Calculus I"],
    }

    print(scoring(jane, john))
    print(find_matches(jane, [john]))
