---
title: Video and audio playback
description: Understand browser playback, HTTP byte ranges and the optional HLS API.
---

## Direct playback

Open an audio or video file to use the built-in player.
The browser requests the original file and uses HTTP byte ranges for seeking.
The file's container and codecs must be supported by that browser.
A filename extension alone cannot guarantee playback.

Use the play control, seek bar or volume control.
With the player focused, Space toggles playback, the arrow keys seek and F toggles fullscreen.
If a file does not play, download it or convert it to a format your device supports.

## HLS transcoding

The [HLS API](/api/media/#hls-streaming) is available to clients that request a playlist explicitly.
The built-in player uses direct playback.
It does not automatically switch to HLS when a codec is unsupported.

Install `ffprobe` and `ffmpeg` on the server for transcoding.
The Docker image includes FFmpeg.
The server probes the source and produces H.264 video and AAC audio in MPEG-TS segments on demand.
Allow CPU and cache space for that work.

## Subtitles

File metadata can list matching VTT, SRT, ASS and SSA sidecar filenames.
The metadata helps API clients locate tracks.
It does not add a subtitle selector to the web player.
