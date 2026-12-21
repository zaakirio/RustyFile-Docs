---
title: Quick start
description: Start a private local instance, sign in and check a file.
---

## Launch

After [installation](/getting-started/installation/), open a terminal in the directory that contains `rustyfile`.
Use a fresh directory for this example.

```bash
mkdir files
printf 'My first RustyFile document\n' > files/welcome.txt
./rustyfile --host 127.0.0.1 --port 8080 \
  --root ./files --data-dir ./state --cache-dir ./state/cache \
  --secure-cookie false
```

The example uses plain HTTP on this computer only.
Keep the database and upload cache outside the folder you serve.
For a public installation, use [HTTPS](/deployment/reverse-proxy/) and keep secure cookies enabled.

## Check the browser

1. Open [http://127.0.0.1:8080](http://127.0.0.1:8080) within five minutes.
2. [Create an administrator account](/getting-started/first-run/).
3. Open **welcome.txt**, add a line and select **Save**.
4. Open another terminal in the same directory and verify the saved text with `cat files/welcome.txt`.

Press Ctrl+C in the server terminal to stop RustyFile.
Reuse the same root, data and cache paths when you restart it.
If you prefer containers, use the [Docker quick start](/deployment/docker/).
