from calendar_api import overlapping_slots, has_overlap

def test_overlap_finds_shared_slots():
    a = ["Mon-6pm", "Tue-7pm", "Wed-5pm"]
    b = ["Tue-7pm", "Wed-5pm", "Fri-6pm"]
    assert overlapping_slots(a, b) == {"Tue-7pm","Wed-5pm"}

def test_has_overlap_returns_true_for_shared_slots():
    a = ["Mon-6pm", "Tue-7pm"]
    b = ["Tue-7pm", "Fri-9am"]
    assert has_overlap(a, b)

def test_has_overlap_false():
    a = ["Monday-6pm", "Tue-7pm"]
    b = ["Wed-5pm", "Thu-8pm"]
    assert not has_overlap(a,b)
