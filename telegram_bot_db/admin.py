from django.contrib import admin
from .models import (
    MessagesModel,
    PendingMessagesModel,
    ProfileModel,
    AnimatedMessageModel,
)

admin.site.register(MessagesModel)
admin.site.register(PendingMessagesModel)
admin.site.register(ProfileModel)
admin.site.register(AnimatedMessageModel)
