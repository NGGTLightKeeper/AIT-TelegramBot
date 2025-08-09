# Copyright NGGT.LightKeeper. All Rights Reserved.

import time
import threading
from django.urls import path
# URL patterns for the dashboard

from . import views


# Print a banner with version information
def print_server_data():
    time.sleep(1.0)

    from settings.server.console import MainConstPRINT
    MainConstPRINT().PRINT()
# Launch printing in a separate thread so it doesn't block
threading.Thread(target=print_server_data).start()


urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]
