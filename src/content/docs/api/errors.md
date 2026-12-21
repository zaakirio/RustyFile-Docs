---
title: API errors
description: Interpret HTTP statuses and recover from conflicts, expired credentials and invalid ranges.
---

Check the HTTP status first.
Application errors usually include a JSON message.

```json
{"error":"Invalid username or password"}
```

Framework and proxy errors can use other formats.
Check `Content-Type` before parsing a response.
Use the status and operation to choose a recovery action.

| Status | Action |
| --- | --- |
| `400 Bad Request` | Check paths, query values, metadata and required fields. |
| `401 Unauthorized` | Sign in again or verify the password on a protected link. |
| `403 Forbidden` | Check the browser origin, path and server policy. |
| `404 Not Found` | Check the path, upload URL or share expiry. |
| `408 Request Timeout` | Check progress before repeating a write. |
| `409 Conflict` | Check the destination, TUS offset or existing administrator. |
| `410 Gone` | For initial setup, restart with the same state if no administrator exists. |
| `412 Precondition Failed` | Preserve the draft, fetch the current revision and merge changes. |
| `413 Payload Too Large` | Check body limits at the proxy and server. |
| `416 Range Not Satisfiable` | Request one valid byte range. |
| `429 Too Many Requests` | Wait before retrying and reduce parallel requests. |
| `500 Internal Server Error` | Check server logs, disk space and permissions. |

Login has a separate rate limit from the [API rate limit](/guides/configuration/#limits).
For a disconnected [TUS upload](/api/uploads/), issue `HEAD` before resending bytes.
For a failed [archive transfer](/api/filesystem/#archives), discard an incomplete ZIP.
