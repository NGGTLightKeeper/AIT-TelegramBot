# Copyright NGGT.LightKeeper. All Rights Reserved.

from ..settings import *
from ..conf.const import *
# Helpers for pretty console output when the server starts

PRINT_TITLE_LINE = '-------------------------------------------------'
PRINT_PROJECT_VERSION = str('"' + PROJECT_NAME + '" ' + PROJECT_YEARS)
PRINT_CORE_VERSION = str(CORE + '        Ver.: ' + CORE_VERSION)
PRINT_DJANGO_VERSION = str('Django' + '                 Ver.: ' + DJANGO_VERSION)
PRINT_DevelopmentServer = 'WebServer:             http://127.0.0.1:8000'
PRINT_Copyright = 'Copyright © 2025 NGGT.LightKeeper'

class MainConstPRINT:
    # Display formatted console information
    def PRINT(self, **kwargs):
        self.context = kwargs
        # Print formatted lines with project versions and server URL
        self.context = print('\n',
                             '\n', PRINT_TITLE_LINE,
                             '\n', PRINT_PROJECT_VERSION,
                             '\n', PRINT_CORE_VERSION,
                             '\n', PRINT_DJANGO_VERSION,
                             '\n', PRINT_TITLE_LINE,
                             '\n', PRINT_DevelopmentServer,
                             '\n', PRINT_TITLE_LINE,
                             '\n', PRINT_Copyright,
                             '\n', PRINT_TITLE_LINE,
                             '\n',
                            )
        return self.context
