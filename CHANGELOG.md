# Changelog

## 0.1.10 ALPHA

- Rename the standalone Kodi 21 Omega canvas to Tessera Hub without changing its add-on ID, layout data or skin independence.
- Keep one **Add to Tessera Hub** action for eligible movies during live Movies visits opened from Hub. Remove the old coexistence-only entry and keep the existing movie guard and save route.
- Refresh the canvas and fanart wordmarks and retire the obsolete bundled gallery.

## 0.1.9 ALPHA

- Use the canonical archive timestamp for installation through kcook-lab-repo on Kodi 21 Omega.

## 0.1.8 ALPHA

- Document standalone installation on Kodi 21 Omega through kcook-lab-repo and the GitHub install ZIP.
- Retain the guarded movie context action during a live Movies visit and in-canvas selection for other supported media.

## 0.1.7 ALPHA

- Limit the native movie context action to the live Movies visit opened from Tessera Home. This avoids the cold native context invocation that crashed the managed Omega build.
- Keep in-canvas selection for other supported media.

## 0.1.6 ALPHA

- Ported Tessera’s full-screen canvas, editing tools, appearance and media tile model from the paired Tessera companion.
- Added a standalone program entry, independent profile storage, native Kodi selectors, and a native library context action.
- Preserved the paired skin and companion and differentiated context destinations when both are available.
