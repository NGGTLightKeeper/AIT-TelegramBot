# Copyright NGGT.LightKeeper. All Rights Reserved.

from django.apps import AppConfig
# Application configuration for the dashboard


class TelegramBotWebConfig(AppConfig):
    """Configuration of the web interface app."""
    
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'telegram_bot_web'
