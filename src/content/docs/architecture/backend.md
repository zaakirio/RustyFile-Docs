---
title: Backend
description: Follow a request through Axum, file handling, indexing and background workers.
---

## Startup

`src/main.rs` loads [configuration](/guides/configuration/), prepares the directories and opens SQLite.
It applies migrations and loads the signing secret.
It checks whether the administrator exists before opening the setup window.

The Tokio runtime runs the Axum server and background jobs.
Handlers share `AppState`, which holds the canonical root, SQLite pool, caches, indexer, workers and rate limiters.

## Request handling

`src/api/mod.rs` groups routes by timeout and applies request tracing, security headers, origin checks and response compression.
ZIP responses skip HTTP compression.

| Route group | Handler timeout |
| --- | --- |
| Standard API requests and web assets | 30 seconds |
| TUS, HLS, archives and public share requests | 300 seconds |
| Server-sent events | No handler timeout |

For protected routes, middleware extracts the bearer token or cookie, validates it and looks up the user.
Public share handlers check the link and any password requirement separately.
The setup, login and health endpoints work before a session exists.

## File operations

`src/services/file_ops.rs` resolves paths against the served root.
Directory listings are cached by resolved path.
The default cache holds up to 1000 listings, with a 30-second lifetime and 15-second idle limit.
The server sorts the listing before returning a requested page.

Text saves use a temporary file in the destination directory and a conditional revision check.
TUS keeps temporary transfer bytes in `cache_dir/uploads`.
On completion the server stages the file in the destination directory before publishing it.
This allows the upload cache and served root to use different filesystems.

## Filesystem events and search

The recursive watcher collects changes in a 500 ms window.
It invalidates affected directory listings, updates the search index and broadcasts `dir_changed` events.
Ordinary reads do not trigger another content indexing pass.

A full index scan runs at startup and every six hours to pick up missed changes.
The [event stream](/api/overview/#directory-events) uses a bounded broadcast channel.
A slow client can miss events and should refresh its listing when it reconnects.

## Media and cleanup

The thumbnail worker allows up to four concurrent generations with a maximum output dimension of 300 pixels.
The HLS worker allows two concurrent transcodes and targets ten-second segments.
A playlist request registers the source in a cache with a two-hour idle limit.

Background jobs remove expired uploads and shares, stale media files and idle rate limiter entries.
See [media requests](/api/media/) for client behavior.
