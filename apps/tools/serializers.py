"""apps/tools serializers."""
from rest_framework import serializers
from .models import ToolCategory, Tool, ToolUsageLog


class ToolCategorySerializer(serializers.ModelSerializer):
    tool_count = serializers.SerializerMethodField()

    class Meta:
        model = ToolCategory
        fields = ['id', 'name', 'slug', 'icon', 'description', 'order', 'tool_count']

    def get_tool_count(self, obj):
        return obj.tools.filter(is_active=True).count()


class ToolListSerializer(serializers.ModelSerializer):
    category = ToolCategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ToolCategory.objects.all(), source='category', write_only=True
    )

    class Meta:
        model = Tool
        fields = [
            'id', 'category', 'category_id', 'name', 'slug',
            'description', 'meta_title', 'meta_desc',
            'is_premium', 'is_active', 'usage_count', 'created_at',
        ]
        read_only_fields = ['usage_count', 'created_at']


class ToolDetailSerializer(ToolListSerializer):
    class Meta(ToolListSerializer.Meta):
        fields = ToolListSerializer.Meta.fields + ['seo_content', 'updated_at']


class ToolUsageLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ToolUsageLog
        fields = ['id', 'tool', 'ip_address', 'used_at']
