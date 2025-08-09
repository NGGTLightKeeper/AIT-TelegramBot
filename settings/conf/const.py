import datetime

# PROJECT YEARS
LAUNCH_YEAR = 2025
CURRENT_YEAR = datetime.datetime.now().year
if LAUNCH_YEAR == CURRENT_YEAR:
    years = str(LAUNCH_YEAR)
if LAUNCH_YEAR < CURRENT_YEAR:
    years = str(LAUNCH_YEAR) + '-' + str(CURRENT_YEAR)
PROJECT_YEARS = years
