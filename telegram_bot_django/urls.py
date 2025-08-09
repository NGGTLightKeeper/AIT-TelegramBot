from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('telegram_bot_web.urls')),

    path('admin/', admin.site.urls),
]
