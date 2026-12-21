---
title: Authentication
description: Sign in, renew a session and use a private curl cookie jar.
---

## Login

Create the [first administrator](/getting-started/first-run/) before signing in.
The browser receives an HttpOnly cookie named `rustyfile_token`.
The cookie uses `SameSite=Strict`, covers `/` and requires HTTPS by default.

The default session lifetime is two hours.
A successful refresh rotates the cookie.
After expiry, sign in again.

## Use curl

This Bash example needs Python 3 and an existing administrator account.
It prompts for the password without placing it in the command line.
Replace the base URL with your server address and `admin` with your username.

```bash
base=https://files.example.com
jar=$(mktemp)
trap 'rm -f "$jar"' EXIT
python3 -c 'import getpass,json; print(json.dumps(dict(username="admin",password=getpass.getpass())))' |
  curl -fsS -c "$jar" -H 'Content-Type: application/json' \
    --data-binary @- "$base/api/auth/login"
curl -fsS -b "$jar" "$base/api/entries?limit=10"
```

Keep the terminal open to reuse `base` and `jar` in the API examples.
Treat the cookie jar as a credential.

## Token refresh

```bash
curl -fsS -X POST -b "$jar" -c "$jar" "$base/api/auth/refresh"
```

Use both `-b` and `-c` so curl sends the current cookie and saves the replacement.
The response body contains the user.
Read the [authentication API](/api/auth/) for bearer credentials and error responses.

## Logout

```bash
curl -fsS -X POST -b "$jar" -c "$jar" "$base/api/auth/logout"
```

Logout clears the session cookie and records the revoked token in the running process.
The revocation cache is in memory.
