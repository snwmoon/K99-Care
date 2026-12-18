"""Read-only search endpoints that do not require an account or log queries."""

from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .forms import ArticleForm, QuestionForm
from .queries import find_articles, find_questions


def respond(form, query):
    if not form.is_valid():
        return JsonResponse({"errors": form.errors.get_json_data()}, status=400)

    page = query(**form.cleaned_data)
    page["returned"] = len(page["results"])
    page["truncated"] = page["returned"] < page["count"]
    return JsonResponse(page)


@require_GET
def search(request):
    """Example: /search/?garment=coat&fabric=wool&stain=coffee"""
    return respond(ArticleForm(request.GET), find_articles)


@require_GET
def questions(request):
    """Example: /questions/?topic=fabric&article=1"""
    return respond(QuestionForm(request.GET), find_questions)
