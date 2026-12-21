---
title: Filesystem API
description: Page through files, save with If-Match, search the index, create archives and manage public links.
---

## Paths

Use `/api/entries` for the root and `/api/entries/{path}` for files and folders.
All paths are relative to the configured root.
Encode each URL segment and use plain paths in JSON bodies.

The older `/api/fs` and `/api/fs/{path}` routes remain available.
The paths `/api/fs/search` and `/api/fs/download/{path}` have special meanings.
Use `/api/entries/search` or `/api/entries/download/report.txt` to access entries with those names.

## List a directory

Use a [session cookie](/guides/authentication/#use-curl) for these examples.

```bash
curl -fsS -b "$jar" "$base/api/entries?sort=name&order=asc&limit=100&offset=0"
```

| Parameter | Meaning |
| --- | --- |
| `sort` | `name` (default), `size`, `modified` or `type` (extension) |
| `order` | `asc` (default) or `desc` |
| `limit` | Positive page size, capped at `max_listing_items` (default 10000) |
| `offset` | Number of entries to skip, starting at zero |

The server sorts the whole directory before paging, with folders first.
Each response contains `path` and `items`.
Each entry has `name`, `path`, `is_dir`, `size`, `modified`, `extension` and `mime_type`.

The fields `num_dirs` and `num_files` count entries on this page.
The field `total` counts the entire directory.
While `truncated` is true, add the number of returned items to `offset` and request the next page with the same sort settings.
A change to the directory can move entries between pages.

## Read and save text

`GET /api/entries/{path}` returns file metadata.
Add `?content=true` for UTF-8 text up to 5 MiB without NUL bytes.
The response includes `content` and a quoted `revision` value.

Send the exact revision in `If-Match` when saving.
The following example uses the [quick start](/getting-started/quick-start/) file and Python 3.
It creates a temporary local draft and prints its path so you can recover it if saving fails.

```bash
(
  set -e
  draft=$(mktemp)
  printf 'Draft saved locally at %s\n' "$draft"
  url="$base/api/entries/welcome.txt"
  revision=$(curl -fsS -b "$jar" "$url?content=true" |
    python3 -c 'import json,sys
data = json.load(sys.stdin)
with open(sys.argv[1], "w", encoding="utf-8") as file:
    file.write(data["content"])
print(data["revision"])' "$draft")
  test -n "$revision"
  printf '\nAnother line\n' >> "$draft"
  curl -fsS -b "$jar" -X PUT -H "If-Match: $revision" \
    --data-binary @"$draft" "$url"
)
```

A successful `PUT` returns `message` and the next `revision`.
A changed or deleted file returns `412 Precondition Failed`.
Keep the draft, fetch the current version and merge the changes before resubmitting.
Do not retry a conflict without the condition.

`If-Match: *` requires the file to exist.
Omitting the header creates or replaces the file unconditionally.
Send raw bytes in the request body.
The download `ETag` is a separate cache validator.

## Create, move and delete

Use `/api/entries/{path}` with the methods below.
Create parent folders first.

| Method | Body | Result |
| --- | --- | --- |
| `POST` | `{"type":"directory"}` | Create a folder and return `201` |
| `PATCH` | `{"destination":"docs/new.txt","overwrite":false}` | Rename or move the entry and return `200` |
| `DELETE` | None | Remove the entry and return `200` |

The destination starts at the served root.
Overwrite defaults to false.
Deleting a directory permanently removes its contents.
Deleting a symbolic link removes the link itself.
To fetch file bytes, see [downloads and byte ranges](/api/media/#download-a-file).

## Search

`GET /api/fs/search` returns `results`, `total` and `query`.
For example, find text documents that mention both words under `docs`.

```bash
curl -fsS -b "$jar" -G "$base/api/fs/search" \
  --data-urlencode "q=release notes" --data-urlencode "path=docs" \
  --data-urlencode "scope=content" --data-urlencode "limit=50" \
  --data-urlencode "offset=0"
```

| Parameter | Meaning |
| --- | --- |
| `q` | Required search text |
| `scope` | `names` (default), `content` or `both` |
| `path` | Restrict results to a folder and its descendants |
| `type` | `file`, `dir`, `image`, `video`, `audio` or `document` |
| `min_size`, `max_size` | Inclusive byte limits |
| `after`, `before` | Inclusive modification time bounds in the same format as `modified` |
| `limit`, `offset` | Default 50 results from offset 0, up to 200 per page |

Name searches match substrings.
Content searches require all terms and cover eligible text files up to 1 MiB.
Results can include a `snippet` with U+E000 and U+E001 around matches.
Render the snippet as text and apply highlighting separately.

## Archives

Request `GET /api/archive/download?path=docs` for one path.
For a selection, send `POST /api/archive/download` with JSON containing up to 10000 paths.

```json
{"paths":["docs","welcome.txt"]}
```

Wait for the ZIP download to finish, then check it before relying on the copy.
Allow time and disk space to prepare large archives.
Nested symbolic links are skipped.

Send `POST /api/archive/extract` to extract a ZIP, TAR.GZ or TGZ file on the server.

```json
{"path":"books.zip","dest":"restored/books"}
```

Omit `dest` to use a sibling folder named after the archive, such as `books`.
The response includes `message`, `dest` and `entries`.
Existing entries can cause `409 Conflict`.
Extraction limits are 4 GiB per entry, 10 GiB total and 100000 entries.

## Share links

Send `POST /api/shares` to create a link.
This example creates a download link to a folder for one day.

```json
{"path":"docs","kind":"download","expires_in_hours":24}
```

Use `kind` equal to `drop` for an upload-only link to an existing folder.
Optionally set a nonempty `password`.
The allowed expiry is 1 to 87600 hours.
Omit `expires_in_hours` for a link without an expiry.

The `201` response contains `token`, `path`, `kind`, `has_password`, `expires_at`, `created_at`, `download_count` and `exists`.
Timestamps use Unix seconds and `expires_at` can be null.
Give the recipient the browser URL `/share/{token}`.
List links with `GET /api/shares` and read the `shares` array.
Revoke one with `DELETE /api/shares/{token}`, which returns `204`.

### Recipient requests

Public requests use `/api/public/shares/{token}` as the base path.
They require the link token and any configured password.
The recipient does not need an administrator session.

1. Send `GET` to the base path.
   A protected link initially returns only `name` and `has_password`.
2. For a protected link, send `POST /verify` under that path with a JSON `password` field.
   Send the returned `download_token` in `X-Share-Token` for subsequent requests.
   The token lasts five minutes.
3. For a download link, send `GET /download` for the file or a ZIP of the folder.
   Browser download navigation can also pass the short-lived token in the `t` query parameter.
4. For a drop link, send `POST /upload` with a multipart `file` field.
   The `201` response contains a `files` array with each saved `name` and `size`.

Keep passwords out of URLs.
Treat share URLs and short-lived tokens as private credentials.
