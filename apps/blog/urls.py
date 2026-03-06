"""apps/blog URL routing."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogCategoryViewSet, TagViewSet, PostViewSet

router = DefaultRouter()
router.register(r'categories', BlogCategoryViewSet, basename='blog-category')
router.register(r'tags', TagViewSet, basename='blog-tag')
router.register(r'posts', PostViewSet, basename='blog-post')

urlpatterns = [
    path('', include(router.urls)),
]
