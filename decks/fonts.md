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
