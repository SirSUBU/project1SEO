def overlapping_slots(a_free, b_free):
    """The free slots two students share."""
    return set(a_free) & set(b_free)

def has_overlap(a_free, b_free):
    "this will be true if they have freetime"
    return len(overlapping_slots(a_free, b_free)) > 0

if __name__ == "__main__":
    jane_free = ["Mon-6pm", "Tue-7pm", "Wed-5pm"]
    john = ["Tue-7pm", "Wed-5pm", "Thu-8pm"]
    print(overlapping_slots(jane_free, john_free))
    print(has_overlap(jane_free, john_free))

