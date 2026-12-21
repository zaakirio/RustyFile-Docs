---
title: Production checklist
description: Prepare storage, protect setup, monitor the service and upgrade from 0.1.4.
---

## Before opening access

1. Choose a dedicated service account and limit its filesystem access to the intended directories.
2. Keep the database, backups, logs and cache outside the served root.
   Allow enough free space for uploads, temporary copies, extraction and media caches.
3. Finish [first run](/getting-started/first-run/) over a private connection.
4. Configure an [HTTPS reverse proxy](/deployment/reverse-proxy/), restrict direct access to the HTTP port and leave `secure_cookie` enabled.
5. Check login, upload, download, share revocation and restart using disposable files.

## Systemd unit

Install the binary at `/usr/local/bin/rustyfile` and create a `rustyfile` account with access to `/srv/files`.
This example runs behind a proxy on the same host.

```ini title="/etc/systemd/system/rustyfile.service"
[Unit]
Description=RustyFile
After=network.target

[Service]
User=rustyfile
StateDirectory=rustyfile
WorkingDirectory=/var/lib/rustyfile
ExecStart=/usr/local/bin/rustyfile --host 127.0.0.1 --root /srv/files --data-dir /var/lib/rustyfile --cache-dir /var/lib/rustyfile/cache --log-format json
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now rustyfile
sudo journalctl -u rustyfile -n 50
```

## Upgrade RustyFile

1. Record your current version, settings, paths and volume names.
   Complete active uploads and stop the service before copying its state.
2. Back up the served files, configuration, state directory and any separate upload cache.
   Include the SQLite database and any adjacent journal files.
   Test that you can restore the copy.
3. Install the [0.2.1 binary](/getting-started/installation/) or switch to [the pinned container image](/deployment/docker/).
   Restart with the same data volume and served root.
4. Check the startup logs.
   The application migrates the database automatically.
   Upgrading from schema 3 introduces the share link table and full-text index.
5. Sign in with the existing account.
   Open an existing file, search for a word in a small text document, upload a test file and compare the downloaded bytes.
   Repeat the checks after a restart.

If you must roll back, stop the new version and restore a matching backup with the previous version.
Preserve any files changed since the backup separately.

## Monitoring

Check `GET /api/health` for `status` equal to `ok` and `db` equal to `connected`.
A response with `status` equal to `degraded` indicates a database problem even when the HTTP status is 200.
Track disk space on both state and file volumes and review logs for failed writes or indexing errors.
Restrict access to logs because requests can include filenames and share URLs.
