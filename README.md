How many scientific papers are retracted, by whom and why? This dataset holds every notice in the Retraction Watch database, about 75,000 retractions, expressions of concern, corrections and reinstatements, with retractions counted by year, author country, publisher and reason. Crossref acquired the database in 2023 and made it public; Retraction Watch adds notices every working day.

## What stands out

- **2023 was the record year.** Journals retracted about 13,400 papers in 2023, more than twice as many as in 2022 or 2024. Almost 10,000 were at Hindawi, a Wiley-owned publisher that withdrew thousands of papers produced by paper mills.
- **Paper mills are a recent problem.** Retractions citing paper mills, businesses that sell fabricated papers, were almost unknown before 2020; they account for about 11,700 retractions since, two-thirds of them in 2023.
- **China appears on more than half.** Authors based in China are on about 37,600 retractions, 54% of the total, ahead of India and the United States (about 6,500 each).
- **The other spike was conference papers.** The 2010-11 peak, about 10,000 retractions, came mostly from IEEE, which withdrew about 8,500 conference papers.

## Data

- `data/notices-per-year.csv`: notices of each type per year.
- `data/retractions-by-country.csv`, `data/retractions-by-publisher.csv` and `data/retractions-by-reason.csv`: retractions per year by author country, publisher and reason.
- `data/notices.csv`: one row per notice: type, dates of the notice and the original paper, title, journal, publisher, author countries, article type, reasons and DOIs.

Years are the years of the notice, not of the original paper. A paper with authors in several countries counts once for each country, and a notice that gives several reasons counts once for each reason, so those tables add up to more than the number of retractions.

## Method and caveats

Retraction Watch finds notices on publisher websites, in scholarly databases and from tips, and codes the reasons with its own controlled list; its coverage of retractions is more complete than of corrections and expressions of concern. Notices are often added months after they appear, and reasons such as paper mills are often attributed later, so the latest year and its reasons will rise. Publisher names are as Retraction Watch records them; some publishers appear under more than one name (for example Springer and Springer Nature). Author lists, affiliations, URLs and notes are left out of `notices.csv` to keep it small; they are in the source file. About 50 notices with no known date (coded 1970 in the source) are in `notices.csv` but not in the yearly tables. Counts are not adjusted for the number of papers published, which has grown over time.

## Source and licence

[Retraction Watch database](https://gitlab.com/crossref/retraction-watch-data), published by Crossref, retrieved 19 December 2026 (the copy generated on 18 December 2026); Crossref's description of the data is in `archive/`. Crossref states no licence; it describes the database as made publicly available. Credit Retraction Watch and Crossref.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) downloads the database every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check. The figures quoted above will change as notices are added.
