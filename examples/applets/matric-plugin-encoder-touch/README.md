# Plugin display and touch encoder source

This self-contained built-in MATRIC applet displays one plugin encoder channel with three equal, invisible and borderless touch areas. Left sends one counter-clockwise tick, middle holds the encoder down until release, and right sends one clockwise tick. Holding an outer area does not repeat steps. These regions send encoder input rather than display taps or long presses.

Use MATRIC Desktop **2.9.42 or later** and reload your client. Keep `AppletId: matric-plugin-encoder-touch`; other IDs do not receive its built-in routing. Installing this applet alone on an older host does not enable it. Each control owns one saved plugin action and settings record, shared by its display and all three areas.

Version **1.1** keeps the previous display visible while new background and overlay images load. Replace the applet on the server and reload the client to use this update.

- [Importable applet package](../matric-plugin-encoder-touch.mapl)
- [Setup, input contracts and compatibility](../../../stream-deck/encoder-applet.md#display-with-three-touch-areas)
- Runtime source: [manifest.json](manifest.json), [applet.html](applet.html), [applet.js](applet.js), [touch-encoder.js](touch-encoder.js)

The logical 200 × 100 display fits the container without stretching; unused margins do not accept touches. The middle supports Space/Enter and the outer buttons support keyboard activation. A configured editor preview shows the plugin name and action name; live clients display the plugin's feedback. There are no artwork or sensitivity parameters.

From this repository's root, run `python tools/package-encoder.py`, then `python tools/check-docs.py`. Keep the four runtime files synchronized with the matching MATRIC built-in applet. The README is documentation and is not included in the runtime package. Plugin binaries and external applications must be installed separately.
