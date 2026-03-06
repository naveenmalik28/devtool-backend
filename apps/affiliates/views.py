"""apps/affiliates views — public link listing, redirect+tracking, admin stats."""
from django.shortcuts import redirect, get_object_or_404
from rest_framework import viewsets, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action

from .models import AffiliateLink, AffiliateClick
from .serializers import AffiliateLinkSerializer, AffiliateLinkAdminSerializer, AffiliateClickSerializer


def get_client_ip(request):
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', '0.0.0.0')


class AffiliateRedirectView(APIView):
    """GET /api/affiliates/go/{code}/ — log the click then HTTP 302 redirect."""
    permission_classes = [permissions.AllowAny]

    def get(self, request, code):
        link = get_object_or_404(AffiliateLink, short_code=code, is_active=True)
        AffiliateClick.objects.create(
            link=link,
            ip_address=get_client_ip(request),
            referrer=request.META.get('HTTP_REFERER', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
        )
        return redirect(link.url)


class AffiliateLinkViewSet(viewsets.ModelViewSet):
    lookup_field = 'short_code'

    def get_queryset(self):
        if self.request.user.is_staff:
            return AffiliateLink.objects.all()
        return AffiliateLink.objects.filter(is_active=True)

    def get_serializer_class(self):
        if self.request.user.is_staff:
            return AffiliateLinkAdminSerializer
        return AffiliateLinkSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAdminUser])
    def stats(self, request):
        """GET /api/affiliates/links/stats/ — click stats per link."""
        from django.db.models import Count
        data = (
            AffiliateLink.objects
            .annotate(total_clicks=Count('clicks'))
            .values('id', 'name', 'company', 'short_code', 'total_clicks')
            .order_by('-total_clicks')
        )
        return Response(list(data))
