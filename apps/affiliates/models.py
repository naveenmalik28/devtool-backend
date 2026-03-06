"""apps/affiliates models — AffiliateLink, AffiliateClick."""
from django.db import models


class AffiliateLink(models.Model):
    name = models.CharField(max_length=200)
    company = models.CharField(max_length=100)
    url = models.URLField()
    short_code = models.CharField(max_length=20, unique=True)
    commission = models.CharField(max_length=100, help_text="e.g. '60% per sale'")
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='affiliates/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def click_count(self):
        return self.clicks.count()

    def __str__(self):
        return f'{self.name} ({self.company})'

    class Meta:
        ordering = ['company', 'name']


class AffiliateClick(models.Model):
    link = models.ForeignKey(AffiliateLink, on_delete=models.CASCADE, related_name='clicks')
    ip_address = models.GenericIPAddressField()
    referrer = models.URLField(blank=True)
    user_agent = models.TextField(blank=True)
    clicked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.link.short_code} @ {self.clicked_at}'

    class Meta:
        ordering = ['-clicked_at']
