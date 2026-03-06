"""apps/affiliates serializers."""
from rest_framework import serializers
from .models import AffiliateLink, AffiliateClick


class AffiliateLinkSerializer(serializers.ModelSerializer):
    click_count = serializers.ReadOnlyField()

    class Meta:
        model = AffiliateLink
        fields = [
            'id', 'name', 'company', 'short_code', 'commission',
            'description', 'logo', 'is_active', 'click_count', 'created_at',
        ]
        # url is hidden from public; only used internally for redirection
        read_only_fields = ['click_count', 'created_at']


class AffiliateLinkAdminSerializer(AffiliateLinkSerializer):
    """Full serializer including URL, for admin use."""
    class Meta(AffiliateLinkSerializer.Meta):
        fields = AffiliateLinkSerializer.Meta.fields + ['url']


class AffiliateClickSerializer(serializers.ModelSerializer):
    class Meta:
        model = AffiliateClick
        fields = ['id', 'link', 'ip_address', 'referrer', 'clicked_at']
