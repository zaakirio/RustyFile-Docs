---
title: Upload files
description: Upload from the browser, resume a paused transfer or collect files through a drop link.
---

## Web UI upload

1. Open the destination folder and select **Upload** or the mobile upload button.
2. Choose one or more files, or drag them into the browser.
3. Check each progress row.
   Up to three uploads run at once.

Each item keeps the folder selected when it entered the queue.
You can pause an active upload, browse another folder and resume into the original folder.
Keep the browser view open until the upload completes.
The web app keeps its queue in memory and does not restore it after a reload.

## Resumable uploads

The signed-in browser uses TUS 1.0.0 and sends chunks of up to 5 MiB.
The server checks the declared total length against `max_upload_bytes`, which defaults to 50 MiB.
Smaller chunks do not raise this limit.

A zero-byte file can finish when the upload is created.
For other files the server stages the completed transfer beside its target and refuses to replace an existing file.
Choose another filename if the destination already exists.
When cache and data use different volumes, allow space for the staged copies on both.

An API client can retain the upload URL and use `HEAD` to recover the accepted byte offset before continuing.
Incomplete uploads expire after 24 hours by default.
See [TUS examples](/api/uploads/) for the request sequence.

## Collect files from other people

Create a [drop link](/guides/file-browsing/#share-files) for a folder.
Recipients upload through a multipart form.
Drop uploads use unique names such as `report (1).pdf` if the original already exists.
They do not use the signed-in upload queue.

## Blocked extensions

The default policy blocks executable and script extensions including `.exe`, `.sh` and `.php`.
Check [configuration](/guides/configuration/) before changing that list.
