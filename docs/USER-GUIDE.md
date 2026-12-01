# Tessera Hub user guide

## Install and open

**Tessera Hub 0.1.10 ALPHA** targets **Kodi 21 Omega**. It runs with your selected skin and does not require Tessera Skin Companion. Automatic startup and alternative Home redirection are outside this ALPHA.

To install through the repository:

1. Follow the [kcook-lab-repo setup instructions](https://github.com/kcook98765/kcook-lab-repo#repository-installation).
2. In Kodi, choose **Install from repository → kcook-lab-repo → Program add-ons → Tessera Hub**. Check the entry for version **0.1.10** and ID `script.tessera.home`.
3. Open **Add-ons → Program add-ons → Tessera Hub**.

For a manual ZIP install, use these steps.

1. Download [`script.tessera.home-0.1.10.zip`](https://github.com/kcook98765/script.tessera.home/releases/download/v0.1.10-alpha/script.tessera.home-0.1.10.zip) and compare its SHA-256 with the checksum on the [0.1.10 ALPHA release](https://github.com/kcook98765/script.tessera.home/releases/tag/v0.1.10-alpha). Use the install ZIP, not a source archive.
2. In Kodi, open **Add-ons → Install from zip file** and select the ZIP. Kodi may ask you to enable **Unknown sources**. You can turn it off again after installation.
3. Open **Tessera Hub** from **Program add-ons**.

Choose **Add to favourites** on the program entry to launch from Kodi Favourites. A compatible skin can use a user-configured Program Add-ons shortcut. [Confluence shortcut instructions](COMPATIBILITY.md#launch-and-return)

**Upgrading from Tessera Home:** Existing Kodi Favourites for `script.tessera.home` still launch Tessera Hub. Kodi may keep the saved **Tessera Home** caption. The 0.8.7 companion also used that caption, but its add-on ID is `script.tessera.layout`.

## Arrange the canvas

Use the directional buttons to move focus, and press **Left** or **Right** beyond the corresponding edge to switch pages. **Select** opens a tile. Use **Up** from the top row to reach the toolbar.

- **Edit Home** enables tile placement. Select a tile, move it with the arrows, and select again to place it. **Back** cancels the current change.
- **Resize** previews a footprint for the selected tile. Choose a size that fits, then save it on the canvas. To transfer a tile, carry it to the edge and continue onto the next page.
- **Tile** opens the content, action and appearance tools, including add, duplicate and delete. Content and appearance can be edited independently.
- **Canvas** manages pages, backgrounds, presets, page appearance and defaults. A new page can be empty, use a template, or be populated from an eligible Kodi favourite or smart playlist.
- **Undo** reverses the most recent committed edit in the current edit session. **Reduce motion** turns off optional movement effects.

**Back** cancels a preview, leaves edit mode, and exits from normal browsing. **Exit** returns to the Kodi window that opened Tessera Hub. From a native library window opened from the canvas, Back can return to that same canvas while Kodi preserves its window history. Reopen Tessera Hub if Home or another action replaces that history.

## Customize appearance

Edit the tile or page and browse the available options. Choose colors, title visibility, foreground images, opacity and placement. You can reuse an appearance on another tile through the copy and paste actions. Page styling provides matching controls for the background and page defaults. Local artwork is imported into the current Tessera Hub profile. Installed Kodi image and icon packs are optional.

The option picker shows descriptions and thumbnails where available. For changes staged on the canvas, **Select** saves the composition and **Back** discards it.

## Add media

From Tessera Hub, select **Movies**. In Kodi’s native movie library, open an eligible movie’s context menu. Choose **Add to Tessera Hub**, the destination page and a tile appearance. Confirm to save and stay in the library. Back returns to the canvas when Kodi preserves its window history.

For movies, TV, music, actors, favourites and supported smart playlists, use **Edit Home → Tile → Add content tile**. The **Playlists** shortcut opens Kodi’s video playlist browser for ordinary lists. The native context action requires an eligible movie library row and a live Movies visit from the canvas. [Compatibility and context limits](COMPATIBILITY.md)

## Recover or remove

- If a page or tile uses an unavailable library item, pack or add-on, open **Edit Home** and choose another source or remove the tile. Kodi's library and the rest of the layout remain usable.
- If a native destination stays open, use that window's regular Back or Home action. You can reopen Tessera Hub from Program add-ons or Favourites.
- To disable or uninstall, first exit the canvas. In **Add-on information** for `script.tessera.home`, choose **Disable** or **Uninstall**. Kodi also offers control over retaining the add-on's saved settings when uninstalling.
- To back up pages and imported artwork, close Kodi and copy the add-on data directory for `script.tessera.home` inside the appropriate Kodi profile. Restore only into that same profile and identity with Kodi closed.
