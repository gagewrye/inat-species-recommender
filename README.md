# What will this naturalist see next?

CSE 158/258 Assignment 2. For every iNaturalist observer in San Diego County, using only what they recorded before October 2024, we make two separate predictions:

1. **Likely next:** the 10 new species they are most likely to record in Oct–Dec.
2. **Discover:** 5 species near them, in season and close to their interests, that observers tend to overlook. People log large, colourful species and skip drab, common ones, so a recommender trained on their logs would repeat that bias.

![Species heavy observers find but casual observers skip](assets/bias.png)

## Results (test: Oct–Dec 2024, full ranking, history before October only)

**Likely next (1,781 users)**

| Model | Recall@10 | AUC |
|---|---|---|
| Popularity | .042 | .891 |
| BPR-MF | .074 | .915 |
| Recent popularity (last 30 days) | .076 | .884 |
| **LR ranker (CF + recency + place + group)** | **.117** | **.914** |

**Discover (1,006 users who recorded an overlooked species)**

| Ordering of overlooked species near you | Overlooked Recall@5 | In user's main group | Distinct species |
|---|---|---|---|
| Random | .022 | 32% | 382 |
| Most overlooked first | .021 | 22% | 106 |
| Predictive LR ranker | .107 | 59% | 256 |
| **Similarity to your history (Discover)** | **.085** | **75%** | **288** |

- Knowing what's in season matters most for "likely next". Place adds nothing once collaborative filtering is in the model.
- Being overlooked isn't enough on its own; similarity to what the user already logs is what makes Discover work. The predictive ranker finds a few more of these species but is less on-topic and suggests more popular ones.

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
