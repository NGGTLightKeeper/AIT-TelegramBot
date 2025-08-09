import time
import threading
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


# PRINT SERVER DATA
def print_server_data():
    time.sleep(1.0)

    from settings.server.console import MainConstPRINT
    MainConstPRINT().PRINT()
threading.Thread(target=print_server_data).start()


urlpatterns = [
]
