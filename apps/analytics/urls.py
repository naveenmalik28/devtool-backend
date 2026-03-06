"""apps/analytics URL routing."""
from django.urls import path
from .views import PageViewCreateView, DashboardStatsView

urlpatterns = [
    path('pageview/', PageViewCreateView.as_view(), name='analytics-pageview'),
    path('dashboard/', DashboardStatsView.as_view(), name='analytics-dashboard'),
]
