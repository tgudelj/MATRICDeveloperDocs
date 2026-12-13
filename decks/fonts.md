# Custom font names

Full-name font handling starts with MATRIC Desktop **2.9.32**. A custom font's
specific full name identifies the face in the editor, saved deck and client.
For example, regular and bold faces in the same family can appear as separate
choices such as `Arial` and `Arial Bold`.

## Set up and select a font

Copy a `.ttf` or `.otf` file into `Documents/MATRIC/fonts` on the MATRIC Desktop
PC. Select its full font name in the control's **Font type** dropdown, then save
the deck. The name comes from the font's embedded OpenType full-name record
(name ID 4), rather than its filename or family name. An English Windows name
is preferred when available, followed by supported Unicode or Macintosh names.
Files without a readable supported full name are omitted from the list.

MATRIC serves custom font files to connected clients. Installing the font in
Windows or on the client is not required. Custom font files are separate from
deck packages: recipients need the corresponding files in their own MATRIC
Desktop font folder. Check the font's license before sharing it.

## Reference a font from a deck

Set a control's `Config.FontFace` to the selected full name:

```json
{
  "Config": {
    "FontFace": "Arial Bold"
  }
}
```

MATRIC registers that same name in CSS and connects it to the font file. Keep
the exact name, including spaces and punctuation. The special values `text`
(default Roboto text) and `icon` (Material Design Icons) are unchanged.

For tools that inspect a running server, `GET /api/resources/fonts` returns
the custom font catalog on its configured HTTP port. From 2.9.32, `name` is the
full font name; `fileName` remains the source filename:

```json
[
  { "name": "Arial", "fileName": "arial.ttf" },
  { "name": "Arial Bold", "fileName": "arialbd.ttf" }
]
```

Use `name` as `FontFace`; use `fileName` only to identify the font file.

## Active text and icon sizes

MATRIC Desktop **2.9.39** supports separate default and active font sizes
for buttons, sliders, rotary controls, rotary encoders, multi-position switches,
touchpads and XY controls. In **Text**, clear **Same as default** to enter an
**Active font size**. Selecting **Same as default** again makes active sizing
follow the default dynamically. Format Painter also copies this setting.

Deck generators can use the following configuration:

```json
{
  "Config": {
    "FontFace": "text",
    "TextSize": 20,
    "TextSizeActive": 32
  }
}
```

`TextSizeActive` is an optional integer using the same units as `TextSize`:
percent of the control's shorter side. The editor offers 0–100. An omitted or
`null` active size follows `TextSize`; explicit `0` hides the text or icon in
the active state. This applies to default/custom fonts, Material Design Icons,
and the label used to display a slider or rotary value. Custom label CSS can
override the font size.

The active condition matches active text color. Buttons, rotary center buttons,
rotary encoders and multi-position switches use their pressed label state;
sliders, touchpads and XY controls use their interaction state. A button held
active by a toggle, variable binding or
[`SETCONTROLSSTATE`](../udp/reference.md#control-state) uses its active size too.
Changing only a switch's selected position does not change its pressed state.

Color pickers, screen mirrors and the Stream Deck plugin title overlay do not
use `TextSizeActive`. Plugin title parameters retain their existing sizing.
Older renderers ignore the active size and use `TextSize`; an older server may
discard the new field when saving. Use the updated MATRIC Desktop renderer to
edit and retain active sizes. Existing decks need no conversion.

## Label padding

Starting with MATRIC Desktop **2.9.40**, `Config.Padding` is a percentage of the
control's shorter side, applied equally to all four edges. The **Padding** field
offers 0–50; zero removes the inset. Default and active labels share this value.
It uses the same reference length as font size, so resizing a control without
changing its aspect ratio preserves the relative label position and size.

For example, with 75-pixel grid cells and padding `20`, a 1×1 button has 15 pixels
of padding on each edge. A 2×2 button has 30 pixels, and a 2×1 button has 15 pixels.
Editor zoom and the client's displayed grid size scale these distances too.
Custom label CSS can override padding; fixed-pixel overrides retain their own
layout behavior. Applet CSS and Stream Deck plugin title parameters keep their
existing layout rules.

Before 2.9.40, padding was a percentage of one grid cell. Saved values are retained
without conversion. Controls whose shorter side is one cell look the same;
controls larger in both dimensions now have proportionally larger insets. To
retain an older control's inset at its current size, divide its padding by its
shorter dimension in cells: for a 2×2 control, change `20` to `10`.

The UDP [`padding` property](../udp/reference.md#button-properties) uses these same
units in the updated renderer. Its numeric-string format, 0–50 clamp, invalid-value
handling and null/omitted behavior are unchanged. Older renderers continue using
grid-cell-relative padding.

## Older decks and servers

Desktop versions before 2.9.32 used family names. There is no automatic
conversion or family-name alias in 2.9.32. If an existing deck's stored name
differs from the font's full name, select the font again for each affected
control and save the deck. For example, a file previously selected as
`Viper DED` can have the full name `F-16C Viper DED Square Dot`.

When a referenced name is unavailable, the client can show a fallback font.
Deck generators should use the names provided by their target server and
reselect affected fonts when moving decks between the old and new naming
schemes. Files with identical full names still share one dropdown choice;
the full name does not distinguish duplicate copies or versions of a face.
