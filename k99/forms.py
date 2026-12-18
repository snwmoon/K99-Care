"""Validate the two public query formats without storing requests."""

from django import forms

from .models import Question


class QueryForm(forms.Form):
    q = forms.CharField(required=False, max_length=100)
    limit = forms.IntegerField(required=False, min_value=1, max_value=50)

    def clean_limit(self):
        return self.cleaned_data["limit"] or 20

    def clean_q(self):
        text = " ".join(self.cleaned_data["q"].split())
        if text and not any(char.isalnum() for char in text):
            raise forms.ValidationError("Enter a word or a number.")
        return text

    def clean(self):
        values = super().clean()
        unknown = set(self.data) - set(self.fields)
        if unknown:
            raise forms.ValidationError("Unsupported search parameter.")
        if hasattr(self.data, "getlist"):
            for key in self.data:
                if len(self.data.getlist(key)) > 1:
                    raise forms.ValidationError("Supply each filter only once.")
        if not self.errors and not any(v for k, v in values.items() if k != "limit"):
            raise forms.ValidationError("Enter a keyword or select a filter.")
        return values


class ArticleForm(QueryForm):
    garment = forms.CharField(required=False, max_length=60)
    fabric = forms.CharField(required=False, max_length=60)
    stain = forms.CharField(required=False, max_length=60)
    color = forms.CharField(required=False, max_length=30)


class QuestionForm(QueryForm):
    topic = forms.ChoiceField(required=False, choices=Question.Topic.choices)
    article = forms.IntegerField(required=False, min_value=1, max_value=2147483647)
