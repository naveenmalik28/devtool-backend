"""apps/affiliates admin registration."""
from django.contrib import admin
from .models import AffiliateLink, AffiliateClick


@admin.register(AffiliateLink)
class AffiliateLinkAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'short_code', 'commission', 'click_count', 'is_active']
    list_filter = ['is_active', 'company']
    search_fields = ['name', 'company', 'short_code']


@admin.register(AffiliateClick)
class AffiliateClickAdmin(admin.ModelAdmin):
    list_display = ['link', 'ip_address', 'clicked_at']
    list_filter = ['link']
