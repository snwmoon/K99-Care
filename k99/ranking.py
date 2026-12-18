"""Small-archive ranking with illustrative weights and visible match reasons."""

from collections import Counter
from dataclasses import dataclass
from heapq import nsmallest


def normalize(text):
    return " ".join(text.casefold().split())


@dataclass(frozen=True)
class Match:
    score: int
    reasons: tuple[str, ...]


@dataclass(frozen=True)
class Keywords:
    phrase: str
    terms: tuple[str, ...]

    @classmethod
    def parse(cls, text):
        phrase = normalize(text)
        # Repeating a word must not earn additional term points.
        terms = tuple(dict.fromkeys(phrase.split()))
        return cls(phrase, terms)

    def evaluate(self, heading, body):
        """Require each term, counting it in the strongest matching field only."""
        title = normalize(heading)
        description = normalize(body)
        score = 0
        reasons = []

        for term in self.terms:
            if term in title:
                score += 3
                reasons.append(f"Title match: {term}")
            elif term in description:
                score += 1
                reasons.append(f"Text match: {term}")
            else:
                return None

        if len(self.terms) > 1 and self.phrase in title:
            score += 2
            reasons.append("Phrase in title")
        return Match(score, tuple(reasons))


class FacetCounts:
    """Count matching articles per filter, including both fabric layers."""

    def __init__(self, fields):
        self.counts = {field: Counter() for field in fields}

    @staticmethod
    def labels(row, field):
        if field == "fabric":
            # A wool shell and a wool lining still describe one article.
            values = (row["fabric"], row["lining"])
        else:
            values = (row[field],)
        return {normalize(value) for value in values if value.strip()}

    def add(self, row):
        for field, counter in self.counts.items():
            counter.update(self.labels(row, field))

    def as_dict(self):
        return {
            field: dict(sorted(counter.items()))
            for field, counter in self.counts.items()
        }


def ranked_page(rows, *, q, limit, heading, body, facets=()):
    """Count all eligible rows while retaining only the best results.

    Rows are field dictionaries streamed from the ORM. A stable secondary
    sort keeps repeated queries in the same order even when scores tie.
    """
    keywords = Keywords.parse(q)
    totals = FacetCounts(facets)
    count = 0

    def eligible():
        nonlocal count
        for row in rows:
            match = keywords.evaluate(row[heading], row[body])
            if match is None:
                continue

            count += 1
            totals.add(row)

            yield {
                **row,
                "score": match.score,
                "reasons": list(match.reasons),
            }

    def order(row):
        return -row["score"], normalize(row[heading]), row["id"]

    results = nsmallest(limit, eligible(), key=order)
    return {
        "count": count,
        "results": results,
        "facets": totals.as_dict(),
    }
