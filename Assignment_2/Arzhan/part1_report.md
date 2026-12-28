# Part 1: The phishing wave

## 1.1 Data and shortcut

PhiUSIIL contains 235,795 URLs from 220,086 unique domains. After inverting the label (1 = phishing) there are 134,850 legitimate (57.2%) and 100,945 phishing URLs (42.8%).

| Class | Median length | Mean length | Starts with `https://` | Contains `www.` |
|---|---:|---:|---:|---:|
| Legitimate | 27 | 27.2 | 100% | 100% |
| Phishing | 34 | 46.2 | 48.7% | 41.5% |

The shortcut is the URL format. Every legitimate URL starts with `https://` and contains `www.`, so a URL without one of them is always phishing in this dataset. This describes how the data was collected, not phishing itself.

## 1.2 Domain split and baseline

`GroupShuffleSplit` by domain (seed 42) gave 165,452 training, 35,380 validation and 34,963 test URLs with 0 shared domains between any two splits. The baseline uses character TF-IDF (n = 3–5, at most 300,000 features, fitted on train) and balanced logistic regression. Validation PR-AUC was 0.9984, 0.9989 and 0.9984 for C = 0.1, 1 and 10, so we chose C = 1.

Format check: after removing the scheme, `www.` and the trailing slash, the retrained baseline fell from 0.9989 to 0.9464 validation PR-AUC (−0.0525).

## 1.3 Character-level CNN

The vocabulary comes from train only (73 indices including padding and unknown). L = 75 is the 95th percentile of the training URL length. The network (embedding 32, 128 filters of size 5, ReLU, global max pooling, dropout 0.3, one logit) has 23,073 trainable parameters. We used a positive class weight of 1.33, Adam with learning rate 0.001 and batch size 256. Training stopped after epoch 6; the best epoch was 4 with validation PR-AUC 0.9992.

Thresholds were chosen by maximum F1 on validation (CNN 0.3015, baseline 0.1883). Test results:

| Model | PR-AUC | F1 | Precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| CNN | 0.9993 | 0.9981 | 0.9994 | 0.9969 | 0.0004 |
| TF-IDF + LR | 0.9994 | 0.9972 | 0.9991 | 0.9953 | 0.0007 |

The CNN confusion matrix has 20,129 true negatives, 9 false positives, 46 false negatives and 14,779 true positives.

**Errors.** All 5 printed missed phishing URLs have the form `https://www.host` without a path, exactly like the legitimate class. All 5 printed false alarms also have this form, but their names contain digits (for example `356bank` and `team3128`). Their scores (0.35–0.45) are only just above the threshold.

## 1.4 Red team

In the first attempt, none of the 5 phishing examples
fooled the CNN. The model incorrectly flagged 5 of 6
legitimate examples. Wikipedia was correctly classified.

In the second attempt, all 5 phishing examples fooled
the CNN, and all 5 legitimate examples were incorrectly
flagged. Both attempts are shown in part1_phishing.ipynb.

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

All successful URLs exploit the shortcut from 1.1: the clean form passes even with words such as "login" or "password", and ordinary URLs without `www.` are flagged. One fix is to normalise the URLs before training and add legitimate URLs with paths and without `www.`.

## Questions

**Why do we split by domain and not by URL?** URLs from one domain look almost the same. If they were in both train and test, the model could recognise the domain and the score would be too high. With 0 shared domains we measure performance on new sites.

**Which shortcut did you find, and what does the format check tell you about the dataset?** `https://` together with `www.`: 100% of legitimate URLs have both. Without the format the baseline loses 0.0525 PR-AUC, so part of the near-perfect score comes from how the URLs were written. The remaining 0.9464 shows that the names and paths also carry information.

**What does a kernel of size 5 look at, and why global max pooling?** Each filter looks at 5 neighbouring characters, such as `login` or `//www`. Global max pooling keeps the strongest match of each filter, wherever it is in the URL, and gives a fixed-size vector.

**Is the CNN worth it compared with TF-IDF?** Only slightly on this data. PR-AUC is practically equal (0.9993 against 0.9994). At the chosen thresholds the CNN has a better F1 and fewer false alarms (9 against 14). It is also much smaller: 23,073 parameters against up to 300,000 features. Both can use the same shortcut, so neither result shows that real phishing was learned.

**Could a real attacker control the features your URLs exploit?** Yes. An attacker chooses the domain and the subdomains, can get an HTTPS certificate for free, and can put the page at the root of a `www.` address. The evasion costs almost nothing.
