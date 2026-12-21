---
title: Docker
description: Run the versioned RustyFile image with persistent storage on Linux.
---

## Quick start

This example exposes HTTP only on the Docker host's loopback interface.
Create a new data directory that the container user, UID 1000, can write to.
For an existing folder, inspect its permissions before mounting it.

```bash
mkdir files
sudo chown 1000 files
docker run -d --name rustyfile \
  -p 127.0.0.1:8080:80 \
  -v "$PWD/files:/data" \
  -v rustyfile-config:/config \
  -e RUSTYFILE_SECURE_COOKIE=false \
  ghcr.io/zaakirio/rustyfile:0.2.0
docker logs rustyfile
```

Open [http://127.0.0.1:8080](http://127.0.0.1:8080) and [create the administrator](/getting-started/first-run/).
For an HTTPS proxy, remove the local HTTP cookie override.

## Volumes

| Container path | Contents |
| --- | --- |
| `/data` | Files you browse, edit, upload and share |
| `/config` | Persistent SQLite database, signing secret, search index and caches |
| `/config/cache` | Upload staging area and media caches inside the state volume |

The image listens on port 80.
It runs as UID 1000 and includes FFmpeg.
Mounting a host directory over `/config` replaces the image's directory permissions.
Give UID 1000 access to that directory and check that `/config/cache` is writable.

## Docker Compose

Use this alternative for a local HTTP instance with an existing writable `./files` directory.

```yaml title="compose.yaml"
services:
  rustyfile:
    image: ghcr.io/zaakirio/rustyfile:0.2.0
    ports:
      - "127.0.0.1:8080:80"
    environment:
      RUSTYFILE_SECURE_COOKIE: "false"
    volumes:
      - ./files:/data
      - rustyfile-config:/config
    restart: unless-stopped

volumes:
  rustyfile-config:
```

Run `docker compose up -d`, then `docker compose logs rustyfile`.
Compose normally prefixes its named volume with the project name.
When switching from `docker run`, explicitly reuse the original volume by setting `name: rustyfile-config` under the top-level volume entry.
If an existing installation shows the setup form, stop and check the volume before creating an account.

## Health check

```bash
curl -fsS http://127.0.0.1:8080/api/health
```

Expect `{"status":"ok","db":"connected"}`.
Check the JSON fields in addition to the HTTP status.
Use the [production checklist](/deployment/production/) before opening access to other users.
