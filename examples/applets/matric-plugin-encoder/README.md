# Plugin touch strip and rotary source

This is the self-contained built-in MATRIC applet for one plugin encoder channel. The display, taps, rotary and center button share a single saved plugin action.

Use a Desktop/client build that includes the combined encoder integration. Keep `AppletId: matric-plugin-encoder`; changing the ID disables the built-in routing. The original 2.9.19 installer may not include this integration.

Version **1.13** adds **Dial background image** under **Applet parameters**. Choose a scale or a panel for the fixed layer behind the knob. The image is centered and fitted to the dial without stretching. Leave the field empty to keep the original appearance. If you use **Fill dial with knob image**, give the knob transparent areas so you can see the scale.

MATRIC 2.9.45 includes this version. To try the layered artwork, copy the default deck and open **Stream Deck emulation**. To update the applet separately on MATRIC 2.9.44, open the [updated applet](../matric-plugin-encoder.mapl) on the server, choose **Reload applet and refresh catalog** in the editor and reload the client. Existing controls keep their saved values.

Version **1.12** removed the extra cyan outline around the dial and center button. Keyboard focus brightens the selected part. Touch, mouse and wheel input clear the highlight. Borders in your artwork remain visible.

Version **1.11** put both vibration durations above their switches so the labels stay clear in the MATRIC 2.9.44 properties panel.

Since version **1.10**, **Vibrate on encoder tick** and **Vibrate on center button press** are on by default on supported devices. Each pulse defaults to 40 ms. You can turn either switch off or set **Tick vibration (ms)** and **Center press vibration (ms)** independently from 10 to 100 ms.

Under **Applet parameters**, enable **Fill dial with knob image** to crop both knob pictures to the full circle without moving the touch targets. This option is off by default.

Version **1.7** introduced smoother display updates by keeping the previous display visible while new background and overlay images load.

Version **1.6** introduced **Ticks per rotation**, defaulting to 6 (one tick every 60 degrees) for both new and existing controls. Set a whole number from 1 to 360; fewer ticks reduce pointer sensitivity. Wheel and keyboard steps each send one tick. It also shows the selected plugin and action names in the editor when used with a matching MATRIC Desktop build.

Package-defined custom layouts support up to 32 items, a prepared background image and text fade. Use this with a MATRIC Desktop build that includes the custom-layout loader. Updating this browser applet alone cannot add host features. Existing knob/center artwork and deck parameters are retained when the package is replaced.

- [Importable applet package](../matric-plugin-encoder.mapl)
- [Setup, properties, contracts and compatibility](../../../stream-deck/encoder-applet.md)
- Runtime source: [manifest.json](manifest.json), [applet.html](applet.html), [applet.js](applet.js), [encoder.js](encoder.js)

The package contains those four runtime files at its root. It does not include a plugin binary or external application. Configure an installed encoder-compatible plugin under **Plugin action** in the MATRIC editor. The default knob is drawn with CSS; custom artwork is selected through the applet properties and stored with the deck.

From this documentation repository's root, rebuild the download with `python tools/package-encoder.py`, then run `python tools/check-docs.py`. Keep these runtime files synchronized with the matching MATRIC built-in applet. The README is documentation and is not included in the runtime package.
