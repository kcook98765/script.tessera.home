# Operating modes

## Standalone

Launch **Tessera Hub** from **Program add-ons**, Kodi Favourites, or a compatible skin’s configured Program Add-ons shortcut. [Launch and return](COMPATIBILITY.md#launch-and-return) The full-screen canvas has an explicit **Exit** button. **Back** cancels the active edit, leaves editing, or exits from browsing.

Certain native destinations can use Kodi's normal history to return to the same Tessera Hub canvas. Skin navigation, an explicit Home action and some destinations can replace that history. In those cases launch Tessera Hub again to resume the canvas.

## Automatic startup

The separate startup prototype is excluded from this ALPHA. Kodi Omega can invoke the same service entry point during startup, add-on enablement and reinstall. The prototype tested a default-off, bounded readiness policy with simulated startup proof. A reliable native invocation boundary and profile or skin transition behavior remain unqualified. This ALPHA therefore has no startup service or setting.

## Alternative Home

Kodi Omega's Python Monitor offers settings, screensaver, library and announcement callbacks along with shutdown checks. Its WindowXML events belong to the add-on's own window. The reviewed public interfaces provide no global window activation callback suitable for intercepting Back to another skin's Home. An active-window polling experiment could reopen over intentional Home use and other activity, so Tessera Hub ships without a Home interception service. [Kodi Omega Monitor API](https://github.com/xbmc/xbmc/blob/a3a448d26b8d560a65655dab2cd122994dc4e146/xbmc/interfaces/legacy/Monitor.h)
