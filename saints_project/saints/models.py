from django.utils.text import slugify
from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [ ('martyr', 'Martyr'), ('docteur', 'Docteur'), ('vierge', 'Vierge'), ('autre', 'Autre'), ]

from django.utils.text import slugify

class Saint(models.Model):
    name = models.CharField(max_length=200)
    feast_date = models.DateField()
    biography = models.TextField()
    image = models.ImageField(upload_to='saints/')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='autre')
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Saint.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

class Comment(models.Model):
    saint = models.ForeignKey('Saint', on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} on {self.saint.name}"