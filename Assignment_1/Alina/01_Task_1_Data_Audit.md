# Task 1 — Data Audit

## Answers

**1. Which problem found in the audit is the most dangerous for model evaluation, and why?**

Duplicate flows are especially dangerous because identical examples can appear in training and testing. This can make the model's performance on genuinely unseen flows appear better than it is.

**2. Why does the dataset contain a day with benign traffic only, and why is that day useful?**

Monday provides a baseline of normal network activity. It helps characterize benign traffic and can be used to assess false alarms. Its traffic may differ from other days, so it cannot represent every normal network condition.

## Conclusion

The audit of 2,830,743 raw flows identified duplicates, conflicting labels, invalid values, redundant features and class imbalance. These findings informed the cleaning steps before model training.
