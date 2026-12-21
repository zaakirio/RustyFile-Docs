---
title: API overview
description: Connect to RustyFile 0.2.0, check health and watch for directory changes.
---

## Requests

Use the same origin as the browser interface, for example `https://files.example.com/api`.
Send JSON with `Content-Type: application/json` unless the endpoint specifies another format.
Encode each URL path segment separately and keep the slashes between folders.
A file called `notes #1.txt` in `docs` becomes `/api/entries/docs/notes%20%231.txt`.

The examples use `base` and `jar` from [signing in with curl](/guides/authentication/#use-curl).
Keep those values for the same shell session.

| Task | Reference |
| --- | --- |
| Set up the first administrator or renew a cookie | [Authentication](/api/auth/) |
| List, edit, search, archive or share files | [Filesystem](/api/filesystem/) |
| Resume a transfer | [Uploads](/api/uploads/) |
| Request thumbnails, byte ranges or HLS | [Media](/api/media/) |
| Handle failed requests | [Errors](/api/errors/) |

## Health

`GET /api/health` requires no session.
A successful database check returns HTTP 200 with this body.

```json
{"status":"ok","db":"connected"}
```

If the database check fails, the response is still HTTP 200 with `{"status":"degraded","db":"unreachable"}`.
Check both fields when monitoring readiness.

## Directory events

Use an authenticated `GET /api/events` for server-sent events.
The connection sends keepalives and directory notifications.

```bash
curl -fsSN -b "$jar" "$base/api/events"
```

When a directory changes, refetch its listing.
An empty path means the root.

```text
data: {"type":"dir_changed","path":"docs"}
```

Events have no replay history.
Refetch the current directory after reconnecting.
See [proxy settings](/deployment/reverse-proxy/) if notifications arrive in batches.
