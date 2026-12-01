# Kodi compatibility

Tessera Home ALPHA 0.1.8 targets **Kodi 21 Omega only**. This is metadata and documentation preparation with no application behavior changes. **No native 0.1.8 PASS is claimed; independent Codex native evidence is pending.** The table preserves earlier native checks on a managed Kodi 21.3 Linux runtime with the offline sample library, not fresh 0.1.8 results. Kodi's active skin provides native windows, modal dialogs and fonts. Tessera Home supplies its own canvas and tile artwork.

| Skin | Standalone canvas | Native library and return | Add to Tessera | Automatic startup | Alternative Home |
| --- | --- | --- | --- | --- | --- |
| Estuary, bundled with Kodi 21.3 | Verified from Program add-ons, including Favourites launch, repeated exit, restart, disablement and uninstall | Movies and Back to the same canvas verified. Synthetic movie playback and Stop returned to the same canvas. | Movie verified during a live Movies visit from Tessera Home, including destination, appearance and save | Excluded | Excluded |
| Tessera 0.8.7 with its 0.8.7 layout companion (historical check, not an installation recommendation) | Standalone 0.1.7 launch by ID verified. The canvas opened under both Estuary and Tessera. | Movies and Back to the same canvas verified with Tessera active. | Both native movie labels were observed during the live visit. Saving under the paired skin remains to be tested. | Excluded | Excluded |
| Confluence 5.0.9 | Launch, directional focus and repeated exit verified | Confluence first-use help was observed. The managed runtime exited during the subsequent capture attempt, so library handoff remains unqualified. | Untested | Excluded | Excluded |
| Aeon Nox: SiLVO, Arctic Horizon 2, Arctic Fuse 2, Arctic: Zephyr – Reloaded, Aura and Rapier | Untested | Untested | Untested | Excluded | Excluded |

Skin font sets can change the size and hierarchy of the text in Tessera Home. Optional compatible-skin custom launch commands need separate qualification; the historical checks above do not establish them. Physical remotes, Android TV, Windows, other Kodi generations and other profile configurations are outside this tested matrix. Automatic startup and alternative Home remain excluded.

## Library actions

Open Movies from Tessera Home before opening the native context menu. The extension requires a live Movies visit and depends on Kodi providing the selected item's database identity, a native movie library container and supported metadata. Use the remote's context key or your skin’s usual command.

| Media | Selection path | Native qualification |
| --- | --- | --- |
| Movie | **Add to Tessera** during the live Movies visit; in-canvas selection is an alternative | Verified in Estuary for 0.1.7, not requalified for 0.1.8 |
| TV show, season and individual episode | Select from the canvas | Native context excluded in this ALPHA |
| Artist, album and song | Select from the canvas | Native context excluded in this ALPHA |
| Actor | Choose a verified cast member from an eligible movie or select an actor in the canvas | Static route checks |
| Movie set and music video | Select from the canvas where available | Native context excluded in this ALPHA |
| Favourite | Choose it from **Edit Home → Tile → Add content tile**, or create a page from eligible favourites | Static source checks |
| Movie smart playlist | Select a compatible local `.xsp` in Tessera Home. Use the native **Playlists** shortcut for ordinary video playlists. | Static source checks |
| Plug-in row | Use the in-canvas picker for configured video add-on shortcuts | Static source checks |

Open the standalone canvas from **Program add-ons** or its Kodi **Favourites** entry. The earlier Estuary checks included both launch routes; they do not establish additional skin or profile coverage.

The 0.1.6 prerelease exposed context actions directly from native library windows. Those actions reproduced a Kodi crash on the managed Omega build when selected before the canvas had opened. The bounded audit found no add-on source correction for the crash in Kodi's native context invocation before Python. The 0.1.7 guard restricts the action to the live Movies visit; 0.1.8 retains that guard and the in-canvas selectors unchanged, rather than claiming a native crash fix. [Context investigation](https://github.com/kcook98765/script.tessera.home/issues/7)
