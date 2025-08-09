# Copyright NGGT.LightKeeper. All Rights Reserved.

import datetime
# Determine project year range for console output

# PROJECT YEARS
LAUNCH_YEAR = 2025  # Year when the project started
CURRENT_YEAR = datetime.datetime.now().year
if LAUNCH_YEAR == CURRENT_YEAR:
    # Single year project
    years = str(LAUNCH_YEAR)
if LAUNCH_YEAR < CURRENT_YEAR:
    # Range of years from launch to current
    years = str(LAUNCH_YEAR) + '-' + str(CURRENT_YEAR)
PROJECT_YEARS = years
