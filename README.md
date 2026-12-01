# Tessera Home

Your media, your mosaic.

Tessera Home (`script.tessera.home`) is a standalone full-screen tile canvas for organizing media, artwork and shortcuts while keeping your selected skin. **ALPHA 0.1.8** targets **Kodi 21 Omega**. Stock Estuary on Kodi 21.3 is the primary supported environment.

![Tessera Home canvas with movies, TV, music and shortcuts](resources/screenshots/01-home-canvas.png)

## Install

Follow the **kcook-lab-repo** installation instructions. In Kodi, choose **Install from repository → kcook-lab-repo → Program add-ons → Tessera Home**. Check **Add-on information** for version **0.1.8** and add-on ID `script.tessera.home`. [Repository setup](https://github.com/kcook98765/kcook-lab-repo#repository-installation)

For a manual install, use an available install ZIP from [GitHub Releases](https://github.com/kcook98765/script.tessera.home/releases), compare its SHA-256 with the release checksum, then use **Add-ons → Install from zip file**. See the [user guide](docs/USER-GUIDE.md) for details.

## Open and use the canvas

- Open **Add-ons → Program add-ons → Tessera Home**. You can also add the program entry to Kodi Favourites. A compatible skin can launch it through a configured program shortcut or `RunScript(script.tessera.home)`. Automatic startup and alternative Home are excluded from this ALPHA.
- Use arrows to navigate, Select to open a tile, and Left or Right beyond the last tile to change pages. Press Up from the top row for **Edit Home**. Pick up a tile with Select, move it with the arrows, then Select to place it or Back to cancel. The edit toolbar contains **Resize**, **Tile**, **Canvas**, **Undo** and the motion setting.
- Select an appearance option to stage it on the canvas. Select again to save, or Back to cancel. Back leaves editing before it exits the canvas. **Exit** in the browse toolbar returns to the Kodi window that opened Tessera Home.
- Movies, TV shows, Music and Settings open Kodi's own windows. Tessera Home stays underneath while Kodi preserves that history, so native Back can return to the same canvas. The same applies to fullscreen playback reached from the canvas. If Kodi rewrites its history or you go Home, reopen Tessera Home explicitly. Other destination shortcuts retain the close-first handoff. Modal choices inside the canvas do not require a relaunch.

See the [user guide](docs/USER-GUIDE.md) for installation, editing and recovery. [Operating modes](docs/MODES.md) · [Tested compatibility](docs/COMPATIBILITY.md)

## Add content

Open **Movies** from the Tessera Home canvas. In Kodi’s native Movies library, open an eligible movie’s context menu and choose **Add to Tessera**. The action is available during this live Movies visit. Back returns to the canvas when Kodi preserves its window history. Inside Tessera Home, use **Edit Home → Tile → Add content tile** to select movies, TV, music, actors and other supported media.

To add a **Kodi favourite**, a **Favourites collection**, or a simple movie **Smart playlist**, use **Edit Home → Tile → Add content tile**. You can also generate a page from supported favourites or a supported smart playlist under **Canvas → Add page**. A favourite or playlist row itself does not prove library identity and is not a context source. The canvas does not infer video, music or actor metadata from plug-in rows. The explicit video add-on shortcut picker is separate and is limited to supported roots or folders.

Layout, backups and imported artwork belong to this add-on in the active Kodi profile. Local filesystem safeguards can make media-file favourites or playlist discovery unavailable on some platforms. Optional installed art packs and Kodi's native library, PVR, weather and other providers remain under Kodi's control.

## Gallery

![Tessera Home Cinema showcase page with an amber theme](resources/screenshots/02-cinema-showcase.png)

![Add to Tessera in the Estuary Movies context menu](resources/screenshots/03-add-to-tessera.png)

## Build and provenance

From the source checkout, use Python 3.12:

```sh
python -B -m unittest discover -s tests -t .
python -B tools/package.py --check
python -B tools/package.py
```

The last command creates an install ZIP under `dist/`. The gallery uses native Kodi captures with a synthetic offline library. [Development guide](docs/DEVELOPMENT.md) · [Licensing and provenance](NOTICE.md)

[Kodi Lab](https://github.com/kcook98765/kodi-lab) and [Kodi Agent Toolkit](https://github.com/kcook98765/kodi-agent-toolkit) supported the Tessera project. [OpenCode](https://opencode.ai/) assisted implementation and [Codex](https://developers.openai.com/codex/) supported independent review and qualification work.
