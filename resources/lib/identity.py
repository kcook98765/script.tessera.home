"""Identity shared by the launcher, context writer and migration boundary."""

ADDON_ID = 'script.tessera.home'
HOME_WINDOW = 10000
PREFIX = 'TesseraHome.'
# ALPHA native context safety gate; keep the manifest's common condition in sync.
MOVIES_CONTEXT_PROPERTY = ADDON_ID + '.ContextMoviesReady'
MOVIES_CONTEXT_SCOPE = ('Window.IsActive(videos) + Container.Content(movies) + '
                        'String.StartsWith(Container.FolderPath,videodb://movies/)')
MOVIES_CONTEXT_VISIBLE = (f'String.IsEqual(Window(home).Property({MOVIES_CONTEXT_PROPERTY}),true) + '
                          f'{MOVIES_CONTEXT_SCOPE} + Integer.IsGreater(ListItem.DBID,0) + '
                          'String.IsEmpty(Container.PluginName) + String.IsEqual(ListItem.DBType,movie)')


def environment():
    import xbmc
    import xbmcvfs

    return xbmcvfs.translatePath('special://profile/'), xbmc.getSkinDir()
