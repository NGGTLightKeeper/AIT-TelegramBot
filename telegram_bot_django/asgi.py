# Copyright NGGT.LightKeeper. All Rights Reserved.

import os
from django.core.asgi import get_asgi_application
# ASGI entry point for asynchronous servers

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'telegram_bot_django.settings')
application = get_asgi_application()
# The ASGI 'application' is used by async web servers
