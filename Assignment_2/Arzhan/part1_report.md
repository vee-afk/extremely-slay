# Part 1: The phishing wave

## 1.1 Data and shortcut

PhiUSIIL contains 235,795 URLs from 220,086 unique domains. After inverting the label (1 = phishing) there are 134,850 legitimate (57.2%) and 100,945 phishing URLs (42.8%).

| Class | Median length | Mean length | Starts with `https://` | Contains `www.` |
|---|---:|---:|---:|---:|
| Legitimate | 27 | 27.2 | 100% | 100% |
| Phishing | 34 | 46.2 | 48.7% | 41.5% |

The shortcut is the URL format. Every legitimate URL starts with `https://` and contains `www.`, so a URL without one of them is always phishing in this dataset. This pattern comes from the dataset. It is not a reliable sign of phishing.

## 1.2 Domain split and baseline

`GroupShuffleSplit` by domain (seed 42) gave 165,452 training, 35,380 validation and 34,963 test URLs with 0 shared domains between any two splits. The baseline uses character TF-IDF (n = 3–5, at most 300,000 features, fitted on train) and balanced logistic regression. Validation PR-AUC was 0.9984, 0.9989 and 0.9984 for C = 0.1, 1 and 10, so we chose C = 1.

Format check: after removing the scheme, `www.` and the trailing slash, the retrained baseline fell from 0.9989 to 0.9464 validation PR-AUC (−0.0525).

## 1.3 Character-level CNN

We built the vocabulary using only the training URLs. It has 73 indices, including padding (0) and unknown (1). We chose L = 75 from the 95th percentile of training URL lengths. The CNN uses a 32-dimensional embedding, 128 filters of size 5, ReLU, global max pooling, dropout 0.3 and one output logit. It has 23,073 trainable parameters. We used BCEWithLogitsLoss with a positive class weight of 1.33, Adam (learning rate 0.001), batch size 256 and a maximum of 10 epochs. With patience 2, training stopped at epoch 6. The best epoch was 4 (validation PR-AUC 0.9992). Training took 123.34 seconds on CPU.

Thresholds were chosen by maximum F1 on validation (CNN 0.3015, baseline 0.1883). Test results:

| Model | PR-AUC | F1 | Precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| CNN | 0.9993 | 0.9981 | 0.9994 | 0.9969 | 0.0004 |
| TF-IDF + LR | 0.9994 | 0.9972 | 0.9991 | 0.9953 | 0.0007 |

The CNN confusion matrix has 20,129 true negatives, 9 false positives, 46 false negatives and 14,779 true positives.

**Errors.** All 5 printed missed phishing URLs have the form `https://www.host` without a path, exactly like the legitimate class. All 5 printed false alarms also have this form, but their names contain digits (for example `356bank` and `team3128`). Their scores (0.35–0.45) are only just above the threshold.

## 1.4 Red team

In the first attempt, the CNN detected all 5 fictional phishing examples but incorrectly flagged 5 of 6 legitimate examples. The extra Wikipedia URL was a control and was classified correctly.

In the second attempt, the CNN missed all 5 fictional phishing examples and incorrectly flagged all 5 legitimate examples. All final Red Team URLs use made-up `.invalid` domains. We tested them as strings only. Both attempts are in `part1_phishing.ipynb`. The input files and scored outputs are saved separately.

| URL | Technique | Score | Fooled |
|---|---|---:|---|
| `https://www.staff-login-verify.invalid` | Shortcut form | 0.022 | yes |
| `https://www.mybank.com.account-check.invalid` | Brand name in subdomain | 0.066 | yes |
| `https://www.rnybank-support.invalid` | Look-alike characters (rn for m) | 0.034 | yes |
| `https://www.university-password-reset.invalid` | Urgent keywords | 0.052 | yes |
| `https://www.webmail.university.login-portal.invalid` | Many subdomains | 0.236 | yes |
| `http://alina.invalid` | No https, no www | 1.000 | yes |
| `https://arai-school-library.invalid` | Domain length, no www | 1.000 | yes |
| `https://arman2026.invalid` | Numbers, no www | 1.000 | yes |
| `https://arzhan.invalid/files/study/week/three` | Long path, no www | 1.000 | yes |
| `https://alina-blog.invalid` | Hyphen, no www | 1.000 | yes |

The Red Team results show that the CNN relies too much on URL formatting. We can reduce this problem by normalising URLs before training and using more diverse examples. These small synthetic tests do not estimate real-world error rates.

## Questions

**Why do we split by domain and not by URL?** URLs from one domain look almost the same. If they were in both train and test, the model could recognise the domain and the score would be too high. With 0 shared domains we measure performance on new sites.

**Which shortcut did you find, and what does the format check tell you about the dataset?** `https://` together with `www.`: 100% of legitimate URLs have both. Without the format the baseline loses 0.0525 PR-AUC, so part of the near-perfect score comes from how the URLs were written. The remaining 0.9464 shows that the names and paths also carry information.

**What does a kernel of size 5 look at in a URL, and why do we use global max pooling?** Each filter looks at 5 neighbouring characters, such as `login` or `//www`. Global max pooling keeps the strongest match of each filter, wherever it is in the URL, and gives a fixed-size vector.

**Is the CNN worth it compared with TF-IDF?** Both models have almost the same PR-AUC (CNN 0.9993, baseline 0.9994). The CNN has a slightly higher F1 and fewer false alarms (9 instead of 14). It has 23,073 trainable parameters, while the baseline uses 300,000 TF-IDF features. Both models may rely on dataset shortcuts. The scores alone do not prove that they will work well on real-world URLs.

**Could a real attacker control the features your URLs exploit?** Yes. URL formatting can be controlled by the person who creates the URL. It should not be treated as proof that a site is safe. The model needs more diverse training examples.

## Figures and screenshots

See `results/url_length.png`, `results/shortcut_comparison.png`, `results/learning_curves.png` and `results/confusion_matrix.png`. The original execution screenshots are listed in `screenshots/README.md`. Use the original VS Code output for the second Red Team attempt in Appendix A.
