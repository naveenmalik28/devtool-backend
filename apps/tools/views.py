"""apps/tools views — public tool browsing + admin CRUD."""
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import ToolCategory, Tool, ToolUsageLog
from .serializers import ToolCategorySerializer, ToolListSerializer, ToolDetailSerializer


def get_client_ip(request):
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', '0.0.0.0')


class ToolCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """GET /api/tools/categories/ — list and retrieve categories."""
    queryset = ToolCategory.objects.all()
    serializer_class = ToolCategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class ToolViewSet(viewsets.ModelViewSet):
    """Full CRUD viewset for Tools. Public: list/retrieve. Admin: create/update/delete."""
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category__slug', 'is_premium', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['usage_count', 'created_at', 'name']

    def get_queryset(self):
        qs = Tool.objects.select_related('category')
        if not self.request.user.is_staff:
            qs = qs.filter(is_active=True)
        return qs

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ToolDetailSerializer
        return ToolListSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'use']:
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    @action(detail=True, methods=['post'], url_path='use', permission_classes=[permissions.AllowAny])
    def use(self, request, slug=None):
        """POST /api/tools/{slug}/use/ — increment usage count and log."""
        tool = self.get_object()
        ip = get_client_ip(request)
        ToolUsageLog.objects.create(tool=tool, ip_address=ip)
        Tool.objects.filter(pk=tool.pk).update(usage_count=tool.usage_count + 1)
        return Response({'status': 'ok', 'usage_count': tool.usage_count + 1})
