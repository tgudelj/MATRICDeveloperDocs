# Gallery screenshots

Gallery API submissions use multipart fields `ss1` through `ss8` for screenshot
slots. Each uploaded image receives a fresh GUID in its filename, for example
`ss3-0123456789abcdef0123456789abcdef.webp`. Even uploading the same image again
produces a new URL, so cached screenshots cannot mask a replacement.

Always display the URLs returned in a deck's `screenshotsPath` array; do not
construct filenames yourself. The array is ordered by screenshot slot, with WebP
preferred when available. Missing slots are omitted. Existing `ssN.png` and
`ssN.webp` images remain supported until replaced or removed. A client that needs
to identify a slot from a filename must accept both `ssN.ext` and
`ssN-<32 hexadecimal characters>.ext`.

- `POST /decks` creates a submission or updates the signed-in author's existing
  submission with the same title. It replaces the entire screenshot set, removing
  omitted slots, including old WebP images.
- Owner/admin `PUT` or `PATCH /decks/ID` replaces only uploaded slots. Omitted
  slots retain their images and URLs. Send `ssNdelete=1` to remove a slot.
- Existing ownership, authentication and moderation rules apply. Fetch the deck
  resource again after an update to obtain its current screenshot URLs.

The server keeps an original and WebP companion for each upload. Both receive
the same new GUID, and superseded files are removed after successful replacement.
No client cache-clearing step is required when using the returned URLs.
