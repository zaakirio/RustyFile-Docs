---
title: Design trade-offs
description: Plan for one server process, indexed content, local caches and file-level edits.
---

## One server process

The release binary contains the web interface and database engine.
Updating the interface requires rebuilding or replacing the binary.
A reverse proxy provides public HTTPS.

One process owns the session revocation cache, rate limits, file edit coordination, source mappings for HLS and directory event stream.
Multiple replicas would have independent copies of that state.
Plan upgrades around a service restart.

## Directory pages and search

Paging limits the entries sent to the browser.
The server still reads and sorts the directory as a whole and can cache its full listing.
A directory with many entries can require substantial memory even when a client asks for a small page.

Search reads SQLite indexes.
Updates occur in the background, so the listing and search results can differ briefly.
Full-text search also stores eligible file contents in the database.
Give database backups the same protection as the served files.

## Saving and sharing

A conditional edit checks the content revision before publishing the replacement.
This helps prevent one browser from silently overwriting another's edit.
It cannot coordinate all writes from other programs on the server.
Keep backups for recovery from accidental deletion or overwrite.

A share targets a path.
If a different document later occupies that path, an existing link can expose it.
Revoke links when the recipient no longer needs them.

## Transfer storage

The [TUS API](/api/uploads/) lets clients continue from a recorded offset.
The server needs space for temporary bytes and a staged copy on the target filesystem.
A browser reload loses the in-memory transfer queue.
For public drop links, each upload uses one multipart request.

## Playback

Direct playback relies on the browser's codec support.
On-demand HLS uses server CPU and disk when requested and needs FFmpeg.
Clients must request another playlist if the server loses the source mapping.
See [the media guide](/guides/video-streaming/) for when to use each method.
