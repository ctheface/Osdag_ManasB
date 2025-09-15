from django.db import models


class Prism(models.Model):
    SHAPE_CHOICES = [
        ("rectangular", "Rectangular"),
        ("cylinder", "Cylinder"),
    ]

    name = models.CharField(max_length=100, blank=True)
    shape = models.CharField(max_length=32, choices=SHAPE_CHOICES)

    # Generic parameters; unused fields can be null
    length = models.FloatField(null=True, blank=True)
    width = models.FloatField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)
    radius = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:  # pragma: no cover
        return self.name or f"{self.shape} #{self.pk}"


