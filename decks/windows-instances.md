# Multiple Windows client instances

Windows client **1.6.8** can run several instances on the same PC. Use MATRIC Desktop **2.9.38 or later** for discovery when the ordinary reply port is occupied. Existing Android, iOS and macOS clients need no changes.

## Identify an instance

The first instance keeps the existing installation's client ID and PC name. Additional instances append the lowest available number to both strings:

| Slot | Client name | Client ID |
| --- | --- | --- |
| 0 | `SOMEPCNAME` | Existing base ID |
| 1 | `SOMEPCNAME-1` | Base ID followed by `-1` |
| 2 | `SOMEPCNAME-2` | Base ID followed by `-2` |

Treat every client ID as an opaque, case-sensitive string. A suffixed ID is not a GUID. Closing slot 1 and opening another instance reuses slot 1, its name and its ID. Other running instances keep their numbers. Each slot must be authorized on each server once; that authorization remains valid when the slot is reused.

Call `GETCONNECTEDCLIENTS` and select the intended entry's exact `clientId`. Pass it to commands such as `SETDECK` or `SETACTIVEPAGE`; omitting it broadcasts to connected clients. See the [UDP API reference](../udp/reference.md). Slot numbers identify available launch slots, so a saved ID does not permanently identify a particular deck or monitor.

## Preferences and limitations

Only slot 0 saves preferences and the last server, deck and page. Additional instances start from those saved preferences and keep their own changes in memory until they close. Their Settings caption says **this instance only**. If slot 0 closes, surviving instances retain their roles; a later launch can reuse slot 0 and save preferences. Rating reminders belong to slot 0. Diagnostic log operations are coordinated between instances.

Browser storage and the downloaded-file cache remain shared. Clearing the cache affects that shared cache. Use the visible **Exit Full Screen** button when Escape is assigned to another full-screen window. Disconnecting a client can release held keyboard or mouse inputs on the server; finish held controls before closing an instance.

## Device discovery request

Device discovery is separate from the UDP Integration API. A device sends UTF-8 JSON to the server's discovery UDP port, normally **50227**. MATRIC Desktop connects back to the datagram's source IP over TCP and sends its server-information JSON, ending the reply by closing the connection.

```json
{
  "clientName": "SOMEPCNAME-1",
  "version": "1.6",
  "versionCode": "168",
  "clientId": "example-base-id-1",
  "matricVersion": 3,
  "replyPort": 55321
}
```

The optional `replyPort` is an integer from **1 to 65535**. Missing or null means **50229**, retaining existing clients' behavior. Invalid explicit values are rejected. The selected port is retained while the user approves an unfamiliar client; it is not saved with the authorization.

The Windows client first tries to listen on 50229. If occupied, it asks Windows for another available port, keeps that listener open and advertises the assigned port. The selected port is independent of the client slot number. Permit incoming TCP connections to the client application through the firewall; a rule restricted to 50229 cannot receive alternate-port replies.

An older server always replies to 50229. It remains usable by an updated client listening there, but cannot discover a client listening on an alternate port. An omitted reply-port field continues to work with updated servers. The discovery extension adds no fields or acknowledgements to Integration API commands.

The [Python discovery example](../examples/discovery/discover.py) binds before sending, includes the actual TCP port, and waits for user approval. Run it with a stable client ID and an explicit destination to test a server without changing a real client's identity:

```sh
python examples/discovery/discover.py --server 127.0.0.1 --client-id example-device-1 --name Example-1 --reply-port 0
```
