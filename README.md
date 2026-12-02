# What will this naturalist see next?

CSE 158/258 Assignment 2. Given everything someone has recorded on iNaturalist in San Diego County so far in 2024, rank the species they haven't recorded yet, then check which ones they actually record in the next three months.

![Recall@10 on the Oct–Dec 2024 test split](assets/results.png)

## Results (1,781 test users, Oct–Dec 2024, full ranking over 5,773 species)

| Model | Recall@10 | Hit@10 | AUC |
|---|---|---|---|
| Popularity | .042 | .172 | .891 |
| Item cosine | .066 | .227 | .869 |
| BPR-MF | .074 | .263 | .915 |
| Recent popularity (last 30 days) | .076 | .240 | .884 |
| **LR ranker (CF + recency + geo + group)** | **.117** | **.340** | **.914** |

- **Time matters most.** Recent popularity alone ties BPR, and adding recency to the CF features is the largest single gain (+.030, paired bootstrap).
- **Place adds nothing** once collaborative filtering is in the model. Group affinity adds a small, reliable gain.
- The ranker is the best model in every month from April to December. Its accuracy drops 59% when each list is scored against another user's targets (shuffle test), so the gain is personal.
- Negative results: hard negatives and gradient boosting both do worse than the plain linear ranker.

## Files

| File | What it is |
|---|---|
| [`workbook.html`](workbook.html) | Notebook with all outputs, exported as HTML (download and open in a browser) |
| [`workbook.ipynb`](workbook.ipynb) | The same notebook: task, data, modeling, evaluation, related work |
| [`pull_inat_place.py`](pull_inat_place.py) | Pulls observations from the public iNaturalist API |

## Running it

```bash
pip install -r requirements.txt
# San Diego County is place_id 829 on iNaturalist
python pull_inat_place.py sandiego_2024_research.csv 829 2024-01-01 2024-12-31 research
jupyter nbconvert --to notebook --execute workbook.ipynb   # ~3 min
```

The data (about 50 MB) is not committed. A fresh pull may differ slightly from ours, because identifications on iNaturalist change over time.
