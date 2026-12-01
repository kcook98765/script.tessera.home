# Kodi compatibility

Tessera Home targets Kodi 21.3 Omega. The table describes native checks on a managed Linux runtime with the offline sample library. Kodi's active skin provides native windows, modal dialogs and fonts. Tessera Home supplies its own canvas and tile artwork.

| Skin | Standalone canvas | Native library and return | Add to Tessera | Automatic startup | Alternative Home |
| --- | --- | --- | --- | --- | --- |
| Estuary, bundled with Kodi 21.3 | Verified from Program add-ons, including Favourites launch, repeated exit, restart, disablement and uninstall | Movies and Back to the same canvas verified. Synthetic movie playback and Stop returned to the same canvas. | Movie verified during a live Movies visit from Tessera Home, including destination, appearance and save | Excluded | Excluded |
| Tessera 0.8.7 with its 0.8.7 layout companion | Co-installation with standalone 0.1.7 and launch by ID verified. The canvas opened under both Estuary and Tessera. | Movies and Back to the same canvas verified with Tessera active. | Both native movie labels were observed during the live visit. Saving under the paired skin remains to be tested. | Excluded | Excluded |
| Confluence 5.0.9 | Launch, directional focus and repeated exit verified | Confluence first-use help was observed. The managed runtime exited during the subsequent capture attempt, so library handoff remains unqualified. | Untested | Excluded | Excluded |
| Aeon Nox: SiLVO, Arctic Horizon 2, Arctic Fuse 2, Arctic: Zephyr – Reloaded, Aura and Rapier | Untested | Untested | Untested | Excluded | Excluded |

Skin font sets can change the size and hierarchy of the text in Tessera Home. Physical remotes, Android TV, Windows and other Kodi generations are outside this tested matrix.

## Library actions

Open Movies from Tessera Home before opening the native context menu. The extension requires a live Movies visit and depends on Kodi providing the selected item's database identity, a native movie library container and supported metadata. Use the remote's context key or your skin’s usual command.

| Media | Selection path | Native qualification |
| --- | --- | --- |
| Movie | **Add to Tessera** during the live Movies visit | Verified in Estuary |
| TV show, season and individual episode | Select from the canvas | Native context excluded in this ALPHA |
| Artist, album and song | Select from the canvas | Native context excluded in this ALPHA |
| Actor | Choose a verified cast member from an eligible movie or select an actor in the canvas | Static route checks |
| Movie set and music video | Select from the canvas where available | Native context excluded in this ALPHA |
| Favourite | Choose it from **Edit Home → Tile → Add content tile**, or create a page from eligible favourites | Static source checks |
| Movie smart playlist | Select a compatible local `.xsp` in Tessera Home. Use the native **Playlists** shortcut for ordinary video playlists. | Static source checks |
| Plug-in row | Use the in-canvas picker for configured video add-on shortcuts | Static source checks |

Use **Add to Tessera Home (standalone)** when the paired Tessera skin exposes both context actions. The paired skin’s menu may clip the end of that label. Each add-on keeps its own layout. Both Program entries can read **Tessera Home** when installed together. To identify the standalone entry, check its add-on information for `script.tessera.home` and its distinct icon.

The 0.1.6 prerelease exposed context actions directly from native library windows. Those actions reproduced a Kodi crash on the managed Omega build when selected before the canvas had opened. The 0.1.7 scope is the live Movies visit. [Context investigation](https://github.com/kcook98765/script.tessera.home/issues/7)
