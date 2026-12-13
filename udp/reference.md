# UDP API reference

## Transport and authorization

Send one UTF-8 JSON object per UDP datagram to `127.0.0.1:<Integration API port>`, normally `5300`. Receive using the same bound socket you send from. Server messages end with a newline; JSON parsers accept it as whitespace.

Use `sendto` and `recvfrom` rather than restricting incoming traffic to source port 5300: MATRIC creates separate sending sockets for replies and notifications. UDP provides no delivery, ordering or retry guarantee. Commands have no correlation ID or general success acknowledgement. Keep updates small, tolerate duplicates and use timeouts when waiting for a reply.

| Common field | Meaning |
| --- | --- |
| `command` | Command name below |
| `appName` | Stable, case-sensitive application name shown in MATRIC's authorization UI |
| `appPIN` | PIN string issued by MATRIC when PIN checking is enabled |
| `clientId` | Destination device for client commands; omitted or `null` broadcasts to connected clients |

For a name without a saved authorization, send `CONNECT` without a PIN to begin
pairing, then resend requests with the issued PIN. A name that already has a
saved authorization must supply a valid saved PIN on `CONNECT` and every other
command. Missing, empty or incorrect PINs for a saved name are silently ignored:
they do not run commands, register an endpoint, create another authorization or
open a new PIN popup. If multiple saved PINs exist for the same name, any valid
one can be used. To pair that name again, remove all of its saved authorizations
in **Settings > API integration**, then reconnect.

There is no PIN, CONNECT-success or invalid-PIN reply over UDP. The user approves
new names locally. With PIN checking disabled, commands do not require a PIN.

For notifications, the server retains the first endpoint for a given application name and IP address. Keep a fixed local listening port. If you change it while MATRIC is running, notifications can still go to the old port; restart MATRIC to clear that runtime registration. `GETCONNECTEDCLIENTS` replies directly to the request's source endpoint.

## Commands

All examples below show fields to add to the common envelope.

| Command | Additional fields | Result |
| --- | --- | --- |
| `CONNECT` | None | Starts authorization or registers the endpoint |
| `GETCONNECTEDCLIENTS` | None | Replies with `ClientList` |
| `SETACTIVEPAGE` | `pageId` | Selects a page in the client's loaded deck |
| `SETDECK` | `deckId`, optional `pageId` | Loads a deck and optionally a page |
| `SETBUTTONPROPS` | `buttonId` or `buttonName`, `data` | Changes one matched control's visual properties |
| `SETBUTTONPROPSEX` | `data` array | Changes properties of multiple controls |
| `SETCONTROLSSTATE` | `data` array | Changes control runtime state |
| `SETVARIABLES` | `Variables` array | Adds or updates server variables |
| `SETBUTTONSVISUALSTATE` | `data` array | Legacy button state command; prefer `SETCONTROLSSTATE` |

Use a specific client ID when experimenting. `SETVARIABLES` is server-wide; `clientId` does not scope variables to a device. This command set does not enumerate decks/pages, edit action bindings, or provide a general action-execution command.

Windows client 1.6.8 supports [multiple instances](../decks/windows-instances.md) with deterministic suffixed client IDs. Use the exact ID returned by `GETCONNECTEDCLIENTS`; treat it as an opaque string. Additional instances retain deck/page changes for their current session; only the unsuffixed instance persists selection across restarts. A slot identifies an instance number rather than a permanent deck assignment.

**WPF Windows client development preview:** the client remembers the deck and page actually displayed, including successful `SETDECK` and `SETACTIVEPAGE` changes. Reload restores that selection; startup restores it when reconnect is enabled. With the updated server renderer, this includes empty pages. With the released 2.9.21 renderer, remembered page changes require a page containing at least one control. Other clients retain their platform behavior. This preview adds no UDP fields or success acknowledgement; an invalid request is not proof that a client changed its displayed content.

### Button properties

```json
{
  "command": "SETBUTTONPROPSEX",
  "appName": "Hobby status demo",
  "appPIN": "YOUR_PIN",
  "clientId": "YOUR_CLIENT_ID",
  "data": [
    { "buttonName": "Status", "text": "Ready", "backgroundcolorOff": "#164e3c" },
    { "buttonName": "Warning", "text": "", "imageOff": "" }
  ]
}
```

In `SETBUTTONPROPS`, properties go inside `data`. In `SETBUTTONPROPSEX`, each array entry contains its target and properties together.

| Property | Value |
| --- | --- |
| `text` | Label string |
| `textcolorOff`, `textcolorOn` | Normal and pressed text colors |
| `backgroundcolorOff`, `backgroundcolorOn` | Normal and pressed background colors |
| `imageOff`, `imageOn` | Image references understood by the client, such as deck image filenames |
| `halign` | `left`, `center`, `right` |
| `valign` | `top`, `mid`, `bottom` |
| `padding` | Numeric string; percent of the control's shorter side in Desktop 2.9.40+, clamped to 0–50 |
| `fontSize` | Numeric string as percent of the control's shorter side, or a size name below |

