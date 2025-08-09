# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.conf import settings
# Views for the web dashboard

from telegram_bot_db.models import (
    ProfileModel,
    MessagesModel,
    AnimatedMessageModel,
    PendingMessagesModel,
)


# Views for the web dashboard
@login_required(login_url="/admin/login/")
def dashboard(request):
    """Render statistics about stored data for staff users."""
    if not request.user.is_staff:
        return redirect("/admin/login/?next=" + request.path)

    context = {
        "project_name": getattr(settings, "PROJECT_NAME", "TelegramBot"),
        "users_count": ProfileModel.objects.count(),
        "messages_count": MessagesModel.objects.count(),
        "pending_count": PendingMessagesModel.objects.count(),
    }
    return render(request, "telegram_bot_web/dashboard.html", context)
