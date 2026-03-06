"""apps/tools URL routing."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ToolCategoryViewSet, ToolViewSet

router = DefaultRouter()
router.register(r'categories', ToolCategoryViewSet, basename='tool-category')
router.register(r'', ToolViewSet, basename='tool')

urlpatterns = [
    path('', include(router.urls)),
]
