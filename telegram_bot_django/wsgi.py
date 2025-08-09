# Copyright NGGT.LightKeeper. All Rights Reserved.

import os
from django.core.wsgi import get_wsgi_application
# WSGI entry point for deployment

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'telegram_bot_django.settings')
application = get_wsgi_application()
# The resulting 'application' is used by WSGI servers
