"""Source-side boundary checks; Kodi APIs are faked, not executed."""

from contextlib import ExitStack
from importlib import import_module
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch
from xml.etree import ElementTree as ET

from resources.lib.identity import ADDON_ID, HOME_WINDOW
from resources.lib import renderer, visual_selector
from resources.lib.canvasstore import CanvasStore
from resources.lib.editor import Launcher
from resources.lib.lifecycle import STACK_TARGETS, ends_visit, try_lease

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
                kodi = SimpleNamespace(executebuiltin=Mock())
                gui = SimpleNamespace(WindowXML=object, getCurrentWindowId=Mock(side_effect=[10025, current]))
                addon = Mock()
                addon.getAddonInfo.side_effect = {'profile': str(Path(directory) / ADDON_ID),
                                                  'path': str(ROOT)}.__getitem__
                addons = SimpleNamespace(Addon=Mock(return_value=addon))
                modules = dict(xbmc=kodi, xbmcgui=gui, xbmcaddon=addons,
                               xbmcvfs=SimpleNamespace(translatePath=lambda path: path))
                with patch.dict(sys.modules, modules):
                    launcher = import_module('resources.lib.launcher')
                    with (patch.object(launcher, 'run_window', return_value=target) as run,
                          patch.object(launcher, 'environment', return_value=('profile', 'skin')),
                          patch.object(launcher, 'try_lease', return_value=True) as lease,
                          patch.multiple(launcher, **modules)):
                        launcher.launch()
                    self.assertEqual(run.call_args.args[1].path.parent.name, ADDON_ID)
                    addons.Addon.assert_called_once_with(ADDON_ID)
                    self.assertEqual([call.args[-1] for call in lease.call_args_list], ['launch', 'ui'])
                    self.assertEqual(kodi.executebuiltin.called, expected)
                    if expected:
                        kodi.executebuiltin.assert_called_once_with(launcher.BY_KEY['movies'].action, True)

    def test_parked_launch_keeps_lifetime_lease_but_releases_context_lease(self):
        with TemporaryDirectory() as directory, ExitStack() as launch, ExitStack() as foreground:
            temp = Path(directory)
            self.assertTrue(try_lease(launch, temp, 'launch'))
            self.assertTrue(try_lease(foreground, temp, 'ui'))
            with ExitStack() as context:
                self.assertFalse(try_lease(context, temp, 'ui'))
                foreground.close()
                self.assertTrue(try_lease(context, temp, 'ui'))
                self.assertFalse(try_lease(foreground, temp, 'launch'))
                self.assertFalse(try_lease(foreground, temp, 'ui'))
            self.assertTrue(try_lease(foreground, temp, 'ui'))
        with ExitStack() as context:
            self.assertFalse(try_lease(context, Path('relative'), 'ui'))

    def test_visit_scope(self):
        self.assertEqual(STACK_TARGETS, {'movies', 'tvshows', 'music', 'settings'})
        for current in (-1, 9999, HOME_WINDOW, 10001):
            self.assertTrue(ends_visit(current, 10001))
        self.assertFalse(ends_visit(10025, 10001))

    def test_return_reloads_external_edits_and_drops_only_stale_undo(self):
        from dataclasses import replace

        with TemporaryDirectory() as directory:
            ui = Launcher(None, CanvasStore(directory), None, None)
            previous = ui.grid.saved
            ui.grid.history.append(previous)
            ui.reload_after_visit()
            self.assertEqual(list(ui.grid.history), [previous])
            external = CanvasStore(directory)
            book, revision = external.snapshot()
            external.save_if_unchanged(book.update(replace(book.page, name='Edited while away')), revision)
            ui.reload_after_visit()
            self.assertEqual(ui.grid.page.name, 'Edited while away')
            self.assertEqual(ui.key, previous.page.focus)
            self.assertFalse(ui.grid.history)

    def test_pump_obeys_native_return_and_termination(self):
        for outcome in ('back', 'playback', 'home', 'caller', 'profile', 'skin', 'stale', 'abort'):
            with self.subTest(outcome=outcome), TemporaryDirectory() as directory, ExitStack() as ui_lease:
                with patch.dict(sys.modules, dict(xbmc=Mock(), xbmcaddon=Mock(), xbmcvfs=Mock(),
                                                  xbmcgui=SimpleNamespace(WindowXML=object))):
                    launcher = import_module('resources.lib.launcher')
                caller, active = 10001, 13000
                current = caller
                scope = ['profile', 'skin']
                aborted = False
                props = {}
                window = Mock(init_pending=False)
                ui = Mock(done=False, scene=None, target=None, editing=False, grid=Mock(pending=False))

                def show():
                    nonlocal current
                    current = active
                    window.init_pending = True

                def close():
                    nonlocal current
                    current = caller

                def activate():
                    nonlocal current
                    current = 12005 if outcome == 'playback' else 10025

                def handle(event, *_):
                    if event == 'init':
                        ui.scene = Mock(flights=False)
                        window.events.append(('back' if ui.reload_after_visit.called else 'select', None))
                    elif event == 'select':
                        if outcome == 'playback':
                            activate()
                        else:
                            ui.target = 'movies'
                    elif event == 'back':
                        ui.done = True

                def wait(seconds):
                    nonlocal current, aborted
                    self.assertEqual(seconds, 0.25)
                    self.assertIn(current, (10025, 12005))
                    with ExitStack() as context:
                        self.assertTrue(try_lease(context, Path(directory), 'ui'))
                    # Stale input must not become the first action on return.
                    window.events.append(('select', None))
                    if outcome in ('back', 'playback'):
                        show()
                    elif outcome == 'home':
                        current = HOME_WINDOW
                    elif outcome == 'caller':
                        current = caller
                    elif outcome == 'profile':
                        scope[0] = 'other profile'
                    elif outcome == 'skin':
                        scope[1] = 'other skin'
                    elif outcome == 'stale':
                        props.clear()
                    else:
                        aborted = True
                    return aborted

                window.show.side_effect = show
                window.close.side_effect = close
                window.setProperty.side_effect = props.__setitem__
                window.getProperty.side_effect = lambda key: props.get(key, '')
                ui.handle.side_effect = handle
                monitor = Mock(waitForAbort=Mock(side_effect=wait), abortRequested=lambda: aborted)
                xbmc = Mock(Monitor=Mock(return_value=monitor), executebuiltin=Mock(side_effect=lambda *_: activate()),
                            getCondVisibility=lambda _: current == 12005)
                gui = SimpleNamespace(getCurrentWindowId=lambda: current,
                                      Window=lambda id_: window if id_ == active else Mock())
                self.assertTrue(try_lease(ui_lease, Path(directory), 'ui'))
                with patch.multiple(launcher, xbmc=xbmc, xbmcgui=gui, Launcher=Mock(return_value=ui),
                                    TesseraWindow=Mock(return_value=window), environment=lambda: tuple(scope)):
                    self.assertIsNone(launcher.run_window(str(ROOT), CanvasStore(directory), caller,
                                                          tuple(scope), Path(directory), ui_lease))
                returned = outcome in ('back', 'playback')
                self.assertEqual(ui.reload_after_visit.call_count, int(returned))
                self.assertEqual(window.close.call_count, int(returned))
                self.assertEqual(xbmc.executebuiltin.call_count, int(outcome != 'playback'))
                self.assertEqual(window.show.call_count, 1)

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
        xml = ET.parse(SKIN / '1080i' / 'ScriptTesseraHomeCanvas.xml')
        self.assertEqual(xml.findtext('defaultcontrol'), str(renderer.EDIT))
        self.assertIsNotNone(xml.find(f".//control[@id='{renderer.EDIT}']"))
        self.assertIsNotNone(xml.find(f".//control[@id='{renderer.EXIT}']"))
        self.assertFalse(xml.findall('.//include'))
        for node in xml.iter():
            if node.tag.startswith('texture') and node.text and not node.text.startswith('$INFO'):
                self.assertTrue((SKIN / 'media' / node.text).is_file(), node.text)

    def test_visual_picker_uses_kodi_selection_and_preserves_cancellation(self):
        factory, dialog = Mock(), Mock()
        row = visual_selector.Row('Home', '1 free cell', visual_selector.Preview('/sample.png'))
        dialog.select.side_effect = (0, -1)
        self.assertEqual(visual_selector.select(dialog, 'Choose page', [row], list_item=factory), 0)
        factory.assert_called_once_with('Home', '1 free cell', offscreen=True)
        factory.return_value.setArt.assert_called_once_with({'thumb': '/sample.png', 'icon': '/sample.png'})
        dialog.select.assert_called_once_with('Choose page', [factory.return_value], preselect=-1, useDetails=True)
        self.assertIsNone(visual_selector.select(dialog, 'Choose page', [row], list_item=factory))

    def test_mosaic_copy_target_never_uses_companion_path(self):
        from resources.lib import migration

        self.assertEqual(migration.ADDON_ID, ADDON_ID)
        self.assertEqual(migration._LEGACY, 'script.mosaic.layout')
