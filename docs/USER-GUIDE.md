# Tessera Home user guide

## Install and open

1. Download the Tessera Home install ZIP from the project's GitHub release. The filename starts with `script.tessera.home-`. Compare its SHA-256 with the checksum attached to the same release.
2. In Kodi, open **Add-ons → Install from zip file** and select the ZIP. Kodi may ask you to enable **Unknown sources**. You can turn it off again after installation.
3. Open **Add-ons → Program add-ons → Tessera Home**. **Add-on information** identifies the standalone version as `script.tessera.home`.

Use the program entry's **Add to favourites** action to launch from Kodi Favourites. A skin that accepts custom commands can use `RunScript(script.tessera.home)` for a user-created menu entry.

## Arrange the canvas

Use the directional buttons to move focus, and press **Left** or **Right** beyond the corresponding edge to switch pages. **Select** opens a tile. Use **Up** from the top row to reach the toolbar.

- **Edit Home** enables tile placement. Select a tile, move it with the arrows, and select again to place it. **Back** cancels the current change.
- **Resize** previews a footprint for the selected tile. Choose a size that fits, then save it on the canvas. To transfer a tile, carry it to the edge and continue onto the next page.
- **Tile** opens the content, action and appearance tools, including add, duplicate and delete. Content and appearance can be edited independently.
- **Canvas** manages pages, backgrounds, presets, page appearance and defaults. A new page can be empty, use a template, or be populated from an eligible Kodi favourite or smart playlist.
- **Undo** reverses the most recent committed edit in the current edit session. **Reduce motion** turns off optional movement effects.

**Back** cancels a preview, leaves edit mode, and exits from normal browsing. The **Exit** button also returns control to the skin that opened Tessera Home.

## Customize appearance

Edit the tile or page and browse the available options. Choose colors, title visibility, foreground images, opacity and placement. You can reuse an appearance on another tile through the copy and paste actions. Page styling provides matching controls for the background and page defaults. Local artwork is imported into the current Tessera Home profile. Installed Kodi image and icon packs are optional.

The option picker shows descriptions and thumbnails where available. For changes staged on the canvas, **Select** saves the composition and **Back** discards it.

## Add media

Open the context menu on an eligible movie, show, season, episode, album, artist or song in a native Kodi library view. Choose **Add to Tessera**, the destination page and a tile appearance. Confirm to save the tile and stay in the library. If the Tessera skin offers its paired action alongside the standalone action, choose **Add to Tessera Home (standalone)**.

From a supported video with cast metadata, the same action may offer a verified actor. For favourites and supported smart playlists, use **Edit Home → Tile → Add content tile** inside Tessera Home. The **Playlists** shortcut opens the native video playlist browser for ordinary lists. Context entries depend on the current native container and the metadata Kodi provides, so some skin widgets or add-on-supplied rows only support selection from within Tessera Home.

## Recover or remove

- If a page or tile uses an unavailable library item, pack or add-on, open **Edit Home** and choose another source or remove the tile. Kodi's library and the rest of the layout remain usable.
- If a native destination stays open, use that window's regular Back or Home action. You can reopen Tessera Home from Program add-ons or Favourites.
- To disable or uninstall, first exit the canvas. In **Add-on information** for `script.tessera.home`, choose **Disable** or **Uninstall**. Kodi also offers control over retaining the add-on's saved settings when uninstalling.
- To back up pages and imported artwork, close Kodi and copy the add-on data directory for `script.tessera.home` inside the appropriate Kodi profile. Restore only into that same profile and identity with Kodi closed. The original Tessera companion uses a separate directory.
