"""apps/analytics admin registration."""
from django.contrib import admin
from .models import PageView


@admin.register(PageView)
class PageViewAdmin(admin.ModelAdmin):
    list_display = ['path', 'ip_address', 'viewed_at']
    list_filter = ['path']
