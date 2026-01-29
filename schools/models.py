from django.db import models
from django.utils.text import slugify

class School(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=128)
    slug = models.SlugField(max_length=255, unique=True)
    premium = models.BooleanField(default=False)
    domain = models.CharField(max_length=255, null=True, blank=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('name','country')

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name)
            suffix = ''
            candidate = f"{base}{suffix}"
            i = 1
            while School.objects.filter(slug=candidate).exists():
                candidate = f"{base}-{i}"
                i += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.country})"
