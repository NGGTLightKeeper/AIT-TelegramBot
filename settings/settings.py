# Copyright NGGT.LightKeeper. All Rights Reserved.

from pathlib import Path
# Settings for the bot and Django project
# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Basic project information
PROJECT_NAME = 'AIT-TelegramBot'
CORE = 'TelegramBotCore'
CORE_VERSION = str('2.1.1')
DJANGO_VERSION = str('5.2')



BOT_TOKEN = ''

# MySQL connection settings
MYSQL_HOST = ''
MYSQL_USER = ''
MYSQL_PASSWORD = ''
MYSQL_DB = ''

PRINT_MESSAGE_DATA = False

# Names for inline keyboard buttons
NAME_BTN_BACK = "🔙 Back"
NAME_BTN_HELP = "⚙️ Help"
NAME_BTN_SUPPORT = "🛠 Support"


# Paths to help and greeting messages
MESS_HELP = "/messages/help.txt"
MESS_GREETING = "/messages/greeting.txt"

# Link to the support chat
URL_SUPPORT = "https://example.com/"
