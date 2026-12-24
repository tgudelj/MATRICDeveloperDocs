# Plugin touch strip and rotary source

This is the self-contained built-in MATRIC applet for one plugin encoder channel. The display, taps, rotary and center button share a single saved plugin action.

Use a Desktop/client build that includes the combined encoder integration. Keep `AppletId: matric-plugin-encoder`; changing the ID disables the built-in routing. The original 2.9.19 installer may not include this integration.

Version **1.7** keeps the previous display visible while new background and overlay images load. Replace the applet on the server and reload the client to use this update.

Version **1.6** introduced **Ticks per rotation**, defaulting to 6 (one tick every 60 degrees) for both new and existing controls. Set a whole number from 1 to 360; fewer ticks reduce pointer sensitivity. Wheel and keyboard steps each send one tick. It also shows the selected plugin and action names in the editor when used with a matching MATRIC Desktop build.

Package-defined custom layouts support up to 32 items, a prepared background image and text fade. Use this with a MATRIC Desktop build that includes the custom-layout loader. Updating this browser applet alone cannot add host features. Existing knob/center artwork and deck parameters are retained when the package is replaced.

- [Importable applet package](../matric-plugin-encoder.mapl)
- [Setup, properties, contracts and compatibility](../../../stream-deck/encoder-applet.md)
- Runtime source: [manifest.json](manifest.json), [applet.html](applet.html), [applet.js](applet.js), [encoder.js](encoder.js)

The package contains those four runtime files at its root. It does not include a plugin binary or external application. Configure an installed encoder-compatible plugin under **Plugin action** in the MATRIC editor. The default knob is drawn with CSS; custom artwork is selected through the applet properties and stored with the deck.

From this documentation repository's root, rebuild the download with `python tools/package-encoder.py`, then run `python tools/check-docs.py`. Keep these runtime files synchronized with the matching MATRIC built-in applet. The README is documentation and is not included in the runtime package.
