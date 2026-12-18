from django import forms
from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .queries import find_articles


class SearchForm(forms.Form):
    garment = forms.CharField(required=False, max_length=60)
    fabric = forms.CharField(required=False, max_length=60)
    stain = forms.CharField(required=False, max_length=60)
    q = forms.CharField(required=False, max_length=100)

    def clean(self):
        fields = super().clean()
        if not self.errors and not any(fields.values()):
            raise forms.ValidationError("Enter a keyword or select at least one filter.")
        return fields


@require_GET
def search(request):
    """Return up to 20 articles matching the supplied criteria."""
    form = SearchForm(request.GET)
    if not form.is_valid():
        return JsonResponse({"errors": form.errors.get_json_data()}, status=400)

    articles = find_articles(**form.cleaned_data)
    results = articles.values("id", "title", "garment", "fabric", "stain")[:20]
    return JsonResponse({"results": list(results)})
