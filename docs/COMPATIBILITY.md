# Kodi compatibility

Tessera Hub 0.1.10 ALPHA (`script.tessera.home`) targets **Kodi 21 Omega**. Kodi’s active skin provides native windows, modal dialogs and fonts. Tessera Hub supplies its own canvas and artwork and does not require Tessera or Tessera Skin Companion.

## Tessera Home 0.1.9 ALPHA test record

These results are for [Tessera Home 0.1.9 ALPHA](https://github.com/kcook98765/script.tessera.home/releases/tag/v0.1.9-alpha) on managed Kodi 21.3 on Linux with a synthetic offline library. Testing focused on stock Estuary, with additional checks on Confluence 5.0.9. The [0.1.9 install ZIP](https://github.com/kcook98765/script.tessera.home/releases/download/v0.1.9-alpha/script.tessera.home-0.1.9.zip) is the historical build.

| Skin | Standalone canvas | Native library and return | Add to Tessera | Automatic startup | Alternative Home |
| --- | --- | --- | --- | --- | --- |
| Estuary, bundled with Kodi 21.3 | Clean installation, Program add-ons, Favourites, repeated launch and exit, upgrade from 0.1.7 and two-profile persistence | Native Movies, TV and Music windows and Back to the same canvas. Movie playback and Stop returned to the canvas. | Movie context additions during a live Movies visit | Excluded | Excluded |
| Confluence 5.0.9 | User-configured program shortcut below Home’s Add-ons menu, canvas interaction and Exit | Native Movies, movie playback and Stop, and Back to the same canvas | Context saves remain outside the qualified Confluence scope | Excluded | Excluded |

## Launch and return

Use **Add-ons → Program add-ons → Tessera Hub** or add the program entry to Kodi Favourites. In Confluence Skin Settings, assign Tessera Hub to a **Program Add-ons** shortcut. On Confluence Home, highlight **Add-ons**, press **Down** twice and select its icon. The stock Movies first-use control and the 0.1.9 shortcut, playback and return test ran without the earlier Confluence exit. The original cause remains open. [Confluence investigation](https://github.com/kcook98765/script.tessera.home/issues/6)

The test scope covers these two skins on managed Linux. The public repository install and layout-preserving upgrade from 0.1.7 were verified on Estuary. [0.1.9 release and native verification](https://github.com/kcook98765/script.tessera.home/issues/11#issuecomment-7304060234) Other skins, other platforms and physical remotes are outside that scope.

## Library actions

Open Movies from Tessera Hub before opening the native context menu. The extension requires a live Movies visit and depends on Kodi providing the selected item's database identity, a native movie library container and supported metadata. Use the remote's context key or your skin’s usual command. The table lists 0.1.10 selection paths alongside the 0.1.9 test record.

| Media | 0.1.10 selection path | 0.1.9 evidence |
| --- | --- | --- |
| Movie | **Add to Tessera Hub** during the live Movies visit, or select in the canvas | Estuary |
| TV show, season and individual episode | Select from the canvas | Individual episode verified in the Estuary canvas. Native context excluded. |
| Artist, album and song | Select from the canvas | Artist verified in the Estuary canvas. Native context excluded. |
| Actor | Select an actor in the canvas | Verified in the Estuary canvas |
| Movie set and music video | Select from the canvas where available | Native context excluded |
| Favourite | Choose a favourite or Favourites collection from **Edit Home → Tile → Add content tile**, or create a page from eligible favourites | Static source checks |
| Movie smart playlist | Select a compatible local `.xsp` in Tessera Hub. Use the native **Playlists** shortcut for ordinary video playlists. | Compatible movie smart playlist verified in the Estuary canvas |
| Plug-in row | Use the in-canvas picker for configured video add-on shortcuts | Static source checks |

The earlier direct-library action failed during Kodi’s context-script initialization on the managed Omega build. Moving the add-on’s UI later would still invoke that initialization first. This ALPHA retains the live Movies guard and the in-canvas alternatives. [Context follow-up](https://github.com/kcook98765/script.tessera.home/issues/9)
