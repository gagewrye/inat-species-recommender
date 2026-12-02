# Recommending species to iNaturalist observers

CSE 158/258 (UC San Diego) Assignment 2. A recommender for [iNaturalist](https://www.inaturalist.org), the app where people photograph wild plants and animals and the community identifies them.

**Slides:** [`slides.pdf`](slides.pdf) · **Notebook:** [`workbook.html`](workbook.html) (download and open in a browser) or [`workbook.ipynb`](workbook.ipynb)

## What

Using 349k research-grade observations from San Diego County in 2024, I make two predictions for each observer, using only what they recorded before October:

1. **Likely next:** the 10 new species they're most likely to record in Oct–Dec.
2. **Discover:** 5 species near them, in season and similar to what they already log, that casual observers tend to skip.

## Why

iNaturalist tells you what you found, but nothing in it suggests what to look for. A third of San Diego observers logged a single observation in 2024. People also log large, colourful species and skip drab common ones, so a recommender trained on their logs would push the same species. The Discover list is meant to counter that.

![Species heavy observers find but casual observers skip](assets/bias.png)

## Results

**Likely next** (1,781 test users, Oct–Dec 2024, full ranking over 5,773 species)

| Model | Recall@10 |
|---|---|
| Popularity | .042 |
| Item cosine | .066 |
| BPR-MF | .074 |
| Recent popularity (last 30 days) | .076 |
| **Logistic-regression ranker** (CF scores + recency) | **.117** |

- Recency is the biggest gain; location adds nothing once the model has the user's history.
- The ranker is the best model in every month from April to December, and at every history size.
- Under leave-one-out evaluation, BPR looks best and recency looks useless. The temporal split reverses both, which is why the project splits by time.

**Discover** (1,006 users who later recorded an overlooked species)

| Ordering | Recall@5 on overlooked species | In user's main group |
|---|---|---|
| Random | .022 | 32% |
| Most overlooked first | .021 | 22% |
| Predictive ranker | .107 | 59% |
| **Similarity to the user's history** | **.085** | **75%** |

Matching the user's interests is what makes the list work. The predictive ranker has higher recall but suggests more popular, less relevant species.

On Wittich et al.'s (2018) location + month task, this data shows the same pattern they report: location carries most of the signal, and the month prior improves the ranking.

## Running it

```bash
pip install -r requirements.txt
# San Diego County is place_id 829 on iNaturalist
python pull_inat_place.py sandiego_2024_research.csv 829 2024-01-01 2024-12-31 research
jupyter nbconvert --to notebook --execute workbook.ipynb   # ~4 min, ~5 GB RAM
```

The data (about 50 MB) isn't committed. A fresh pull may differ slightly, since identifications on iNaturalist change over time.
