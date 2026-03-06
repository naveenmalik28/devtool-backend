"""apps/tools models — ToolCategory, Tool, ToolUsageLog."""
from django.db import models


class ToolCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, help_text='Emoji or icon class name')
    description = models.TextField()
    order = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Tool Categories'
        ordering = ['order', 'name']


class Tool(models.Model):
    category = models.ForeignKey(ToolCategory, on_delete=models.CASCADE, related_name='tools')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    seo_content = models.TextField(blank=True, help_text='300+ word SEO content shown below tool')
    meta_title = models.CharField(max_length=70)
    meta_desc = models.CharField(max_length=160)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    usage_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-usage_count', 'name']


class ToolUsageLog(models.Model):
    tool = models.ForeignKey(Tool, on_delete=models.CASCADE, related_name='usage_logs')
    ip_address = models.GenericIPAddressField()
    used_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.tool.name} @ {self.used_at}'

    class Meta:
        ordering = ['-used_at']
