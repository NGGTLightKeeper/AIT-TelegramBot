# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.db import models
import datetime
# Django models used by the bot


class ProfileModel(models.Model):
    """User profile information."""

    user_id = models.CharField(max_length=255, unique=True, verbose_name='User ID')
    first_name = models.CharField(max_length=255, blank=True)
    username = models.CharField(max_length=255, blank=True)
    language = models.CharField(max_length=10, default='en')
    created_at = models.DateTimeField(default=datetime.datetime.now)
    data = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return self.user_id

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profiles"

class MessagesModel(models.Model):
    """Messages saved by users."""

    user = models.CharField(max_length=255, verbose_name='User')

    mid = models.CharField(max_length=255, db_index=True, verbose_name='Message ID', null=True, blank=True)
    message = models.TextField(verbose_name='Message')
    timestamp = models.DateTimeField(default=datetime.datetime(1970, 1, 1, 5, 0, 0), verbose_name="Time:")

    def __str__(self):
        return self.user

    class Meta:
        verbose_name = "Message"
        verbose_name_plural = "Messages"

class PendingMessagesModel(models.Model):
    """Messages waiting to be animated."""

    lmid = models.CharField(max_length=255, db_index=True, verbose_name='Pending Message ID', null=True, blank=True)
    user_id = models.CharField(max_length=255, verbose_name='User ID', default='')
    chosen_id = models.CharField(max_length=255, verbose_name='Chosen ID')
    inline_message_id = models.CharField(max_length=255, verbose_name='Inline Message ID')
    message = models.CharField(max_length=255, verbose_name='Message')
    timestamp = models.DateTimeField(default=datetime.datetime(1970, 1, 1, 5, 0, 0), verbose_name="Time:")

    def __str__(self):
        return self.lmid


    class Meta:
        verbose_name = "Pending Message"
        verbose_name_plural = "Pending Messages"


class AnimatedMessageModel(models.Model):
    """Predefined animation stored per user."""
    
    profile = models.ForeignKey(ProfileModel, on_delete=models.CASCADE, related_name='animations')
    name = models.CharField(max_length=255, verbose_name='Animation name')
    frames = models.JSONField(verbose_name='Frames JSON')
    timestamp = models.DateTimeField(default=datetime.datetime.now, verbose_name='Time:')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Animated Message"
        verbose_name_plural = "Animated Messages"
