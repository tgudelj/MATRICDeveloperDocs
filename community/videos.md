# Optional deck videos

In gallery builds with video support, authors can enter one optional YouTube video
ID when submitting a deck. Use only the ID, for example `M7lc1UVf-VE`, without a
watch URL, playlist or parameters. The web gallery's Edit Deck form can replace
or clear it. Video edits follow the normal review process.

The video appears after the screenshots on the deck's details page in the web and
desktop galleries. Selecting its tile opens the fullscreen screenshot viewer at
the video, after the screenshots. Previous/next controls navigate through both
screenshots and video, without autoplay. Moving to a screenshot, closing the
viewer or leaving the deck stops playback. Screenshots remain the deck cover and
normal browsing previews. Open on YouTube is available if embedding is blocked.

For clients using the gallery API, `POST /decks` and owner/admin `PATCH /decks/ID`
accept optional `youtube_video_id`. The server trims surrounding whitespace and
accepts exactly 11 ASCII letters, digits, underscores or hyphens. Invalid values
return 422 with `errors.youtube_video_id`. Send null or an empty string to remove
an existing video; omit the field to preserve it, including on resubmission.
Deck list/detail responses return the ID or null, separately from `screenshotsPath`.
Existing authentication, ownership and moderation rules still apply.

Construct player and watch URLs from the validated ID using fixed YouTube hosts;
do not accept an arbitrary iframe URL. Use the [YouTube embed format](https://developers.google.com/youtube/player_parameters),
disable autoplay and load the player only after selection. YouTube's
[embedding requirements](https://support.google.com/youtube/answer/171780) still
apply, including a valid HTTP referrer. An ID with the correct format may refer
to a deleted, private or non-embeddable video. This field requires matching API
and gallery builds; older clients continue to display screenshots normally.
