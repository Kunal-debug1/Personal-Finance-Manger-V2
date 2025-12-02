# pfms_core/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Public home & dashboard routes
    path('', include('dashboard.urls')),

    # Other app routes
    path('accounts/', include('accounts.urls')),
    path('transactions/', include('transactions.urls')),
    path('bills/', include('bills.urls')),
    path('goals/', include('goals.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
