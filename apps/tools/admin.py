"""apps/tools admin registration."""
from django.contrib import admin
from .models import ToolCategory, Tool, ToolUsageLog


@admin.register(ToolCategory)
class ToolCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_active', 'is_premium', 'usage_count', 'created_at']
    list_filter = ['category', 'is_active', 'is_premium']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(ToolUsageLog)
class ToolUsageLogAdmin(admin.ModelAdmin):
    list_display = ['tool', 'ip_address', 'used_at']
    list_filter = ['tool']
