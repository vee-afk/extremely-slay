# Task 2 — Cleaning and Leakage-Free Splits

## Answers

**1. Why must duplicates be removed before splitting and not after?**

Removing duplicates before splitting prevents copies from being assigned to different subsets. Removing duplicates separately within each split would leave cross-split copies.

**2. Why must column removal come before deduplication? What happens if Destination Port is dropped after deduplication?**

Removing a column can make previously distinct feature vectors identical. Dropping Destination Port after deduplication can therefore create new duplicates across splits.

**3. Which preprocessing steps learn from data, and which do not? Why does the difference matter?**

Median imputation, constant-feature selection and standard scaling learn from data. Fixed clipping and log1p do not. Fit learned steps on training data only, then apply them unchanged to validation and test data.

## Conclusion

The cleaned data were split into approximately 70% training, 15% validation and 15% testing. The cleaned-vector overlap checks returned zero for all split pairs. The upstream notebook also found matches after transformation, so complete independence of model inputs cannot be claimed. The reported counts were 274 for train–validation, 260 for train–test and 95 for validation–test.
