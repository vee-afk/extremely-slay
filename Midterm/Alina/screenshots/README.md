# Explainable Deep Learning for Cyber Threat Detection

Alina Belonossova · CS-2427 · Midterm · Steps 3 and 6

These screenshots documented the local Jupyter run on macOS.

## 1. Setup

We loaded the libraries and fixed the random seed at 42.

![Setup](01_Setup.png)

## 2. Group Splits

We verified the saved partitions and checked the class counts for UNSW-NB15 and HDFS.

![Group Splits](02_Group_Splits.png)

## 3. Training and Validation

We chose thresholds by validation F1. The MLP achieved the highest validation AP on both datasets.

![Training and Validation](03_Training_and_Validation.png)

## 4. Test Metrics

We compared both models on the held-out sets. MLP test AP reached 0.991541 on UNSW-NB15 and 0.999869 on HDFS.

![Test Metrics](04_Test_Metrics.png)

## 5. SHAP Error Analysis

We grouped errors by direction, category and distance from the threshold. We estimated SHAP contributions using 32 training examples.

![SHAP Error Analysis](05_SHAP_Error_Analysis.png)

## 6. UNSW False Negatives

The table showed missed attacks. Record 2254812 scored 0.28878, just below the 0.29083 threshold.

![UNSW False Negatives](06_UNSW_False_Negatives.png)

## 7. Precision Recall Curves

We plotted precision against recall and marked the operating points selected on validation data.

![Precision Recall Curves](07_Precision_Recall_Curves.png)

## 8. Results Summary

We checked the error totals against the confusion matrices and generated a summary for each dataset.

![Results Summary](08_Results_Summary.png)
