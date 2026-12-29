# Plugin touch strip and rotary

The **Plugin touch strip + rotary** applet represents one encoder channel: a touch display above a rotary, with one plugin action instance and one settings record. Place several containers beside each other for several channels. This follows Stream Deck+'s [dial and touch-strip model](https://docs.elgato.com/streamdeck/sdk/guides/dials/).

Use a MATRIC Desktop/client build that includes this applet. Custom layouts require **applet 1.5 and a MATRIC Desktop build with custom-layout support**; updating only the applet does not add the server-side loader. Earlier 2.9.19 installers may not include these features. Windows native, Node and OpenAction action plugins still have the [ordinary compatibility limits](guide.md#know-the-compatibility-boundary); import success does not certify display or touch behavior.

[Download the applet](../examples/applets/matric-plugin-encoder.mapl) or inspect its [source files](../examples/applets/matric-plugin-encoder). MATRIC 2.9.45 includes rotary applet 1.13 and the three-area encoder applet. Copy the read-only default deck and open its **Stream Deck emulation** page. The rotary example uses a fixed background, a full-size rotating knob and separate pictures for the released and pressed center button. Both examples have their own **Plugin action** ready to configure, with no plugin preselected. Install the plugins you want to use separately.

## Configure one channel

1. Import the plugin through MATRIC's plugin manager.
2. Add a **Custom applet container** and select **Plugin touch strip + rotary**.
3. Under **Events and actions > Plugin action**, add **Stream Deck plugin container**, then choose an encoder-compatible action. Configure it once. The editor permits one plugin action in this event.
4. Adjust the applet properties, save the deck and load it on a connected client. Live feedback is rendered on the client; the editor provides the layout preview.

In the editor, a configured applet displays **Plugin name : Plugin action**. An unconfigured applet displays **Choose a plugin action in the editor.** Live client feedback continues to use the plugin's display. Missing plugin packages fall back to their saved identifiers.

### Display with three touch areas

Choose **Plugin display + touch encoder** for a display without a rotary knob. Its three equal, invisible areas have no borders or touch highlights and cover the fitted display: touch the left third for one counter-clockwise tick (`-1`), hold the middle third to press the encoder, and touch the right third for one clockwise tick (`1`). Releasing or cancelling the middle touch releases the encoder. Holding an outer area does not repeat ticks. These areas emulate encoder input; they do not send `touchTap` or long-press touch events. Plugin actions that require display taps should use the rotary applet instead.

Both applets use the same encoder-compatible action selection and one settings record per control. The three-area applet keeps the logical 200 × 100 display proportions and centers it within the container; any unused margins do not accept input. The middle supports Space/Enter and the outer buttons support keyboard activation. It has no rotary artwork or sensitivity properties.

Use **MATRIC Desktop 2.9.42 or later** for three-area encoder routing and the configured editor labels; installing the applets alone on an older host does not enable those features. The rotary applet's sensitivity setting works with applet 1.6 alone. [Download the three-area applet](../examples/applets/matric-plugin-encoder-touch.mapl) or inspect its [source](../examples/applets/matric-plugin-encoder-touch). Its ID is `matric-plugin-encoder-touch`; the retired `matric-plugin-touch-strip` remains unsupported and is not migrated.

The applet sends rotation, center-button and touch input to this same saved occurrence. Separate applets or ordinary rotary event bindings create separate instances. They do not automatically share settings or plugin-local state. A plugin can refresh several instances from shared external state, such as Windows volume, but the protocol does not guarantee that synchronization.

The former touch-only applet is no longer distributed or given encoder routing. Existing controls are not migrated. Replace them manually if needed; the combined applet retains the ID `matric-plugin-encoder`.

## Applet properties and deck resources

| Parameter | Type | Default | Meaning |
| --- | --- | --- | --- |
| `TicksPerRotation` | `number` | `6` | Rotation ticks per full pointer turn; whole numbers 1–360 (fractional values are rounded). Fewer ticks reduce sensitivity. Missing or invalid values use 6. Requires applet 1.6 |
| `DialBackgroundImage` | `image` | None | **Dial background image** stays fixed behind the built-in or custom knob. Requires rotary applet 1.13 |
| `KnobImage` | `image` | None | Idle artwork; the built-in knob is used when absent or unavailable |
| `KnobImageActive` | `image` | None | Artwork while dragging, holding the center, or briefly after a wheel/keyboard step; falls back to the idle artwork |
| `FillDial` | `bool` | `false` | **Fill dial with knob image** enlarges the idle and active images to cover the full circular dial. Requires rotary applet 1.8 |
| `KnobSize` | `number` | `50` | Knob size as a percentage of applet width; range 10–100 |
| `CenterButtonImage` | `image` | None | Independent, non-rotating center-button artwork |
| `CenterButtonImageActive` | `image` | None | Artwork while the center button is held; falls back to its idle image |
| `CenterButtonSize` | `number` | `36` | Center-button diameter as a percentage of the knob diameter; range 10–90 |
| `KnobGap` | `number` | `4` | Minimum separation from the strip as a percentage of applet width; range 0–100 |
| `VibrateOnTick` | `bool` | `true` | **Vibrate on encoder tick** requests a pulse for each rotation step. Requires rotary applet 1.8 |
| `TickVibrationMs` | `number` | `40` | **Tick vibration (ms)** sets the duration of a tick pulse, from 10 to 100 ms. Requires rotary applet 1.9 |
| `VibrateOnPress` | `bool` | `true` | **Vibrate on center button press** requests one pulse when the button goes down. Requires rotary applet 1.8 |
| `PressVibrationMs` | `number` | `40` | **Center press vibration (ms)** sets the duration of a press pulse, from 10 to 100 ms. Requires rotary applet 1.9 |

By default the applet leaves room for the corners of a rotating picture. With **Fill dial with knob image** on, the picture keeps its proportions and the dial crops it to a circle. Use a square image with the pointer inside the circle and trim transparent margins for the largest visible knob. The built-in knob, center button, strip and touch targets stay the same. In a short container the entire group scales down to fit.

For a fixed scale, choose **Dial background image** under **Applet parameters**. The applet centers the entire picture in the square dial area and preserves its proportions. It stays still while the knob turns and has no effect on the touch targets or strip display. With **Fill dial with knob image** on, use transparent areas in both knob pictures to keep the markings visible. Clearing the background or choosing an unavailable file leaves the knob on its original backdrop.

Try the [sample dial scale](../examples/stream-deck/dial-scale.svg) with **Fill dial with knob image** off and **Ticks per rotation** set to 6. The pointer moves one large mark per tick. The marks show relative rotation. Read the actual value from the plugin display.

Both vibration switches work independently. Dragging, wheel and arrow-key steps can trigger tick feedback. A pointer press or Space/Enter can trigger center feedback once per press. Holding, releasing and tapping the strip produce no extra pulses. The applet requests vibration locally through the [browser Vibration API](https://www.w3.org/TR/vibration/). Device support, browser restrictions and user settings can suppress vibration. Input messages stay the same even if a request is blocked.

Starting with rotary applet 1.10, both switches default to on. New controls and controls without saved vibration settings use a 40 ms pulse for each tick and center press. Saved switches and durations take precedence, including an explicit `false`. Missing or invalid durations use 40 ms. The applet rounds numeric values to whole milliseconds and limits them to 10–100 ms. Changing a duration leaves its switch unchanged.

The center's hit area follows its configured size. Its image changes only while the center is pressed, independently of outer-knob rotation or wheel input. The maximum size leaves an outer ring available for dragging. Unavailable pressed artwork falls back to the idle artwork; existing applets without these parameters retain the default center size and appearance.

Rotary applet 1.12 removed the extra cyan focus ring around the dial and center button. Keyboard focus brightens the selected part. Touch, mouse and wheel input clear the keyboard highlight. A rim drawn into a custom image is still visible.

An in-place saved-deck update retries previously failed artwork loads without changing decks or reloading the applet document. Resource revision changes also resend resolved image URLs to retained applets. Successfully loaded images remain cached.

The editor's image picker stores a flat deck filename in `Config.AdditionalResources`, keyed by the parameter name. `AppletParams` holds the numeric values and boolean switches. On `PARAMSUPDATE`, MATRIC merges the resource entries into the parameter object as resolved, revision-aware deck URLs. This example enables a full dial and feedback only on center presses.

```json
{
  "messageId": "PARAMSUPDATE",
  "payload": {
    "KnobSize": 50,
    "KnobGap": 4,
    "FillDial": true,
    "VibrateOnTick": false,
    "TickVibrationMs": 40,
    "VibrateOnPress": true,
    "PressVibrationMs": 40,
    "DialBackgroundImage": "http://matric-host:39728/decks/deck-id/dial-scale.svg?v=revision",
    "KnobImage": "http://matric-host:39728/decks/deck-id/knob.svg?v=revision",
    "KnobImageActive": "http://matric-host:39728/decks/deck-id/knob-active.svg?v=revision"
  }
}
```

These URLs are examples, not connection settings. Preserve resource keys and let MATRIC resolve filenames; do not save a server URL in place of a deck resource. Save, page/control copying, Save As and `.deck` export/import retain the images and remap colliding filenames. Applet files and plugin binaries are not embedded in a deck export; share/install those separately.

## Input contract

The manifest exposes one event, `input`, allowing `ActionStreamDeckContainer`. Its `Data` is one of:

```json
{"type":"dialRotate","ticks":1,"pressed":false}
```

```json
{"type":"dialDown"}
```

```json
{"type":"dialUp"}
```

```json
{"type":"touchTap","tapPos":[123,45],"hold":false}
```

Rotation is relative: `ticks` is exactly `1` or `-1`; `pressed` reports the applet's center-button state. Drag the outer knob, scroll the mouse wheel, or focus the knob and use the arrow keys. The center supports pointer input and Space/Enter. Repeated down/up notifications do not create duplicate transitions for the same source.

With **Ticks per rotation** set to 6, each 60° of pointer rotation sends one tick. Existing controls without the property also use 6. Mouse-wheel events and arrow-key steps each send one tick; the property changes the pointer angle per tick and the knob's visual step, not the plugin's configured adjustment amount. Set the plugin's own step separately when needed.

Touch coordinates are integers in the logical 200 × 100 display, with `0 <= x < 200` and `0 <= y < 100`. A short touch is sent on release. Holding for 500 ms sends `hold: true` once, without a second tap on release. Moving more than eight logical pixels, leaving the touch region or cancelling the pointer cancels a pending touch. The applet does not implement swipe navigation.

MATRIC emits the corresponding plugin `dialRotate`, `dialDown`, `dialUp` or `touchTap` event with the same action context, device position, current settings and resources. Elgato/OpenAction actions use wire controller `Encoder`; legacy Stream Dock actions declaring `Knob` retain `Knob` on the wire. Plugin reactions to tapping and holding remain plugin-specific; MATRIC does not convert a tap into a dial press.

Pointer cancellation, focus/page hiding, disabled interaction, view replacement, disconnect and context teardown release held input through the normal MATRIC lifecycle. Resume restores the latest display without replaying gestures. Multiple clients loading the same saved deck share its action instances; avoid simultaneous holds on the same action.

## Display feedback

Supported built-in layouts are `$X1`, `$A0`, `$A1`, `$B1`, `$B2` and `$C1`, selected initially from the action's `Encoder.layout` when present. The default is `$X1` for Encoder and `$A0` for legacy Knob. Each logical section is 200 × 100. This example selects an indicator layout and updates it:

```javascript
send({ event: 'setFeedbackLayout', context, payload: { layout: '$B1' } });
send({ event: 'setFeedback', context, payload: {
  title: 'Volume', value: '73%', indicator: { value: 73, bar_fill_c: '#00c8ce' }
} });
// Omitted items keep their previous values.
send({ event: 'setFeedback', context, payload: { value: '74%', indicator: 74 } });
```

Complete images can be supplied to the `$A0` layout's `full-canvas` pixmap. Legacy Knob `setImage` updates that full-surface image. In legacy Knob `$A0` mode, only the complete image is rendered: MATRIC does not add a title or inner canvas over text already drawn by the plugin. Separate `setTitle` updates do not overlay that image. Encoder `setImage` retains its software-icon semantics and is not used as a touch-surface image. `setTitle` still updates titles in standard Encoder layouts; ordinary keypad titles are unaffected. Hardware-only and combined targets are accepted for Knob images; software-only images do not change the touch surface.

Fixed layout item geometry is retained. Supported feedback includes text and pixmap values, visibility, opacity, stacking order, text size/weight/alignment/color, and indicator values, ranges, colors and subtypes. Text supports `clip`, `ellipsis` and `fade`; fading affects the text rather than erasing the layers beneath it. Unknown item keys are ignored. An unsupported property or invalid value rejects the feedback batch without applying its other changes.

Trigger descriptions, continuous sliders, swipe navigation, special hardware screens and full-device touchbar modes remain outside this applet's scope. Layouts are declarative data; arbitrary drawing commands or executable layout content are not supported. Use static images; animated touch-strip rendering is not guaranteed.

The host decodes and validates package/data images before sending feedback to clients. Existing image limits and self-contained SVG restrictions apply. Image work is asynchronous and coalesced; stale work cannot overwrite a replacement layout or action context. The shared 64 MiB prepared-image cache and 8 MiB/8,192-entry image-work bounds also apply to touch feedback.

### Custom layouts

Elgato and OpenAction actions use the same custom-layout path. OpenAction documents `setFeedback` and `setFeedbackLayout` and refers to the [Elgato layout format](https://docs.elgato.com/streamdeck/sdk/references/layouts/); MATRIC does not require a separate OpenAction layout format. Legacy Stream Dock `Knob` actions using complete `setImage` frames retain their existing behavior.

Place a layout JSON file inside the plugin's `.sdPlugin` directory. All layout and image paths are relative to that directory, including images referenced by a layout in a subfolder. Paths must stay within the package; linked files and traversal are rejected. MATRIC reads the managed plugin copy, so stop and reimport an updated source package before testing changed layout files.

Copy [level.json](../examples/stream-deck/layouts/level.json) and [background.svg](../examples/stream-deck/layouts/background.svg) into your plugin's `layouts` folder. The example uses all four item types and has no external image dependencies. Select it in the action's manifest:

```json
{
  "Controllers": ["Encoder"],
  "Encoder": {
    "layout": "layouts/level.json",
    "background": "layouts/background"
  }
}
```

`Encoder.background` is an optional package image behind the entire layout; its filename extension is omitted in the manifest. It does not replace the user's knob or center-button artwork. A layout can also be selected at runtime, and its items updated by key:

```javascript
send({ event: 'setFeedbackLayout', context,
  payload: { layout: 'layouts/level.json' } });
send({ event: 'setFeedback', context, payload: {
  title: 'Level', value: '73%', meter: 73, balance: 50
} });
// Other items and the meter value remain unchanged.
send({ event: 'setFeedback', context, payload: { value: '74%' } });
```

The JSON has a nonempty `id` and an `items` array. Its optional `controller` must be `Encoder`. Each item has a unique `key`, a `type` of `text`, `pixmap`, `bar` or `gbar`, and a fixed `rect: [x, y, width, height]`. Rectangles must have positive dimensions and fit the 200 × 100 section. Overlap requires different `zOrder` values; changing a layer at runtime must still satisfy this rule. Keys, types and rectangles cannot be changed through feedback.

Items start with the values supplied by the file. Omitted text is empty, with centered alignment and clipped overflow; indicator defaults include range 0–100, subtype 4, a two-pixel white border and a dark-gray background. Omitted visibility, opacity and layer default to `true`, `1` and `0`. A `title` text item with an empty initial value uses the action's first state title, or its name when that title is absent. An `icon` pixmap without a declared value uses the first state image or action icon; an explicit empty image stays clear. `setTitle` can update the `title` item. These fallbacks do not reproduce all of the Stream Deck application's title/icon editing controls.

Pixmap values accept package-relative paths, image data URLs and raw, self-contained SVG strings. Every form passes the same host image validation and preparation before publication; clients receive prepared image data rather than package filesystem paths. Scripts and external SVG dependencies remain prohibited. See the [shared image limits](guide.md#windows-openaction-plugins).

| Limit | Accepted values |
| --- | --- |
| Layout path / file | Package-relative `.json` path, at most 256 characters; file at most 256 KiB; JSON depth at most 16; duplicate JSON properties rejected |
| Layout identity / items | Nonempty `id` of at most 256 characters; at most 32 items; unique, nonblank keys of at most 128 characters without control characters |
| Feedback | At most 32 item keys in one batch; omitted items retain their values |
| Text / font | At most 4,096 characters; integer size 1–200; integer weight 100–1000 |
| Visibility / layering | Boolean `enabled`; opacity 0–1; `zOrder` 0–700, with no overlap at the same layer |
| Indicators | Numeric values and range endpoints within −1,000,000…1,000,000, with maximum greater than minimum; integer subtype 0–4; integer border width and bar height 0–100 |
| Images / colors | Image source at most 800,000 characters, plus shared image/cache limits; color strings at most 256 characters, using supported CSS colors or color-stop gradients |

A valid layout switch replaces the old items with the selected layout's defaults; it does not carry feedback values between layouts. An invalid runtime replacement leaves the previous display active and records a diagnostic. An invalid initial layout shows a display error while keeping compatible dial input available. Pending images from a previous layout cannot overwrite its replacement, even when both layouts use the same item key.

Layouts and feedback are runtime state. Recovery snapshots retain the current scene, including its background. A backend restart creates new contexts using the manifest layout; plugins can restore another layout from their saved settings. Layouts, images and plugin binaries remain package resources and are not added to a MATRIC deck export.

Starting with rotary applet 1.7 and [three-area applet 1.1](../examples/applets/matric-plugin-encoder-touch.mapl), both applets keep the last display visible while the next update's background and visible images load. They draw the new display together, skipping any image that fails to load. A newer update supersedes pending artwork. An explicit clear still clears the display. If a plugin sends separate updates, each can appear independently.

If you use MATRIC 2.9.44 with its bundled rotary applet 1.7, open [rotary applet 1.13](../examples/applets/matric-plugin-encoder.mapl) on the MATRIC Server PC, choose **Reload applet and refresh catalog** in the editor and reload the client. MATRIC 2.9.45 includes this update. Both durations appear above the vibration switches so their labels have room on narrow panels. Saved artwork, switches and durations stay in place. New controls use the original fit and default to 6 ticks per rotation.

### Built-in host message

With **MATRIC Desktop 2.9.43 or later** and a refreshed client, both encoder applets render their own display without a second parent image or title layer. Titles inside supported layouts remain part of the applet scene; full-frame legacy Knob images retain their existing title suppression. Knob artwork, encoder press/release, rotary gestures and touch areas remain functional. This is a shared renderer update and does not require newer applet packages.

Both built-in encoder applets receive `TOUCHSTRIPUPDATE` from their actual parent. Its payload is `{display, enabled, editor, actionLabel}`. `editor` selects the static editor label and `actionLabel` is the selected plugin/action display text or null. A valid display has `version: 1`, `width: 200`, `height: 100`, the selected `layout`, and at most 32 `items` with keys, types, rectangles and values. An optional `background` contains a prepared image data URL. An initial layout failure can instead supply `message` and an empty item array. `display: null` clears feedback. This is a reserved built-in channel, not a general permission for arbitrary applets to host plugin encoders. Only the two documented built-in encoder IDs receive this routing. See the source for the renderer; ordinary applets should use the [general applet messages](../applets/reference.md#messages-from-matric).

### Logical device metadata

The default host device is named **MATRIC**, uses the SDK's Stream Deck+ type `7`, and advertises a 6 × 6 key grid with four encoder positions per bank. Larger saved decks receive additional logical banks rather than truncating their actions. The editor preview is separate. Each combined applet occupies one encoder position; input and feedback use its action context. Do not persist coordinates or runtime context IDs as durable identities.

## Volume Controller example and validation

Volume Controller **1.4.260325** was checked using an isolated copy of the unchanged Windows package. Choose **System Volume Controller** for master volume. MATRIC now uses the package's English names instead of its Chinese manifest defaults. The plugin's **Show title** option changes its own presentation: enabled settings produced a device name and icon; disabling it produced a volume percentage, or an `X` when muted. MATRIC displays the plugin's output and does not invent a percentage. In these checks, images were 128 × 128; they are fitted without stretching into the logical strip section.

Newly selecting **Output Device Volume Control** copies its declared `Settings`, including `deviceType: 1`; **Input Device Volume Control** declares `deviceType: 0`. Native checks confirmed playback and capture devices respectively in the settings data used by their dropdowns. Existing saved settings are preserved. If an older selection lists microphones for the output action, choose another action and then select the output action again before configuring it; this resets that occurrence to the package defaults.

This plugin version's Output Device Volume Control inspector supplies an Adjust Step slider without a numerical readout; the readout markup is commented out in the supplied page. The older System Volume Controller action has separate numeric inputs. MATRIC does not rewrite these third-party inspector pages.

With **Dynamic** artwork, Output Device Volume Control can draw both the current volume and configured adjustment step into its complete image. An isolated capture with the same saved settings produced `48% - 6%`; changing only the step from −6 to −9 produced `48% - 9%` without changing Windows volume. The plugin-supplied PNG and MATRIC-prepared PNG were byte-identical, and the client scene contained only that image. The step in this mode is plugin artwork, not a MATRIC text overlay; removing it would change the plugin's presentation.

The adjustment step is signed. Native checks confirmed that clockwise input (`ticks: 1`) decreases volume with a −6 step and increases it with +6; counterclockwise input (`ticks: -1`) decreases volume with +6. Use a positive Adjust Step for the usual clockwise-increases behavior. These checks restored the endpoint's original volume and mute and did not edit the user's saved action.

Master-volume rotation, center mute, generated images and refresh of another independent instance were checked. Original Windows volume/mute values were restored. Tap/hold wire routing was checked with a controlled backend; a native Volume Controller touch response is not certified. Different device selections or plugin versions can behave differently.

Browser checks cover actual pointer dragging, held rotation, wheel/keyboard input, tap/hold, disabled input, resizing, custom artwork and narrow/wide/tall layouts. Current native checks cover shared settings/context identity, restart recovery, stale work, retired controls without migration, image persistence and the default deck's Save As/export/reimport workflow. These checks do not certify every mobile client or every encoder plugin.
