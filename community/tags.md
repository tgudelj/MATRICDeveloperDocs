# Community gallery tag catalog

For administrator-only rename, delete and duplicate-safe merge operations, see
[the tag manager](tag-management.md). The public catalog below remains unchanged.

Use the public HTTPS endpoint to suggest existing tags when someone shares a deck:

```sh
curl --fail https://api.matricapp.com/tags
```

`GET /tags` needs no sign-in, token or request parameters. A successful response is
HTTP 200 with a JSON array, with no `data` wrapper or pagination. It contains all
existing tags, including tags without deck associations, ordered by name and then
ID. An empty catalog returns `[]`.

```json
[
  {
    "id": 12,
    "name": "DCS",
    "created_at": "2026-01-02T03:04:05.000000Z",
    "updated_at": "2026-01-02T03:04:05.000000Z"
  },
  {
    "id": 4,
    "name": "F-16",
    "created_at": null,
    "updated_at": null
  }
]
```

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | Integer | The tag's gallery ID. |
| `name` | String | The saved spelling of the tag; use this for display and completion. |
| `created_at`, `updated_at` | String or null | Model timestamps, when available. |

Fetch once when your sharing screen opens and match names locally as the user
types. Treat suggestions as optional: use a bounded request timeout, ignore
network/HTTP/JSON failures, and keep ordinary tag entry and submission available.
Do not require a name to appear in the catalog before accepting it. Refresh on
each opening so newly created tags can appear.

In MATRIC 2.9.27 and later, the editor's share screen loads this catalog
in the background with a five-second timeout. Suggestions match the current tag's
prefix without regard to case, exclude tags already entered, and retain the saved
spelling when selected. The editor accepts up to five tags, displayed as Vuetify
chips with a right-hand X to remove each tag. Click a suggestion or use Up/Down
and Tab or Enter; Tab also accepts the first match without using the arrow keys.
Space adds a custom tag; Enter accepts a suggestion or adds a tag without a match.
Pasted tags stop at five, and removing a chip
allows another tag to be added. An unfinished tag is included when sharing.
An empty tag field adds no default tag. A failed
catalog request produces no error or hints and does not stop sharing. Older editors
can continue sharing decks using free-form tags.
