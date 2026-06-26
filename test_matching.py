from matching import scoring, find_matches

def make(name, school="UCLA", major="CS", style="quiet", courses=None):
    return {"name": name, "school": school, "major": major,
            "study_style": style, "courses": courses or []}


def test_only_school_matches():
    a = make("a", major="Math", style="loud")
    b = make("b", major="Bio", style="quiet")
    assert scoring(a, b) == 3


def test_everything_matches():
    a = make("a", courses=["CS111", "MATH31"])
    b = make("b", courses=["CS111", "MATH31"])
    assert scoring(a, b) == 11        # 3 + 3 + 1 + (2 shared × 2)


def test_nothing_matches():
    a = make("a")
    b = make("b", school="MIT", major="Bio", style="loud", courses=["BIO101"])
    assert scoring(a, b) == 0


def test_find_matches_ranks_and_skips_self():
    target = make("target", courses=["CS111"])
    weak   = make("weak", school="MIT", major="Bio", style="loud")
    strong = make("strong", courses=["CS111"])
    results = find_matches(target, [target, weak, strong])
    assert results[0][0] == "strong"
    names = [name for name, score in results]
    assert "target" not in names