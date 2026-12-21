---
title: Resumable upload API
description: Create a TUS upload, append bytes, recover the current offset and cancel a transfer.
---

## Create an upload

Use a [session cookie](/guides/authentication/#use-curl) for TUS requests.
`OPTIONS /api/tus` advertises TUS 1.0.0 with creation and termination.

This example uploads the five bytes `hello` to a new file named `hello.txt` in the root.
Use a free filename.
Each `Upload-Metadata` value is Base64-encoded UTF-8.
To target an existing `docs` folder, append `,destination ZG9jcw==` to the metadata header.

```bash
curl -fsSi -b "$jar" -X POST "$base/api/tus" \
  -H 'Tus-Resumable: 1.0.0' \
  -H 'Upload-Length: 5' \
  -H 'Upload-Metadata: filename aGVsbG8udHh0'
```

Expect `201 Created` with a relative `Location` such as `/api/tus/{id}` and an `Upload-Expires` header.
Copy the returned location into the next example.
The declared length must fit `max_upload_bytes`, which defaults to 50 MiB.
A value of zero creates an empty file without a `PATCH`.

## Send bytes

```bash
location=/api/tus/REPLACE-WITH-ID
printf 'hello' | curl -fsSi -b "$jar" -X PATCH "$base$location" \
  -H 'Tus-Resumable: 1.0.0' \
  -H 'Upload-Offset: 0' \
  -H 'Content-Type: application/offset+octet-stream' \
  --data-binary @-
```

A successful chunk returns `204 No Content` with the next `Upload-Offset`.
In this example, the new offset is 5 and the file is complete.
The server refuses to overwrite an existing destination.

## Resume

After an interruption, check how many bytes the server accepted.

```bash
curl -fsSI -b "$jar" -H 'Tus-Resumable: 1.0.0' "$base$location"
```

Read `Upload-Offset` and `Upload-Length`.
If the offset is smaller than the length, resume the local file at that byte and use the same value in the next `PATCH`.
A `409 Conflict` can mean an offset mismatch or a destination conflict.
Check both before retrying.

## Cancel

For an incomplete transfer, send `DELETE` to the upload location.

```bash
curl -fsSi -b "$jar" -X DELETE -H 'Tus-Resumable: 1.0.0' "$base$location"
```

A successful cancellation returns `204 No Content`.
Incomplete uploads expire after 24 hours by default.
[Drop links](/api/filesystem/#recipient-requests) use multipart uploads.
