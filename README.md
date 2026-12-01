# Tessera Hub

Your media, your mosaic.

Tessera Hub (`script.tessera.home`) is a standalone full-screen tile canvas for organizing media, artwork and shortcuts while keeping your selected skin. **0.1.10 ALPHA** targets **Kodi 21 Omega**.

Install Tessera Hub on its own. It opens on demand without replacing Kodi Home or starting automatically. Stock Estuary on Kodi 21.3 is the reference environment; see the [compatibility record](docs/COMPATIBILITY.md) for tested workflows and limits. No development tools or AI service are required to use the add-on.

**Kodi Forum:** [Project discussion](https://forum.kodi.tv/showthread.php?tid=390070) for community questions and feedback.
Use [GitHub Issues](https://github.com/kcook98765/script.tessera.home/issues) for reproducible defects.

## Install

Follow the [kcook-lab-repo installation guide](https://github.com/kcook98765/kcook-lab-repo#repository-installation) and choose **Install from repository → kcook-lab-repo → Program add-ons → Tessera Hub** (`script.tessera.home`). Check for version **0.1.10**.

For a manual install, download [`script.tessera.home-0.1.10.zip`](https://github.com/kcook98765/script.tessera.home/releases/download/v0.1.10-alpha/script.tessera.home-0.1.10.zip) and verify its SHA-256 against the checksum on the [0.1.10 ALPHA release page](https://github.com/kcook98765/script.tessera.home/releases/tag/v0.1.10-alpha). See the [user guide](docs/USER-GUIDE.md#install-and-open).

## Open and use the canvas

- Open **Add-ons → Program add-ons → Tessera Hub**. You can also add the program entry to Kodi Favourites. Skins that offer user-configured Program Add-ons shortcuts can open it from their menus. See the [Confluence shortcut instructions](docs/COMPATIBILITY.md#launch-and-return). Automatic startup and alternative Home redirection are outside this ALPHA.
- Use arrows to navigate, Select to open a tile, and Left or Right beyond the last tile to change pages. Press Up from the top row for **Edit Home**. Pick up a tile with Select, move it with the arrows, then Select to place it or Back to cancel. The edit toolbar contains **Resize**, **Tile**, **Canvas**, **Undo** and the motion setting.
- Select an appearance option to stage it on the canvas. Select again to save, or Back to cancel. Back leaves editing before it exits the canvas. **Exit** in the browse toolbar returns to the Kodi window that opened Tessera Hub.
- Movies, TV shows, Music and Settings open Kodi's own windows. Tessera Hub stays underneath while Kodi preserves that history, so native Back can return to the same canvas. The same applies to fullscreen playback reached from the canvas. If Kodi rewrites its history or you go Home, reopen Tessera Hub explicitly. Other destination shortcuts close the canvas before opening the target. Modal choices inside the canvas do not require a relaunch.

See the [user guide](docs/USER-GUIDE.md) for installation, editing and recovery. [Operating modes](docs/MODES.md) · [Kodi compatibility](docs/COMPATIBILITY.md)

## Add content

Open **Movies** from the Tessera Hub canvas. In Kodi’s native Movies library, open an eligible movie’s context menu and choose **Add to Tessera Hub**. The action is available during this live Movies visit. Back returns to the canvas when Kodi preserves its window history. Inside Tessera Hub, use **Edit Home → Tile → Add content tile** to select movies, TV, music, actors and other supported media.

To add a **Kodi favourite**, a **Favourites collection**, or a simple movie **Smart playlist**, use **Edit Home → Tile → Add content tile**. You can also generate a page from supported favourites or a supported smart playlist under **Canvas → Add page**. A favourite or playlist row itself does not prove library identity and is not a context source. The canvas does not infer video, music or actor metadata from plug-in rows. The explicit video add-on shortcut picker is separate and is limited to supported roots or folders.

Layout, backups and imported artwork belong to this add-on in the active Kodi profile. Local filesystem safeguards can make media-file favourites or playlist discovery unavailable on some platforms. Optional installed art packs and Kodi's native library, PVR, weather and other providers remain under Kodi's control.

## Build and provenance

From the source checkout, use Python 3.12:

```sh
python -B -m unittest discover -s tests -t .
python -B tools/package.py --check
python -B tools/package.py
```

The last command creates an install ZIP under `dist/`. [Development guide](docs/DEVELOPMENT.md) · [Licensing and provenance](NOTICE.md)

[Kodi Lab](https://github.com/kcook98765/kodi-lab) and [Kodi Agent Toolkit](https://github.com/kcook98765/kodi-agent-toolkit) supported the Tessera project. [OpenCode](https://opencode.ai/) assisted implementation and [Codex](https://developers.openai.com/codex/) supported independent review and qualification work.
