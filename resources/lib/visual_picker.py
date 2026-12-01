"""A self-contained preview picker. Kodi owns the list navigation and modal Back."""

from typing import cast

import xbmcaddon
import xbmcgui
import xbmcvfs

from .identity import ADDON_ID, PREFIX

XML = 'ScriptTesseraHomePicker.xml'
LIST = 510


class PreviewPicker(xbmcgui.WindowXMLDialog):
    entries: list[str | xbmcgui.ListItem]
    preselect: int
    selection: int

    def onInit(self):
        # A WindowXMLDialog does not initialize the media window's current view.
        rows = cast(xbmcgui.ControlList, self.getControl(LIST))
        rows.reset()
        rows.addItems(self.entries)
        rows.selectItem(max(0, self.preselect))
        self.setFocusId(LIST)

    def onClick(self, controlId):
        if controlId == LIST and self.selection == -1:
            rows = cast(xbmcgui.ControlList, self.getControl(LIST))
            index = rows.getSelectedPosition()
            if 0 <= index < len(self.entries):
                self.selection = index
                self.close()

    def onAction(self, action):
        code = action.getId()
        if code == xbmcgui.ACTION_SELECT_ITEM and self.getFocusId() == LIST:
            self.onClick(LIST)
        elif code in (xbmcgui.ACTION_PREVIOUS_MENU, xbmcgui.ACTION_NAV_BACK):
            self.close()


def show(title, entries, selected):
    root = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('path'))
    window = PreviewPicker(XML, root, 'Default', '1080i')
    window.entries, window.preselect, window.selection = entries, selected, -1
    window.setProperty(PREFIX + 'PickerTitle', title)
    window.doModal()
    return window.selection
