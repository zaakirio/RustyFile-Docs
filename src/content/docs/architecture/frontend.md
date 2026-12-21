---
title: Frontend
description: Understand the React routes, browser session, listing updates, editor and transfer queue.
---

## Build and routing

Vite builds the React 19 and TypeScript application with Tailwind CSS 4.
Build the interface before compiling the [release binary](/getting-started/installation/#from-source) so the embedded files match the API.

`frontend/src/App.tsx` defines the browser routes.
React Router loads the browser, editor, player, preview and share pages on demand.

| Route | Purpose |
| --- | --- |
| `/login` | Initial setup or sign-in |
| `/browse/*` | Folder listing, search and file actions |
| `/edit/*` | CodeMirror text editor |
| `/play/*` | Direct audio and video playback |
| `/preview/*` | File preview |
| `/shares` | Review and revoke share links |
| `/share/:token` | Public link for a recipient |

## Session lifecycle

The authentication provider checks setup status on startup.
If setup is complete, it attempts to refresh the session.
The browser manages the HttpOnly cookie and React holds the returned user.
The public share page can open without an administrator session.

## Directory state

`useFiles` requests a page from [the entries API](/api/filesystem/#list-a-directory).
`useSearch` queries the search index separately.
A directory page contains up to 100 entries and a search page up to 50.
Selections refer to the current page.

`useFileEvents` opens an `EventSource` for `/api/events`.
It groups nearby events for the displayed folder before requesting a fresh listing.

## Editing and playback

The editor keeps the loaded revision with the text and supplies it when saving.
Saving stays disabled after an unsuccessful read.
When the server reports a conflict, keep the draft until you can merge it with the current file.

The media player reads the original file with byte-range requests.
A separate [HLS API](/api/media/#hls-streaming) serves clients that request transcoding.

## Uploads

`useTusUpload` manages the signed-in queue with `tus-js-client`.
Each queued item keeps its initial destination when the user changes folders.
The queue lives in the current page session.
Public drop links use multipart form uploads instead.
