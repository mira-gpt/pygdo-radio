import unittest
from unittest.mock import patch

from gdo.base.Application import Application
from gdo.base.Render import Mode
from gdo.radio.method.recordings import recordings


class RecordingsTest(unittest.TestCase):
    def setUp(self):
        Application.mode(Mode.render_cli)

    def test_recordings_has_fixed_directory_and_reuses_table(self):
        method = recordings()
        self.assertEqual('gdo/radio/recordings', method.get_path())
        self.assertEqual([], method.gdo_parameters())
        with patch.object(recordings, 'is_forbidden', return_value=False) as forbidden, \
                patch('gdo.table.MethodTable.MethodTable.gdo_execute', return_value='listing'):
            self.assertEqual('listing', method.gdo_execute())
        forbidden.assert_called_once_with('gdo/radio/recordings')

    def test_forbidden_directory_is_not_listed(self):
        method = recordings()
        with patch.object(recordings, 'is_forbidden', return_value=True), \
                patch.object(recordings, 'err', return_value='forbidden'), \
                patch('gdo.table.MethodTable.MethodTable.gdo_execute') as listing:
            self.assertEqual('forbidden', method.gdo_execute())
        listing.assert_not_called()
