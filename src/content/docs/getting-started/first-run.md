---
title: First run
description: Create the administrator account and recover from an expired setup window.
---

## Create the administrator

Keep the service on a private interface until setup is complete.
Anyone who can reach the setup form during the initial window can attempt to create the account.

1. Open the address from the [quick start](/getting-started/quick-start/).
2. Enter a username of 3 to 32 ASCII letters, digits or `_`.
3. Choose a unique password and store it in a password manager.
4. Select **Create Account**.
   The browser receives a session cookie and opens the file listing.

The default password limits are 10 to 128 UTF-8 bytes.
A character can occupy more than one byte.

## Check setup status

```bash
curl -fsS http://127.0.0.1:8080/api/setup/status
```

`{"setup_required":true}` means the server still needs an administrator.
It does not tell you how much time remains.
An existing administrator makes the flag false.

## Setup timeout

The setup window lasts five minutes by default.
If creation returns `410 Gone` and no administrator exists, restart the server with the same state directory.
Leave the database in place.
A `409 Conflict` means an administrator already exists.

For an automated setup, see the [setup request fields](/api/auth/#create-an-administrator).
