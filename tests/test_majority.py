import random
from collections import Counter

from boyer_moore_majority_vote import elements_above_one_third, majority_element


def _brute_majority(values):
    if not values:
        return None
    value, count = Counter(values).most_common(1)[0]
    return value if count > len(values) // 2 else None


def _brute_above_third(values):
    if not values:
        return []
    threshold = len(values) // 3
    return sorted(v for v, count in Counter(values).items() if count > threshold)


class TestMajorityElement:
    def test_a_known_example(self):
        assert majority_element([3, 2, 3]) == 3

    def test_a_majority_interleaved_with_other_values(self):
        assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2

    def test_no_majority_element_returns_none(self):
        assert majority_element([1, 2, 3]) is None

    def test_an_empty_list_returns_none(self):
        assert majority_element([]) is None

    def test_a_single_element_is_its_own_majority(self):
        assert majority_element([5]) == 5

    def test_a_candidate_that_survives_voting_without_being_a_real_majority_is_rejected(self):
        """The voting pass alone can leave a "candidate" standing
        even when nothing in the list actually appears more than
        half the time (e.g. three distinct values cancel out to
        leave the last one as candidate) - the second verification
        pass is what catches this and correctly returns None."""
        assert majority_element([1, 2, 3, 4, 5]) is None


class TestElementsAboveOneThird:
    def test_a_single_qualifying_element(self):
        assert elements_above_one_third([3, 2, 3]) == [3]

    def test_two_qualifying_elements(self):
        assert sorted(elements_above_one_third([1, 1, 1, 3, 3, 2, 2, 2])) == [1, 2]

    def test_both_elements_in_a_two_element_list_qualify(self):
        assert sorted(elements_above_one_third([1, 2])) == [1, 2]

    def test_an_empty_list_returns_an_empty_list(self):
        assert elements_above_one_third([]) == []

    def test_no_duplicate_elements_in_the_result(self):
        result = elements_above_one_third([1, 1, 1, 1, 1, 1])
        assert len(result) == len(set(result))


class TestRandomStressAgainstBruteForce:
    def test_majority_element_matches_a_counter_based_reference(self):
        """The core correctness property: Boyer-Moore voting's
        result must match a straightforward Counter-based count-
        and-compare reference across many random lists, confirming
        the cancellation process (and its mandatory second
        verification pass) never reports a false majority or
        misses a genuine one."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 4) for _ in range(n)]
            assert majority_element(values) == _brute_majority(values)

    def test_elements_above_one_third_matches_a_counter_based_reference(self):
        rng = random.Random(2)
        for _ in range(300):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 4) for _ in range(n)]
            assert sorted(elements_above_one_third(values)) == _brute_above_third(values)
