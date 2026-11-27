# Manage the gallery tag catalog

Administrators can open **Moderation → Tag manager** in the community gallery.
The table includes all tags, including unused tags, and counts distinct decks in
every approval state. Search and sorting apply to the entire catalog, including
rows outside the current table page.

Use the row actions to rename a tag everywhere, delete it from all decks, or merge
it into another existing tag. Options open beside the clicked icon, including
when the page is scrolled. Keyboard activation opens them beside the button;
Escape or the close button dismisses them. The popup shows which tag is removed and which
tag survives. A merge preview reports affected decks, overlap and the final usage
count. Review it before confirming. A deck which already has both tags retains
one destination tag. Deck content, ownership, ratings, downloads, timestamps and
approval status remain unchanged.

Use **Delete unused tags** above the table to remove every tag with no deck
associations, including tags outside the current search. Review the confirmation
and choose **Delete all unused tags**. Tags used by any deck are kept, including
tags added to a deck since the list was loaded. The result reports the actual
number removed and refreshes the catalog. Cleanup does not require downtime.

The existing **Admin** role is required. Ordinary members cannot access these
operations, even on their own decks. This does not change the public
[tag catalog used for sharing suggestions](tags.md).

## Management API

All routes below require the existing gallery bearer token and Admin role. Reads
return `Cache-Control: no-store`. They are intended for moderation tools, not
public sharing screens.

| Method | Route | Result |
| --- | --- | --- |
| GET | `/admin/tags` | `{data:[{id,name,deck_count,revision}]}`; complete catalog without pagination. |
| POST | `/admin/tags/delete-unused` | No body; returns `{deleted_tags:N}` after removing all currently unused tags. |
| PATCH | `/admin/tags/ID` | JSON `{name,expected_revision}`; returns `{data:tag}`. |
| DELETE | `/admin/tags/ID` | JSON `{expected_revision}`; returns `{affected_decks:N}`. |
| GET | `/admin/tags/SOURCE/merge-preview?target_id=DESTINATION` | `{data:preview}` for two existing, distinct tags. |
| POST | `/admin/tags/SOURCE/merge` | JSON `{target_id,preview_token}`; returns `{data:preview}` after applying the merge. |

`revision` and `preview_token` are opaque strings. Use the values returned by the
server. A rename/delete requires the selected tag's current revision, including
for legacy empty or unusual names. New names are trimmed and accept 1–100 Unicode
letters or decimal digits, spaces, underscores and hyphens. The server rejects a
name colliding with another tag under the database's name comparison; use a merge
instead. Sharing fields still use spaces as tag separators, so hyphens or
underscores are preferable for new multiword names entered through those fields.

A merge preview contains `source` and `target` tag records plus
`affected_decks`, `overlap_decks`, `added_decks`, `resulting_decks` and
`preview_token`. Counts use distinct deck IDs. The destination keeps its existing
ID and spelling; the source tag and its old associations are deleted.

```sh
curl --fail --header "Authorization: Bearer $GALLERY_TOKEN" \
  'https://api.matricapp.com/admin/tags/101/merge-preview?target_id=102'
```

Copy the returned token into the confirmation request:

```sh
curl --fail --request POST \
  --header "Authorization: Bearer $GALLERY_TOKEN" \
  --header 'Content-Type: application/json' \
  --data '{"target_id":102,"preview_token":"TOKEN_FROM_THE_PREVIEW"}' \
  'https://api.matricapp.com/admin/tags/101/merge'
```

Anonymous requests return 401, non-admin requests 403, missing tags 404, and invalid
input 422. Changed names, changed merge memberships or concurrent edit conflicts
return 409. Refresh and review again; do not automatically retry a destructive
action with a new preview token. A failed merge rolls back all its changes.

The destination is enforced as one association per deck in the database, including
when ordinary upload or tag-edit requests run concurrently. Production upgrades
must install the accompanying unique-association database migration before
deploying the new API. It removes redundant copies of existing associations;
distinct tags are merged only when an administrator confirms a merge.
