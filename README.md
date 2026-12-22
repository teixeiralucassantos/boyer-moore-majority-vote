# boyer-moore-majority-vote

The majority element problem, built entirely from scratch, via the
Boyer-Moore voting algorithm: finds an element appearing more than
half (or more than a third, for the extended variant) of a list in
a single pass using O(1) extra space - no hash map of counts
needed, unlike the more obvious counting approach.

## Decisions worth knowing

- **A single candidate-and-counter pair survives a full pass of
  cancellation voting**: every occurrence of the current candidate
  increments the counter, everything else decrements it, and
  hitting zero means a fresh candidate takes over from that point.
  A genuine majority element's votes always outnumber everything
  else combined, so it mathematically cannot be fully cancelled out
  - it's guaranteed to be the candidate left standing when the pass
  ends.
- **A second verification pass is mandatory, not optional.**
  Surviving the voting process only means a value *could* be a
  majority element if one exists - it does not confirm one
  actually exists. `[1, 2, 3, 4, 5]` leaves `5` as the "winning"
  candidate purely from cancellation arithmetic, even though
  nothing in that list appears more than once. Explicitly counting
  the candidate's real occurrences afterward is what distinguishes
  a genuine majority from this false positive.
- **`elements_above_one_third` tracks two candidates and two
  counters simultaneously**, since at most two elements can ever
  each appear more than a third of the time (three such elements
  would together need more than the whole list). Both counters are
  decremented together only when a value matches neither current
  candidate, which is the natural two-candidate generalization of
  the single-candidate cancellation idea.

## Usage

```python
from boyer_moore_majority_vote import majority_element, elements_above_one_third

majority_element([3, 2, 3])                     # 3
majority_element([1, 2, 3])                      # None
elements_above_one_third([1, 1, 1, 3, 3, 2, 2, 2])  # [1, 2]
```

## Tests

`pytest` (13 tests) plus an end-to-end demo: an election-winner
scenario, a genuinely split vote correctly reporting no majority, a
runoff-qualification scenario for the one-third variant, edge
cases, and 400 random vote distributions all matching direct
Counter-based references for both functions.

- `test_a_candidate_that_survives_voting_without_being_a_real_majority_is_rejected`
  specifically targets the scenario that makes the mandatory second
  pass necessary, and the random-stress tests confirm both
  functions agree with the simplest possible exhaustive-counting
  reference across a wide variety of distributions.

## Known limitations

- `majority_element` only finds an element appearing strictly more
  than half the time; it does not report a plurality winner
  (merely the most common element) when no true majority exists.
- The general k-way extension (finding every element appearing
  more than `1/k` of the time, for arbitrary k) is not provided;
  only the single-majority and one-third variants are implemented,
  though the same two-steps-ahead generalization pattern would
  extend to any fixed k.
