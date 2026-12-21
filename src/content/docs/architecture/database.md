---
title: Database
description: Understand SQLite migrations, search content, persistent secrets and backup requirements.
---

## Location

RustyFile stores the database at `data_dir/rustyfile.db`.
The container uses `/config/rustyfile.db`.
The server bundles SQLite through `rusqlite`, enables write-ahead logging and uses a `deadpool-sqlite` pool of up to four connections.

Keep the state directory private.
The database contains signing material, password hashes, share tokens, file paths and searchable document text.
The original files stay in the served root.

## Schema history

At startup `src/db/mod.rs` reads `schema_version` from `settings` and applies pending migrations in order.

| Migration | Change |
| --- | --- |
| V1 | Creates users, settings, uploads and the original shares table |
| V2 | Adds upload expiry and completion state |
| V3 | Adds `file_index` for names, paths, types, sizes and times |
| V4 | Replaces the unused original shares table with download and drop links |
| V5 | Adds the `files_fts` virtual table for SQLite FTS5 |

The settings table also holds the session signing secret.
Administrator and share passwords use Argon2id hashes.
Share records contain the path, link type, optional expiry, optional password hash and download count.

## Search data

`file_index` records metadata for name and filter queries.
`files_fts` stores content from supported text files up to 1 MiB.
It uses the `unicode61` tokenizer and a path column for joining results to metadata.
The watcher and periodic scan keep the index aligned with the filesystem.

## Backup and restore

Stop the service before making a filesystem copy of the database.
Include adjacent SQLite journal files, served content and any separate upload staging directory.
Treat backups as sensitive because the full-text index can contain document contents.
Restore files and database state together.
See [the upgrade checklist](/deployment/production/#upgrade-rustyfile) before replacing the binary.
