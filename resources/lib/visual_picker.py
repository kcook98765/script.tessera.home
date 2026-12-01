"""A self-contained preview picker. Kodi owns the list navigation and modal Back."""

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
        self.clearList()
        self.addItems(self.entries)
        self.setCurrentListPosition(max(0, self.preselect))

    def onClick(self, controlId):
        if controlId == LIST:
            self.selection = self.getCurrentListPosition()
            self.close()

    def onAction(self, action):
        if action.getId() in (xbmcgui.ACTION_PREVIOUS_MENU, xbmcgui.ACTION_NAV_BACK):
            self.close()


def show(title, entries, selected):
    root = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('path'))
    window = PreviewPicker(XML, root, 'Default', '1080i')
    window.entries, window.preselect, window.selection = entries, selected, -1
    window.setProperty(PREFIX + 'PickerTitle', title)
    window.doModal()
    return window.selection
