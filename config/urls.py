"""Root URL configuration for DevToolsHub backend."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('django-admin/', admin.site.urls),

    # API routes
    path('api/auth/', include('apps.users.urls')),
    path('api/tools/', include('apps.tools.urls')),
    path('api/blog/', include('apps.blog.urls')),
    path('api/affiliates/', include('apps.affiliates.urls')),
    path('api/analytics/', include('apps.analytics.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
