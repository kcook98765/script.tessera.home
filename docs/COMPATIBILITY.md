# Kodi compatibility

Tessera Home ALPHA 0.1.8 targets **Kodi 21 Omega**. Tests use managed Kodi 21.3 on Linux with a synthetic offline library. Kodi’s active skin provides native windows, modal dialogs and fonts. Tessera Home supplies its own canvas and artwork.

| Skin | Standalone canvas | Native library and return | Add to Tessera | Automatic startup | Alternative Home |
| --- | --- | --- | --- | --- | --- |
| Estuary, bundled with Kodi 21.3 | Clean installation, Program add-ons, Favourites, repeated launch and exit, upgrade from 0.1.7 and two-profile persistence | Native Movies and Back to the canvas | Movie context additions during a live Movies visit | Excluded | Excluded |
| Confluence 5.0.9 | User-configured program shortcut below Home’s Add-ons menu, canvas interaction and Exit | Native Movies, movie playback and Stop, and Back to the same canvas | Context saves remain outside the qualified Confluence scope | Excluded | Excluded |

In Confluence Skin Settings, assign Tessera Home to a **Program Add-ons** shortcut. On Confluence Home, highlight **Add-ons**, press **Down** twice and select its icon. The stock Movies first-use control and the 0.1.8 shortcut, playback and return test ran without the earlier Confluence exit. The original cause remains open. [Confluence investigation](https://github.com/kcook98765/script.tessera.home/issues/6)

The test scope covers these two skins on managed Linux. Other skins, other platforms and physical remotes are outside that scope.

## Library actions

Open Movies from Tessera Home before opening the native context menu. The extension requires a live Movies visit and depends on Kodi providing the selected item's database identity, a native movie library container and supported metadata. Use the remote's context key or your skin’s usual command.

| Media | Selection path | Native qualification |
| --- | --- | --- |
| Movie | **Add to Tessera** during the live Movies visit, or select in the canvas | Estuary |
| TV show, season and individual episode | Select from the canvas | Native context excluded in this ALPHA |
| Artist, album and song | Select from the canvas | Native context excluded in this ALPHA |
| Actor | Choose a verified cast member from an eligible movie or select an actor in the canvas | Static route checks |
| Movie set and music video | Select from the canvas where available | Native context excluded in this ALPHA |
| Favourite | Choose it from **Edit Home → Tile → Add content tile**, or create a page from eligible favourites | Static source checks |
| Movie smart playlist | Select a compatible local `.xsp` in Tessera Home. Use the native **Playlists** shortcut for ordinary video playlists. | Static source checks |
| Plug-in row | Use the in-canvas picker for configured video add-on shortcuts | Static source checks |

The earlier direct-library action failed during Kodi’s context-script initialization on the managed Omega build. Moving the add-on’s UI later would still invoke that initialization first. This ALPHA retains the live Movies guard and the in-canvas alternatives. [Context follow-up](https://github.com/kcook98765/script.tessera.home/issues/9)
