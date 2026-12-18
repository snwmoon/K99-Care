"""Use SQL for structured filters and score the resulting small candidate set."""

from django.db.models import F, Q

from .models import Article, Question
from .ranking import ranked_page


def article_candidates(*, garment="", fabric="", stain="", color=""):
    """Every selected filter is required. Either fabric layer can match."""
    articles = Article.objects.all()
    if garment:
        articles = articles.filter(garment__iexact=garment)
    if stain:
        articles = articles.filter(stain__iexact=stain)
    if color:
        articles = articles.filter(color__iexact=color)
    if fabric:
        articles = articles.filter(
            Q(fabric__iexact=fabric) | Q(lining__iexact=fabric)
        )
    return articles


def find_articles(*, q="", limit=20, **filters):
    articles = article_candidates(**filters)
    rows = articles.values(
        "id", "title", "summary", "garment", "fabric", "lining", "stain", "color"
    )
    return ranked_page(
        rows.iterator(chunk_size=128),
        q=q,
        limit=limit,
        heading="title",
        body="summary",
        facets=("garment", "fabric", "stain", "color"),
    )


def find_questions(*, q="", topic="", article=None, limit=20):
    """Fetch each answer and its linked article title in the same query."""
    questions = Question.objects.all()
    if topic:
        questions = questions.filter(topic=topic)
    if article is not None:
        questions = questions.filter(article_id=article)

    rows = questions.values(
        "id", "topic", "prompt", "answer", "article_id",
        article_title=F("article__title"),
    )
    return ranked_page(
        rows.iterator(chunk_size=128),
        q=q,
        limit=limit,
        heading="prompt",
        body="answer",
        facets=("topic",),
    )
