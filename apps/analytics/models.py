"""apps/analytics models — PageView for traffic tracking."""
from django.db import models


class PageView(models.Model):
    path = models.CharField(max_length=500)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField(blank=True)
    referrer = models.URLField(blank=True)
    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.path} @ {self.viewed_at}'

    class Meta:
        ordering = ['-viewed_at']
