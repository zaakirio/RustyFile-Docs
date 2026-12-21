---
title: Authentication API
description: Create an administrator, sign in and rotate or revoke the session cookie.
---

## Create an administrator

`GET /api/setup/status` returns `{"setup_required":true}` while the server has no administrator.
Complete setup privately within the configured window.
Send `POST /api/setup/admin` with these JSON fields.

| Field | Value |
| --- | --- |
| `username` | 3 to 32 ASCII letters, digits or underscores |
| `password` | A unique password of 10 to 128 UTF-8 bytes by default |
| `password_confirm` | The same password again |

A successful request returns `201 Created` with a `user` object and sets the session cookie.
An existing administrator causes `409 Conflict`.
If the window expired, `410 Gone` means you must [restart with the same state](/getting-started/first-run/#setup-timeout).

## Login

Send `POST /api/auth/login` with JSON fields `username` and `password`.
The response contains the `user` object.
Read the session credential from `Set-Cookie`.
There is no `token` field in the JSON body.

The `rustyfile_token` cookie uses `HttpOnly`, `SameSite=Strict` and `Path=/`.
By default it also uses `Secure` and `Max-Age=7200`.
Use an HTTPS origin for production.

A client that already holds the session token can send `Authorization: Bearer <token>`.
A nonempty bearer token takes precedence over the cookie.
Avoid sending both credentials.

## Refresh

Send `POST /api/auth/refresh` with the current session.
Save the replacement cookie on success and discard the old credential.
The body contains the user.
If the session has expired, log in again.

## Logout

Send `POST /api/auth/logout` to clear the cookie.
A successful response contains `{"message":"Logged out"}`.
Discard local copies of the credential.
The server keeps revoked tokens in a bounded in-memory cache that clears on restart.

See the [curl examples](/guides/authentication/#use-curl) for login, refresh and logout.
