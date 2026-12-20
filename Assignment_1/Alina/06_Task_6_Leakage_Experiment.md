# Task 6 — Leakage Experiment

## Answers

**1. Which metric changed most between the naive and the clean pipeline, and why?**

Recall changed most in absolute terms, increasing from 0.995558 to 0.998541. The naive pipeline contained duplicate flows across training and testing. Different test populations and preprocessing may also have influenced the result. AP decreased slightly.

**2. How could a reviewer detect this kind of leakage in someone else's paper?**

A reviewer could check whether duplicates were removed before splitting, whether preprocessing was fitted only on training data, and whether identical feature vectors appear in both training and test sets. In our naive experiment, 58,381 test rows had training copies.

## Conclusion

The naive pipeline contained 58,381 overlapping test rows, approximately 13.75%. Recall increased from 0.995558 to 0.998541, while AP decreased from 0.999901 to 0.999833. Different test populations and feature handling also affect the comparison. Leakage can distort evaluation without improving every metric.
