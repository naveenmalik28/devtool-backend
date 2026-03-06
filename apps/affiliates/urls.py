"""apps/affiliates URL routing."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AffiliateLinkViewSet, AffiliateRedirectView

router = DefaultRouter()
router.register(r'links', AffiliateLinkViewSet, basename='affiliate-link')

urlpatterns = [
    path('', include(router.urls)),
    path('go/<str:code>/', AffiliateRedirectView.as_view(), name='affiliate-redirect'),
]
