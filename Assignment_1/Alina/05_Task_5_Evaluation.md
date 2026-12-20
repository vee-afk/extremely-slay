# Task 5 — Evaluation

## Answers

**1. Why is PR-AUC the primary metric here and not accuracy?**

PR-AUC measures the trade-off between precision and recall across thresholds. Accuracy can hide missed attacks when benign traffic dominates the dataset.

**2. Your FPR on the test set means how many false alarms per day for a SOC that sees 1 million flows per day?**

The boosting model's FPR was 0.000444. At the observed test prevalence, one million total flows would produce approximately 376 false alarms per day. If all one million flows were benign, the estimate would be 444.

**3. Is the vendor's claim of 99.9% accuracy meaningful? Explain using your own results.**

Accuracy alone is insufficient. Our boosting model achieved approximately 99.89% accuracy, but it still produced 124 false positives and missed 224 attacks. Precision, recall and FPR provide more operational information.

## Conclusion

Gradient boosting performed best among the two classical models. It produced 124 false positives and 224 false negatives. It detected 112 of 210 Bot flows. Heartbleed, Infiltration and SQL Injection had too few test examples for strong conclusions. The overall model ranking should include the MLP on the same test split.
