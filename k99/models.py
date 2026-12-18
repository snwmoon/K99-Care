"""Only searchable content belongs in this example schema."""

from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=180)
    summary = models.TextField()
    garment = models.CharField(max_length=60)
    fabric = models.CharField(max_length=60)
    lining = models.CharField(max_length=60, blank=True)
    stain = models.CharField(max_length=60)
    color = models.CharField(max_length=30)

    def __str__(self):
        return self.title


class Question(models.Model):
    class Topic(models.TextChoices):
        FABRIC = "fabric", "Fabric identification"
        STAIN = "stain", "Stain identification"
        SEARCH = "search", "Using the archive"

    article = models.ForeignKey(
        Article, related_name="questions", on_delete=models.CASCADE
    )
    topic = models.CharField(max_length=20, choices=Topic.choices, db_index=True)
    prompt = models.CharField(max_length=240)
    answer = models.TextField()

    def __str__(self):
        return self.prompt
