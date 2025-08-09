from ..settings import *
from ..conf.const import *

PRINT_TITLE_LINE = '-------------------------------------------------'
PRINT_PROJECT_VERSION = str('"' + PROJECT_NAME + '" ' + PROJECT_YEARS)
PRINT_CORE_VERSION = str(CORE + '   Ver.: ' + CORE_VERSION)
PRINT_DJANGO_VERSION = str('Django' + '            Ver.: ' + DJANGO_VERSION)
PRINT_DevelopmentServer = 'DevelopmentServer: http://127.0.0.1:8000'
PRINT_BetaServer = 'BetaServer: ----------------------------'
PRINT_Server = 'Server: --------------------------------'

class MainConstPRINT:
    def PRINT(self, **kwargs):
        self.context = kwargs
        self.context = print('\n','\n',
                             '\n', PRINT_TITLE_LINE,
                             '\n', PRINT_PROJECT_VERSION,
                             '\n', PRINT_CORE_VERSION,
                             '\n', PRINT_DJANGO_VERSION,
                             '\n', PRINT_TITLE_LINE,
                             '\n','\n',
                            )
        return self.context
