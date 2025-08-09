# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.contrib import admin
# Register database models with the Django admin site
from .models import (
    MessagesModel,
    PendingMessagesModel,
    ProfileModel,
    AnimatedMessageModel,
)

# Attach models to the admin interface
admin.site.register(MessagesModel)
admin.site.register(PendingMessagesModel)
admin.site.register(ProfileModel)
admin.site.register(AnimatedMessageModel)
