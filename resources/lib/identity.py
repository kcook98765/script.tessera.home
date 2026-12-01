"""Identity shared by the launcher, context writer and migration boundary."""

ADDON_ID = 'script.tessera.home'
HOME_WINDOW = 10000
PREFIX = 'TesseraHome.'


def environment():
    import xbmc
    import xbmcvfs

    return xbmcvfs.translatePath('special://profile/'), xbmc.getSkinDir()
