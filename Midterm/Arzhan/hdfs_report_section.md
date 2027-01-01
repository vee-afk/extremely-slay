# Supplementary experiment: HDFS_v1

HDFS_v1 contains 575,061 labelled blocks from Hadoop system logs collected on 9–11 November 2008. There are 558,223 normal blocks and 16,838 anomalous blocks (2.93%). The input contains 29 event-count features. The original dataset is available through Loghub and Zenodo. The labels represent system anomalies, not confirmed cyberattacks. The data is available for academic research under the Loghub conditions. A known limitation is frequent repetition of the same event patterns. The labels were made by rules and were not independently verified in this study.

We checked the original counts, labels and event sequences. No exact duplicate source rows or duplicate block IDs were present. The outcome variables Label and Type were removed because they reveal the target. The block ID, the target and the ordered event sequence were excluded from the count model. We used 29 event-count features. We retained repeated patterns belonging to different block IDs because the leakage audit needs to measure their overlap.

The main split groups blocks with identical event-count vectors. The train, validation, and test partitions contain 398,289, 68,667, and 108,105 blocks respectively. Their anomaly counts are 11,597, 3,761, and 1,480. The split sizes differ from 70/15/15 because one count group contains 300,395 blocks. Train and test have zero duplicate block IDs, exact sequences or event-count vectors in common. The random split has 86,222 test rows with a matching train count vector and 84,298 test rows with a matching exact sequence. StandardScaler was fitted on each training partition only. The fixed seed and exact indices are saved for future use.

## Leakage comparison

| Split | Test PR-AUC (AP) | F1 | Precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| Group | 0.9862 | 0.9866 | 0.9787 | 0.9946 | 0.00030 |
| Random | 0.9914 | 0.9879 | 0.9779 | 0.9980 | 0.00068 |

Logistic Regression was trained twice using the same hyperparameters, with thresholds selected on the respective validation set. Random split obtained 0.0053 higher AP, but almost every test count pattern was seen during training. Group split avoids this overlap and tests unseen patterns. The split also changes the anomaly ratio and the test examples, so the metric difference cannot be attributed to leakage alone. Published HDFS experiments should report their split method, and scores from different evaluation protocols should not be directly compared.

## References

1. W. Xu et al., “Detecting Large-Scale System Problems by Mining Console Logs,” ACM SOSP, 2009.
2. J. Zhu et al., “Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics,” IEEE ISSRE, 2023. https://arxiv.org/abs/2008.06448.
3. Loghub data, https://zenodo.org/records/8196385.
