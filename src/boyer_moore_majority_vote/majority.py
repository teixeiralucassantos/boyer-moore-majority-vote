"""The majority element problem, built from scratch, via the
Boyer-Moore voting algorithm: finds an element appearing more than
some threshold of the time using O(1) extra space and a single
pass, by treating every occurrence of the current "candidate" as a
vote for it and every other value as a vote against it - if a true
majority element exists, it's guaranteed to survive this
cancellation process no matter how its occurrences are interleaved
with everything else."""

from __future__ import annotations

__all__ = ["majority_element", "elements_above_one_third"]


def majority_element(values: list) -> object | None:
    """The element appearing strictly more than `len(values) // 2`
    times, or `None` if no such element exists.

    The algorithm tracks one candidate and a count: seeing the
    candidate again increments the count, seeing anything else
    decrements it, and the count hitting zero means the candidate
    and whatever opposed it have exactly cancelled out so far, so a
    fresh candidate is picked from that point on. A true majority
    element's votes always outnumber everything else's combined, so
    it can never be fully cancelled out and is guaranteed to be the
    candidate left standing at the end - but a second pass is still
    needed to confirm it (see below).
    """
    candidate = None
    count = 0
    for value in values:
        if count == 0:
            candidate = value
        count += 1 if value == candidate else -1

    if candidate is None:
        return None

    # The voting pass alone can't distinguish a genuine majority
    # element from one that merely survived the cancellation
    # process without actually appearing more than half the time
    # (e.g. [1, 2, 3] leaves 3 as the "candidate" with no real
    # majority at all) - an explicit count over the whole list is
    # the only way to confirm it actually qualifies.
    actual_count = sum(1 for value in values if value == candidate)
    return candidate if actual_count > len(values) // 2 else None


def elements_above_one_third(values: list) -> list:
    """Every element appearing strictly more than `len(values) // 3`
    times. There can be at most two such elements (since three
    elements each appearing more than a third of the time would
    together exceed the whole list), so this extends the same
    voting idea to track two candidates and two counters at once,
    with both counters decremented together whenever a value
    matches neither current candidate."""
    if not values:
        return []

    first_candidate = second_candidate = None
    first_count = second_count = 0

    for value in values:
        if value == first_candidate:
            first_count += 1
        elif value == second_candidate:
            second_count += 1
        elif first_count == 0:
            first_candidate, first_count = value, 1
        elif second_count == 0:
            second_candidate, second_count = value, 1
        else:
            first_count -= 1
            second_count -= 1

    threshold = len(values) // 3
    result = []
    for candidate in (first_candidate, second_candidate):
        if candidate is not None and sum(1 for v in values if v == candidate) > threshold:
            if candidate not in result:
                result.append(candidate)
    return result
