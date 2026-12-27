# Part 2 — The silent cluster

## Data preparation
The HDFS dataset contained 575,061 blocks and 29 event types. A stratified sample of 150,000 blocks with seed 42 contained 145,608 normal blocks and 4,392 anomalies. The median sequence length was 19, the 95th percentile was 28, and the maximum was 298. We split the sample into 105,000 training, 22,500 validation and 22,500 test blocks. No BlockIds were shared between training and testing. Of the test blocks, 21,642 had sequences seen in training and 858 had unseen sequences.

## Models and results
The baseline used event counts and balanced logistic regression. The GRU used 16-dimensional embeddings, 64 hidden units and packed sequences. Sequences longer than 28 events were truncated. The best validation AP was 0.9876 at epoch 8. Thresholds were chosen by validation F1.

| Model | Subset | AP | F1 | FPR |
|---|---|---:|---:|---:|
| Logistic regression | All | 0.9508 | 0.9791 | 0.0012 |
| Logistic regression | Unseen | 0.8901 | 0.9402 | 0.0275 |
| GRU | All | 0.9910 | 0.9815 | 0.0001 |
| GRU | Unseen | 0.9683 | 0.9474 | 0.0043 |

Shuffling events reduced GRU AP from 0.9910 to 0.0655. The model is sensitive to event order. Shuffling also produces sequences that may be unrealistic.

## Block examples
The first detected anomaly contained E7, an exception during block writing. The second contained E28, an addStoredBlock request for a block that did not belong to any file. The missed anomaly contained E27, a redundant addStoredBlock request. Its score of 0.8645 was below the validation threshold of 0.9395. These events are observations and do not establish which features caused each score.

## Defence questions
Repeated event sequences are common in real logs even for different blocks. We keep distinct blocks and report unseen sequences separately to measure generalisation beyond exact repeats. The order test reduced AP by 0.9256, showing strong sensitivity to order. Without packing, the GRU would process padding as extra time steps, and the final hidden state could depend on padding length.
