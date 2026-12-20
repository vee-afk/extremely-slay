# Answers for Task 1 and Task 2

Aray Nurdillayeva (nurdillayevaaray). All numbers are from `results/task1/` and `results/task2/`.

## Task 1: Data Audit

**Which problem found in the audit is the most dangerous for model evaluation, and why?**

For me the most dangerous is duplicate rows. There are 331,200 exact copies, it is 11.7% of all data. If we split randomly, the same row can be in train and in test, so model just remember it and in test it looks like model is very good, but actually it saw this row before. So the score is fake high and we cant trust it. Also it is not equal for all attacks, PortScan has 42.9% duplicates and SSH-Patator 45.4%, so exactly these attacks would look much easier than they are.
Conflicting labels (719 vectors with BENIGN and attack) is also bad, but it is less rows, duplicates are more.

**Why does the dataset contain a day with benign traffic only, and why is that day useful?**

Monday is only normal traffic (529,918 flows, no attacks). I think the authors made it to record how the network looks normally, before they start attacking it. It is useful because it is clean baseline of normal behaviour, model can learn what is "normal" from it. Also it gives a lot of benign examples that are not mixed with attack traffic, and it can be used to check false alarms, because any alarm on Monday is false positive.

## Task 2: Cleaning and Leakage-Free Splits

**Why must duplicates be removed before splitting and not after?**

Because if we split first, copies of one row already go to different splits, for example one copy in train and one in test. After that removing duplicates inside each split does not help, the copy in test is still the same as in train. So the test is not "new" data anymore. If we remove before, every row is unique and it can be only in one split. In my notebook the overlap check shows 0 / 0 / 0 between train, val and test.

**Why must column removal come before deduplication? What happens if you drop Destination Port after deduplicating?**

Because two rows can be different only in one column. If we remove this column, they become the same row, so new duplicates appear. If we already did deduplication before, these new copies stay in data and can go into train and test both. I checked it: when I deduplicate first and drop Destination Port after, 299,350 new duplicate rows appear. So it is a lot of leakage. That is why we drop columns first, then deduplicate.

**Which of your preprocessing steps learn from the data, and which do not? Why does the difference matter?**

Learn from data (fitted only on train):
- SimpleImputer (median) - remembers median of every column
- VarianceThreshold - remembers which columns are constant in train (it removed 8 columns)
- StandardScaler - remembers mean and std

Do not learn (just fixed rules, same for every row):
- log1p
- fixing the broken label (`�` to `-`)
- Infinity to NaN, clipping negative values to 0, the `_missing` flag for Init_Win_bytes

It matters because steps that learn see the numbers of data. If we fit them on all data, the median and mean also include test rows, so some information from test goes into training, that is leakage. Fixed rules dont look at other rows, so they are safe to do before the split. That's why I fit the pipeline on train and only use transform on val and test.

---

*I used Claude (AI tool) to help organize notebooks and check the answers. This needs to be written in Appendix B of the report.*