Size names `small`, `medium`, `large`, `xlarge`, `xxlarge`, `xxxlarge` map to 10, 15, 30, 40, 60, 80 percent. Invalid padding is ignored. Omit a property or send `null` to leave it unchanged. Empty strings clear `text`, `imageOff` and `imageOn`.

From Desktop 2.9.40, [label padding](../decks/fonts.md#label-padding) scales with
the control's shorter side. For padding `"20"` and 75-pixel grid cells, a 1×1
button has 15-pixel insets and a 2×2 button has 30-pixel insets. Earlier renderers
use one grid cell as the reference. Existing configured values are retained;
larger controls can therefore need smaller values to retain their previous
insets. No UDP fields or wire formats change.

From MATRIC Desktop 2.9.39, a deck can also configure a separate
[active text size](../decks/fonts.md#active-text-and-icon-sizes). `fontSize`
continues to update the default size. The active size follows it when the deck
uses **Same as default**; an explicitly configured active size stays independent.
These UDP commands add no active-size field. A `SETCONTROLSSTATE` update that
changes a button's `pressed` state also selects its configured active size,
including an explicit zero.

An ID takes precedence over a name when both are supplied. The single-property command updates the first name match; the batch command and state command update all name matches. Prefer unique names or IDs. Names are separate from the visible button text.

### Control state

```json
{
  "command": "SETCONTROLSSTATE",
  "appName": "Hobby status demo",
  "appPIN": "YOUR_PIN",
  "clientId": "YOUR_CLIENT_ID",
  "data": [
    { "controlName": "Status", "state": { "pressed": true } },
    { "controlName": "Level", "state": { "value": 50 } }
  ]
}
```

State is specific to the control type. Buttons accept `pressed` and `toggle` Booleans; sliders accept a numeric `value`. These updates do not simulate user gestures or execute the saved actions. Some controls defer a state update while the user is interacting.

The legacy `SETBUTTONSVISUALSTATE` uses entries such as `{"buttonName":"Status","state":"on"}` or `"off"`.

### Server variables

```json
{
  "command": "SETVARIABLES",
  "appName": "Hobby status demo",
  "appPIN": "YOUR_PIN",
  "Variables": [
    {
      "Name": "hobby_temperature",
      "Value": 23.5,
      "VariableType": "NUMBER",
      "IsPersistent": false,
      "IsUserEditable": false
    }
  ]
}
```

Types are `STRING`, `NUMBER`, `BOOL` and `JSONOBJECT`. Keep the JSON value consistent with its declared type. `Variables` and `variables` are both accepted. The example publishes temporary telemetry; set persistence and editability deliberately if you need another lifetime. Variables are shared across the server, so prefix their names.

## Server messages

The envelope uses **PascalCase** keys. `MessageData` is a JSON-encoded **string**, requiring a second parse.

```json
{
  "MessageType": "ClientList",
  "MessageData": "[{\"clientId\":\"device-1\",\"clientName\":\"My tablet\",\"currentDeckId\":null}]"
}
```

| `MessageType` | Decoded `MessageData` |
| --- | --- |
| `ClientList` | Array of clients with `clientId`, `clientName`, `IP`, `matricVersion`, and `currentDeckId` when available |
| `ControlInteraction` | Client message containing `MessageType`, `ClientInfo` and `MessageData` describing the interaction |
| `VariablesChange` | Object with `ChangedVariables` names and a `Variables` dictionary of variable definitions, each containing `Value` |

`currentDeckId` is device-reported, can be missing or null, and resets on reconnect. It is not proof that a deck has rendered. Request a fresh client list when needed; there is no dedicated client-list subscription command.

A decoded interaction looks like this; extra fields may be present:

```json
{
  "MessageType": "controlevent",
  "ClientInfo": { "clientId": "device-1", "clientName": "My tablet" },
  "MessageData": {
    "DeckId": "deck-id",
    "PageId": "page-id",
    "ControlId": "control-id",
    "ControlName": "Status",
    "EventName": "press",
    "Data": null
  }
}
```

Filter events by client, deck, control and event name before acting. The notifications are not filtered by the `clientId` in your last command.

Large `VariablesChange` notifications can be split into separate envelopes at variable boundaries. Merge dictionary entries rather than assuming one message replaces every server variable. A single oversized value is not further fragmented by MATRIC; avoid large payloads.

## C# examples and SDK

[MATRICIntegrationDemo](https://github.com/tgudelj/MATRICIntegrationDemo) provides runnable raw UDP and SDK examples with their own setup instructions. Use this reference for the message format and that project for the C# application walkthrough.

For an application using MATRIC alongside another data source, explore [DCS-BIOS-MATRIC-Middleware](https://github.com/tgudelj/DCS-BIOS-MATRIC-Middleware), which bridges DCS-BIOS cockpit state and commands.
