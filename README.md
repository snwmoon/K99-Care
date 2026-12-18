# K99 Care | Domain-Specific Search Engine

*Industry project · October 2022 to May 2023 · Python · Django · PostgreSQL*

K99 Care helped dry cleaning professionals find advice in a large archive by narrowing their search to a particular garment, fabric, and stain.

**Role** | Co-developed the backend within a four-person team.

## Design and Development

- Designed a relational database schema for garment care articles and implemented search APIs that combined multiple filters.
- Created user manuals and walkthrough videos to help shop owners use the search tools.

## Search example

This repository presents an independently written Django app illustrating selected search features from the industry project. It uses [eight fictional articles and six questions](k99/fixtures/examples.json). All scoring weights are illustrative.

- [Filter cases](k99/queries.py) by garment, fabric, stain, and color. A wool search checks both the outer fabric and lining.
- [Rank matches](k99/ranking.py) by keyword placement. A title match earns more points than a summary match, and the response explains each score.
- [Browse related questions](k99/views.py) by topic or [linked article](k99/models.py).

For example, selecting **coat** and **wool** leaves two articles. Adding **coffee** narrows the results to *Coffee marks on a wool coat*.
