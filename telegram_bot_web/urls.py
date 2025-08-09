import time
import threading
from django.urls import path

from . import views


# PRINT SERVER DATA
def print_server_data():
    time.sleep(1.0)

    from settings.server.console import MainConstPRINT
    MainConstPRINT().PRINT()
threading.Thread(target=print_server_data).start()


urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]
