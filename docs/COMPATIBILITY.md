# Kodi compatibility

Tessera Home targets Kodi 21.3 Omega. The table describes native checks on a managed Linux runtime with the offline sample library. Kodi's active skin provides native windows, modal dialogs and fonts. Tessera Home supplies its own canvas and tile artwork.

| Skin | Standalone canvas | Native library and return | Add to Tessera | Automatic startup | Alternative Home |
| --- | --- | --- | --- | --- | --- |
| Estuary, bundled with Kodi 21.3 | Verified from Program add-ons, including Favourites launch, repeated exit, restart, disablement and uninstall | Movies and Back to the same canvas verified. Synthetic movie playback and Stop returned to the same canvas. | Movie verified, including destination, appearance and save | Excluded | Excluded |
| Confluence 5.0.9 | Launch, directional focus and repeated exit verified | Confluence first-use help was observed. The managed runtime exited during the subsequent capture attempt, so library handoff remains unqualified. | Untested | Excluded | Excluded |
| Aeon Nox: SiLVO, Arctic Horizon 2, Arctic Fuse 2, Arctic: Zephyr – Reloaded, Aura and Rapier | Untested | Untested | Untested | Excluded | Excluded |

Skin font sets can change the size and hierarchy of the text in Tessera Home. Physical remotes, Android TV, Windows and other Kodi generations are outside this tested matrix.

## Library actions

The context extension depends on Kodi providing the selected item's database identity, a native library container and supported metadata. The native menu can be opened with the remote's context key or the skin's usual command.

| Media | Selection path | Native qualification |
| --- | --- | --- |
| Movie | **Add to Tessera** from a native video library row | Verified in Estuary |
| TV show, season and individual episode | The same action from eligible native library rows | Static route checks |
| Artist, album and song | The same action from eligible native music library rows | Static route checks |
| Actor | Choose a verified cast member from an eligible video, or select an actor in the canvas | Static route checks |
| Movie set and music video | Context action on eligible native video library rows | Static route checks |
| Favourite | Choose it from **Edit Home → Tile → Add content tile**, or create a page from eligible favourites | Static source checks |
| Movie smart playlist | Select a compatible local `.xsp` in Tessera Home. Use the native **Playlists** shortcut for ordinary video playlists. | Static source checks |
| Plug-in row | Use the in-canvas picker for configured video add-on shortcuts | Static source checks |

Use **Add to Tessera Home (standalone)** when the paired Tessera skin exposes both context actions. Each add-on keeps its own layout. The original Tessera skin and layout companion remain separate installable projects.
