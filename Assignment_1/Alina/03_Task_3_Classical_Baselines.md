# Task 3 — Classical Baselines

## Answers

**1. What does each baseline tell you that the MLP results alone cannot?**

Logistic regression shows how well a linear model can separate benign and attack flows. Gradient boosting shows how well a nonlinear tree-based model performs. Both help determine whether an MLP is worth its computational cost.

**2. Why do tree-based models often perform well on tabular flow features?**

Tree-based models capture nonlinear relationships, feature interactions and threshold effects. These properties are useful for network flow data.

## Conclusion

Histogram gradient boosting achieved a higher test AP than logistic regression, 0.999901 versus 0.976360. Its F1 was 0.996546 versus 0.935018. These baselines provide a reference for evaluating the MLP.
