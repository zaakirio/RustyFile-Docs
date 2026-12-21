---
title: Frequently asked questions
description: Troubleshoot setup, sign-in, storage, text search, transfers and playback.
---

## Setup and sign-in

### Why did setup expire?

The first administrator must be created within five minutes by default.
If no account exists, restart RustyFile with the same data directory and follow [first run](/getting-started/first-run/).

### Why did setup appear again after an upgrade?

Stop the service and check `data_dir` or the Docker `/config` volume.
A new volume can point to an empty database.
Restore the original mount before signing in.

### Why does sign-in return me to the login page?

Check that the public address uses HTTPS and the proxy preserves the Host header.
The session cookie has `Secure` enabled by default.
For plain HTTP on your own computer, follow the [loopback quick start](/getting-started/quick-start/).

### Can I add another account or use SSO?

The interface creates one administrator during setup.
It has no account management or LDAP, OAuth or SSO configuration.
Use [share links](/guides/file-browsing/#share-files) to give a recipient access to a particular path.

## Files and search

### Why does a folder show only 100 items?

The browser requests one directory page at a time.
Use **Next** to see more entries.
[API clients](/api/filesystem/#list-a-directory) should follow `truncated` and advance `offset`.

### Why does a filename match but its contents do not?

Choose **Contents** or **Both** and check the folder scope.
The content index covers supported text files up to 1 MiB.
A newly added file can appear in the listing before indexing finishes.

### Why can I find a file but not edit it?

The editor needs UTF-8 text up to 5 MiB without NUL bytes.
Check file permissions and [blocked extensions](/guides/configuration/#limits) if reading works but saving fails.
If another writer changed the revision, copy your draft before reloading.

### Can I use a network mount?

Check whether the mount supports the file operations and change notifications your workflow needs.
Test edits, rename, uploads and changes made from another machine.
Keep SQLite state on local storage.

## Transfers and playback

### Can I upload more than 50 MiB?

Increase `max_upload_bytes` and check the request limit on the proxy.
TUS checks the declared total even when the browser sends smaller chunks.
See [upload settings](/guides/uploading/).

### Can I resume after a browser reload?

The browser queue is in memory.
Pause and resume work while the page remains open.
An API client that retained the upload location can [check the accepted offset](/api/uploads/#resume).

### Do I need FFmpeg to play a video?

The browser plays compatible files directly.
FFmpeg and ffprobe are needed for the separate [HLS API](/api/media/#hls-streaming).
The web player does not switch automatically to HLS.

### Where are media caches?

Look under `data_dir/cache/thumbs` for thumbnails and `data_dir/cache/hls` for HLS segments.
The server removes stale media files periodically.
The separate `cache_dir/uploads` folder can contain active uploads.
