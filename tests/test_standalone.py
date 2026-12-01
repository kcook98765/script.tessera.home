"""Source-side boundary checks; Kodi APIs are faked, not executed."""

from importlib import import_module
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch
from xml.etree import ElementTree as ET

from resources.lib.identity import ADDON_ID, BUSY, PREFIX
from resources.lib import renderer, visual_selector

ROOT = Path(__file__).resolve().parents[1]
SKIN = ROOT / 'resources' / 'skins' / 'Default'


class StandaloneBoundaries(TestCase):
    def test_manifest_and_skin_independent_context(self):
        manifest = ET.parse(ROOT / 'addon.xml').getroot()
        self.assertEqual(manifest.get('id'), ADDON_ID)
        self.assertEqual([n.get('addon') for n in manifest.findall('requires/import')], ['xbmc.python'])
        self.assertEqual({n.get('point') for n in manifest.findall('extension')},
                         {'xbmc.python.script', 'kodi.context.item', 'xbmc.addon.metadata'})
        context = manifest.findall("extension[@point='kodi.context.item']/menu/item")
        self.assertEqual([n.findtext('label') for n in context], ['Add to Tessera', 'Add to Tessera Home (standalone)'])
        self.assertNotEqual(context[0].get('library'), context[1].get('library'))
        generic, paired = [n.findtext('visible', '') for n in context]
        self.assertEqual(generic, '!' + paired)
        for term in ('Integer.IsGreater(ListItem.DBID,0)', 'String.IsEmpty(Container.PluginName)',
                     'Window.IsActive(videos)', 'Window.IsActive(music)', 'videodb://', 'musicdb://'):
            self.assertIn(term, paired)

    def test_program_launch_is_explicit(self):
        launch = Mock()
        with patch.dict(sys.modules, {'resources.lib.launcher': SimpleNamespace(launch=launch)}):
            for args in (['auto'], ['add-info', 'actor'], ['arbitrary']):
                with patch.object(sys, 'argv', ['default.py', *args]):
                    runpy.run_path(str(ROOT / 'default.py'), run_name='__main__')
            launch.assert_not_called()
            with patch.object(sys, 'argv', ['default.py']):
                runpy.run_path(str(ROOT / 'default.py'), run_name='__main__')
            launch.assert_called_once_with()

    def test_launch_handoff_and_cleanup(self):
        for current, target, expected in ((10025, 'movies', True), (10000, 'movies', False),
                                          (10025, None, False)):
            with self.subTest(current=current, target=target), TemporaryDirectory() as directory:
                home = Mock()
                home.getProperty.return_value = ''
                kodi = SimpleNamespace(executebuiltin=Mock())
                gui = SimpleNamespace(Window=Mock(return_value=home), WindowXML=object,
                                      getCurrentWindowId=Mock(side_effect=[10025, current]))
                addon = Mock()
                addon.getAddonInfo.side_effect = {'profile': str(Path(directory) / ADDON_ID),
                                                  'path': str(ROOT)}.__getitem__
                addons = SimpleNamespace(Addon=Mock(return_value=addon))
                modules = dict(xbmc=kodi, xbmcgui=gui, xbmcaddon=addons,
                               xbmcvfs=SimpleNamespace(translatePath=lambda path: path))
                with patch.dict(sys.modules, modules):
                    launcher = import_module('resources.lib.launcher')
                    with patch.object(launcher, 'run_window', return_value=target) as run:
                        launcher.launch()
                    self.assertEqual(run.call_args.args[1].path.parent.name, ADDON_ID)
                    addons.Addon.assert_called_once_with(ADDON_ID)
                    home.setProperty.assert_called_once_with(BUSY, 'launcher')
                    home.clearProperty.assert_called_once_with(BUSY)
                    self.assertEqual(kodi.executebuiltin.called, expected)
                    if expected:
                        kodi.executebuiltin.assert_called_once_with(launcher.BY_KEY['movies'].action, True)

    def test_native_context_does_not_trust_addon_rows(self):
        with patch.dict(sys.modules, dict(xbmc=Mock(), xbmcgui=Mock())):
            source = import_module('resources.lib.context_source')
            for url in ('plugin://plugin.video.example/', 'favourites://anything', 'pvr://channel', 'rule.xsp'):
                with self.subTest(url=url), patch.object(source, 'request') as request:
                    with self.assertRaises(source.AddError):
                        source.from_listitem(SimpleNamespace(getPath=lambda: url), 'videodb://movies/titles/', '')
                    request.assert_not_called()
            tag = Mock(getMediaType=Mock(return_value='movie'), getTitle=Mock(return_value='Film'),
                       getYear=Mock(return_value=2000), getDbId=Mock(return_value=14))
            item = Mock(getPath=Mock(return_value='videodb://movies/titles/14'),
                        getVideoInfoTag=Mock(return_value=tag))
            folder = 'videodb://movies/titles/'
            details = {'movieid': 14, 'title': 'Film', 'year': 2000, 'cast': [{'name': 'Verified Actor'}]}
            with (patch.object(source, 'request', return_value={'moviedetails': details}) as request,
                  patch.object(source.content, 'matched_reference', return_value=None)):
                self.assertIn(('Actor · Verified Actor', {'kind': 'actor', 'name': 'Verified Actor'}),
                              source.choices(source.from_listitem(item, folder, '')))
                self.assertEqual(request.call_args.args[0], 'VideoLibrary.GetMovieDetails')
            with patch.object(source, 'request', return_value={'moviedetails': {**details, 'movieid': 15}}):
                with self.assertRaises(source.AddError):
                    source.from_listitem(item, folder, '')

    def test_xml_defaults_and_local_static_textures(self):
        for name, control in [('Canvas', str(renderer.EDIT)), ('Picker', '510')]:
            xml = ET.parse(SKIN / '1080i' / f'ScriptTesseraHome{name}.xml')
            self.assertEqual(xml.findtext('defaultcontrol'), control)
            self.assertIsNotNone(xml.find(f".//control[@id='{control}']"))
            self.assertFalse(xml.findall('.//include'))
            for node in xml.iter():
                if node.tag.startswith('texture') and node.text and not node.text.startswith('$INFO'):
                    self.assertTrue((SKIN / 'media' / node.text).is_file(), node.text)
        self.assertIsNotNone(ET.parse(SKIN / '1080i' / 'ScriptTesseraHomeCanvas.xml').find(
            f".//control[@id='{renderer.EXIT}']"))

    def test_preview_properties_do_not_use_companion_marker(self):
        entries = visual_selector._items([visual_selector.Row('Position', preview=visual_selector.Preview(
            cells=('FF010203',) * 9))], Mock())
        item = entries[0]
        keys = {call.args[0] for call in item.setProperty.call_args_list}
        self.assertTrue(all(key.startswith(PREFIX + 'Preview.') for key in keys))
        self.assertIn(PREFIX + 'Preview.Cell10', keys)
        self.assertNotIn(PREFIX + 'Preview.Cell3', keys)

    def test_mosaic_copy_target_never_uses_companion_path(self):
        from resources.lib import migration

        self.assertEqual(migration.ADDON_ID, ADDON_ID)
        self.assertEqual(migration._LEGACY, 'script.mosaic.layout')
