# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.apps import AppConfig
# Django application configuration for the database module


class TelegramBotDbConfig(AppConfig):
    """Application configuration used by Django."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'telegram_bot_db'
