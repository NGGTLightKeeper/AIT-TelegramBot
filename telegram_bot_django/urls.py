# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.contrib import admin
from django.urls import path, include
# URL configuration for the Django project

# Routes for the admin site and dashboard
urlpatterns = [
    path('', include('telegram_bot_web.urls')),

    path('admin/', admin.site.urls),
]
