"""Native context entry: use Kodi's copy of the selected list item."""

from contextlib import ExitStack
from pathlib import Path
import sys

import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

from resources.lib import adding, canvas_content, context_source, visual_selector
from resources.lib.canvasstore import CanvasStore
from resources.lib.identity import ADDON_ID, MOVIES_CONTEXT_VISIBLE, environment
from resources.lib.lifecycle import try_lease

TITLE = 'Add to Tessera Home'


def _choose_subject(dialog, source, item):
    options = context_source.choices(source)
    if len(options) == 1 and options[0][1]['kind'] == source[0]:
        return options[0][1]
    portraits = {person['name']: person.get('thumbnail') for person in source[1].get('cast') or ()
                 if isinstance(person, dict) and isinstance(person.get('name'), str)}
    attached = tuple(item.getArt(role) for role in ('poster', 'thumb', 'fanart'))
    rows = []
    for label, ref in options:
        if ref['kind'] == 'actor':
            preview = visual_selector.Preview.local(portraits.get(ref['name']))
        else:
            preview = visual_selector.Preview.local(*attached) if ref['kind'] == source[0] else visual_selector.Preview()
        rows.append(visual_selector.Row(label, preview=preview))
    index = visual_selector.select(dialog, TITLE + ' · Choose content', rows, list_item=xbmcgui.ListItem)
    return options[index][1] if index is not None else None


def add_context():
    dialog = xbmcgui.Dialog()
    with ExitStack() as foreground:
        if not try_lease(foreground, Path(xbmcvfs.translatePath('special://temp/')), 'ui'):
            dialog.notification(TITLE, 'Finish the current Tessera Home operation first.')
            return
        _add_context(dialog)


def _add_context(dialog):
    try:
        origin = xbmcgui.getCurrentWindowId()
        scope = environment()
        monitor = xbmc.Monitor()
        if not xbmc.getCondVisibility(MOVIES_CONTEXT_VISIBLE):
            raise adding.AddError(context_source.INVALID)
        folder = xbmc.getInfoLabel('Container.FolderPath')
        item = getattr(sys, 'listitem', None)
        source = context_source.from_listitem(item, folder, xbmc.getInfoLabel('Container.PluginName'))
        if source[0] != 'movie':
            raise adding.AddError(context_source.INVALID)
        profile = Path(xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('profile')))
        if not profile.is_absolute():
            raise adding.AddError('Tessera Home needs a local Kodi profile.')

        def visual_choose(title, labels, previews, selected):
            return visual_selector.select_options(dialog, title, labels, previews, selected,
                                                  list_item=xbmcgui.ListItem)

        def interrupted():
            return (monitor.abortRequested() or xbmcgui.getCurrentWindowId() != origin
                    or environment() != scope or not xbmc.getCondVisibility(MOVIES_CONTEXT_VISIBLE))

        saved = adding.run_add(CanvasStore(profile), dialog, interrupted,
                               lambda: _choose_subject(dialog, source, item), canvas_content.page_members,
                               visual_choose=visual_choose, artwork=canvas_content.preview_art)
        if saved:
            dialog.notification('Tessera Home', 'Added to the standalone canvas.')
    except adding.AddError as error:
        dialog.ok(TITLE, str(error))
    except (AttributeError, TypeError, RuntimeError, ValueError, OSError, RecursionError):
        dialog.ok(TITLE, 'Could not verify the selection or save this canvas. Try again from the library.')


if __name__ == '__main__':
    add_context()
