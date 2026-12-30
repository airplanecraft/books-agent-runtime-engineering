"""Optional Python practice before the exercises in Chapters 1 and 2.
Book: Chapter 1, section 1.3
Run: python python-warmup.py
"""

# A cinema receives a list of seat scans. One guest can leave and come back.
# Predict the evening scan count. Then count distinct show and seat pairs across both shows.
scans = [
    {"show": "evening", "seat": "B5"},
    {"show": "evening", "seat": "B5"},
    {"show": "evening", "seat": "C3"},
    {"show": "matinee", "seat": "B5"},
]


def count_scans(records: list, show: str) -> int:
    """The loop visits each dictionary once. Each match adds one."""
    total = 0
    for record in records:
        if record["show"] == show:
            total = total + 1
    return total


def count_seats(records: list) -> int:
    """Keep a pair of values for each seat at each show."""
    seen = []
    for record in records:
        if record["seat"] == "":
            raise ValueError("A seat number is missing.")
        pair = (record["show"], record["seat"])
        if pair not in seen:
            seen.append(pair)
    return len(seen)


# The function returns its result to the caller. print makes the result visible.
print("Evening scans", count_scans(scans, "evening"))
print("Distinct seats across shows, counting each show separately", count_seats(scans))

# Try this before looking at the checks below.
# 1. Change the second B5 to B6. Predict which result changes. Run again.
# 2. Change the matinee seat to an empty string. Read the last line of the error.
# 3. Restore the original seats. Add your own check for the matinee.
# Use fresh examples in checks so you can change the list above freely.
sample = [{"show": "noon", "seat": "A1"}, {"show": "noon", "seat": "A1"}]
assert count_scans(sample, "noon") == 2
assert count_scans(sample, "evening") == 0
assert count_seats(sample) == 1
assert count_seats([]) == 0
try:
    count_seats([{"show": "noon", "seat": ""}])
except ValueError as error:
    print("Missing-seat check passed.", error)
else:
    raise AssertionError("Expected an error for a missing seat.")
