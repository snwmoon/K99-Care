from django.db import models


class Article(models.Model):
    """Searchable metadata for one garment care article."""

    title = models.CharField(max_length=180)
    garment = models.CharField(max_length=60, db_index=True)
    fabric = models.CharField(max_length=60, db_index=True)
    stain = models.CharField(max_length=60, db_index=True)

    def __str__(self):
        return self.title
