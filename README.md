# K99 Care | Domain-Specific Search Engine

*Industry project · October 2022 to May 2023 · Python · Django · PostgreSQL*

K99 Care helped dry cleaning professionals find advice in a large archive by narrowing their search to a particular garment, fabric, and stain.

**Role** | Co-developed the backend within a four-person team.

## Design and Development

- Designed a relational database schema for garment care articles and implemented search APIs that combined multiple filters.
- Created user manuals and walkthrough videos to help shop owners use the search tools.

## Search example

For a coffee stain on a wool coat, filtering by **coat** and **wool** narrows the [four fictional records](search/fixtures/examples.json) to two articles. Selecting **coffee** leaves one match.

The [Django model](search/models.py) defines the searchable fields. The [JSON endpoint](search/views.py) validates each request and passes it to the [query builder](search/queries.py), which combines filters with optional title keywords.

This Django app is an independently written portfolio example. It contains no company source code or production records.
