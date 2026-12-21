---
title: Media API
description: Download files, request HTTP byte ranges, get image thumbnails and play HLS segments.
---

## Download a file

Use `GET /api/fs/download/{path}` with a [session cookie](/guides/authentication/#use-curl).
The default disposition is an attachment.
Request `?inline=true` to let the browser display supported media.
The server keeps active content such as HTML, SVG and XML as attachments.

```bash
curl -fsS -b "$jar" -H 'Range: bytes=0-1023' \
  "$base/api/fs/download/video.mp4?inline=true" -o sample.bin
```

A valid single range returns `206 Partial Content` and `Content-Range`.
An unsatisfiable or multiple range request returns `416`.
Clients can use `If-None-Match` or `If-Modified-Since` for conditional downloads.
An unchanged file can return `304 Not Modified`.
Use the [text revision](/api/filesystem/#read-and-save-text) for editing.

## Thumbnails

`GET /api/thumbs/{path}` returns a JPEG thumbnail for a supported image.
The server stores generated thumbnails under `data_dir/cache/thumbs`.
A thumbnail URL can change its content, so clients must revalidate it before reuse.

```bash
curl -fsS -b "$jar" "$base/api/thumbs/photos/lake.jpg" -o preview.jpg
```

## HLS streaming

The [web player](/guides/video-streaming/) uses the original media file.
Clients that need HLS can explicitly request a playlist.
The server needs `ffprobe` and `ffmpeg` with H.264 and AAC encoding support.

```bash
curl -fsS -b "$jar" "$base/api/hls/playlist/video.mp4" -o video.m3u8
```

Fetch the listed segment URLs with the same session.
They use `/api/hls/segment/{source_key}/{index}.ts`.
The server transcodes segments on demand and stores them under `data_dir/cache/hls`.
Use the playlist's durations and URLs.
After a restart or if the source key expires, request a fresh playlist.

## Subtitles

`GET /api/entries/{path}` can include a `subtitles` array for a video.
It lists matching VTT, SRT, ASS or SSA sidecar filenames.
Use the download route to retrieve those files.
