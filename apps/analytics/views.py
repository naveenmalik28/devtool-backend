"""apps/analytics views — summary stats for admin dashboard."""
from datetime import timedelta
from django.utils import timezone
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions

from .models import PageView
from apps.tools.models import Tool
from apps.blog.models import Post


class PageViewCreateView(APIView):
    """POST /api/analytics/pageview/ — record a page view."""
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        path = request.data.get('path', '')
        if path:
            PageView.objects.create(
                path=path,
                ip_address=request.META.get('REMOTE_ADDR', '0.0.0.0'),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                referrer=request.META.get('HTTP_REFERER', ''),
            )
        return Response({'status': 'ok'})


class DashboardStatsView(APIView):
    """GET /api/analytics/dashboard/ — overview stats for admin dashboard."""
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        now = timezone.now()
        last_30 = now - timedelta(days=30)
        last_7 = now - timedelta(days=7)

        # Daily views for last 7 days
        daily_views = (
            PageView.objects
            .filter(viewed_at__gte=last_7)
            .extra(select={'day': "DATE(viewed_at)"})
            .values('day')
            .annotate(count=Count('id'))
            .order_by('day')
        )

        top_tools = Tool.objects.order_by('-usage_count')[:10].values('name', 'slug', 'usage_count')
        top_posts = Post.objects.filter(status='published').order_by('-views')[:10].values('title', 'slug', 'views')

        return Response({
            'total_views_30d': PageView.objects.filter(viewed_at__gte=last_30).count(),
            'total_views_7d': PageView.objects.filter(viewed_at__gte=last_7).count(),
            'total_posts': Post.objects.filter(status='published').count(),
            'total_tools': Tool.objects.filter(is_active=True).count(),
            'daily_views': list(daily_views),
            'top_tools': list(top_tools),
            'top_posts': list(top_posts),
        })
