# Task 4 — MLP in PyTorch

## Answers

**1. What does pos_weight change in the loss, and how did you choose its value?**

In BCEWithLogitsLoss, pos_weight scales the positive-class contribution. A common choice is the ratio of benign to attack examples in the training set. Confirm the value and method from the MLP notebook.

**2. Why is early stopping done on validation data and never on the test set?**

Validation data guide checkpoint selection. Using the test set for early stopping would leak information into model selection.

**3. How large is the variation between seeds, and what does it mean for comparing models?**

Pending the MLP results. Insert the mean and standard deviation across at least three seeds and discuss whether the variation is large relative to differences between models.

## Conclusion

Pending the MLP results from Arzhan. Add the observed validation and test performance, variation across seeds, training time and inference time before finalizing this section.
