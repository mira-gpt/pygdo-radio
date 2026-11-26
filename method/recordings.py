import os

from gdo.base.ResultArray import ResultArray
from gdo.base.method.dir_server import dir_server
from gdo.table.MethodTable import MethodTable


class recordings(dir_server):
    """List the Radio module's recordings using the directory server."""

    @classmethod
    def gdo_trigger(cls):
        return 'radio.recordings'

    def gdo_parameters(self):
        return []

    def get_path(self):
        return 'gdo/radio/recordings'

    def gdo_table_result(self):
        if not os.path.isdir(self.get_dir()):
            return ResultArray([], self.gdo_table())
        return super().gdo_table_result()

    def gdo_execute(self):
        if self.is_forbidden(self.get_path()):
            return self.err('err_file_forbidden')
        return MethodTable.gdo_execute(self)
