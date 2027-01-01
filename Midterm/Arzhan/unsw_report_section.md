# Primary experiment: UNSW-NB15

## Step 2. Dataset preparation

UNSW-NB15 contains labelled network flows. The source has 49 columns, including the binary attack label and attack category. It has nine attack categories. The complete local archive contained 2,540,047 data rows. Three identical rows occurred at the boundaries between the source CSV files; after removing them, there were 2,540,044 flows (2,218,761 normal and 321,283 attacks). Collection dates were 22 January to 18 February 2015 (UTC); captures were not continuous. The full source was profiled, but for the modelling experiment we selected 400,000 rows without replacement with seed 42 before inspecting model scores, to fit the local memory budget.

We removed 5,514 sampled rows belonging to identical raw-input groups with conflicting attack categories (1,437 groups; no conflicting binary label groups), and 41,042 repeated raw records. The cleaned cohort has 353,444 flows: 327,382 normal and 26,062 attack (7.37%). The original distribution changed during cleaning, so the results refer to this study cohort, not a full-dataset benchmark.

We excluded the target, attack category, raw IP addresses, port numbers, timestamps, TCP base sequence values and cross-flow `ct_*` aggregate features. We retained 29 flow-level inputs, including duration, bytes, packets, TTL, jitter, TCP timing, protocol, state and service. The 181,347 missing `is_ftp_login` values were retained and imputed with a median learned on train only. Other selected inputs had no missing/invalid values. The scaler and categorical vocabulary were also fitted on train only. The group split uses the unordered source/destination IP pair, so that the same pair cannot cross partitions. Individual hosts can still appear across partitions.

| Split | Partition | Rows | Normal | Attack | Endpoint pairs |
|---|---|---:|---:|---:|---:|
| Group | Train | 249,087 | 230,944 | 18,143 | 110 |
| Group | Validation | 53,455 | 49,440 | 4,015 | 25 |
| Group | Test | 50,902 | 46,998 | 3,904 | 24 |
| Random | Train | 247,410 | 229,167 | 18,243 | 158 |
| Random | Validation | 53,017 | 49,108 | 3,909 | 152 |
| Random | Test | 53,017 | 49,107 | 3,910 | 152 |

Both partitions are created from the same cleaned cohort. Exact indices and source fingerprints are saved. The group split is the primary evaluation and the random split is only for leakage comparison.

## Step 5. Leakage audit

| Train vs test overlap | Group | Random |
|---|---:|---:|
| Duplicate record IDs | 0 | 0 |
| Shared unordered endpoint pairs | 0 | 151 |
| Test flows in a seen endpoint pair | 0 | 53,016 |
| Exact raw duplicate rows | 0 | 0 |
| Exact projected feature matches | 10,173 | 9,847 |
| Near candidate matches without exact projected match | 27,738 | 29,163 |

Near candidates share the same protocol, state, service, directional bytes, packets, TTL and duration rounded to milliseconds, but do not share the full projected input. These are possible repeated measurements, not proven duplicate sessions. Projected matches remain because different raw sessions can have the same selected features. The audit reports them separately.

Both Logistic Regression models use balanced class weights, identical hyperparameters, and preprocessing fitted independently on each training split. Maximum validation F1 determines the respective decision threshold. AP is the main test metric.

| Split | Test AP | F1 | Precision | Recall | FPR | Train time (s) | Inference (ms/1,000 flows) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Group | 0.976697 | 0.934103 | 0.880326 | 0.994877 | 0.011235 | 4.863 | 0.126 |
| Random | 0.955570 | 0.910757 | 0.894257 | 0.927877 | 0.008736 | 4.586 | 0.128 |

The grouped model's AP was higher by 0.021127. The random split reused nearly every endpoint pair in test, but did not have the higher AP. These partitions contain different traffic and different mixes of attacks. Therefore we cannot say that leakage alone caused the score difference. The group split reduces endpoint-pair overlap, not all forms of dependence. Results should be reported with the exact feature set, source, cohort, split and metric definition. Timing is measured on the local machine; it is not a hardware-independent benchmark.

## References

1. N. Moustafa and J. Slay, "UNSW-NB15: a comprehensive data set for network intrusion detection systems," MilCIS, 2015. DOI: 10.1109/MilCIS.2015.7348942.
2. N. Moustafa and J. Slay, "The evaluation of Network Anomaly Detection Systems: Statistical analysis of the UNSW-NB15 data set and comparison with the KDD99 data set," Information Security Journal: A Global Perspective, 2016.
3. UNSW-NB15 data, https://doi.org/10.26190/5d7ac5b1e8485.
4. Download mirror, https://www.kaggle.com/datasets/mrwellsdavid/unsw-nb15.
