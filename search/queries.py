from .models import Article


def find_articles(*, garment="", fabric="", stain="", q=""):
    """Require every selected label and every keyword to match."""
    articles = Article.objects.all()
    labels = {"garment": garment, "fabric": fabric, "stain": stain}
    for field, value in labels.items():
        if value:
            articles = articles.filter(**{f"{field}__iexact": value})

    for word in q.split():
        articles = articles.filter(title__icontains=word)

    # Resolve duplicate titles consistently when limiting the result set.
    return articles.order_by("title", "pk")
