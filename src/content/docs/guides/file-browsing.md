---
title: Browse and share files
description: Sort and search folders, edit documents, work with ZIP files and share links.
---

## Directory listing

Choose a folder name to open it.
Use the breadcrumbs to return to a parent or **~** to return to the root.
Keyboard users can press Tab to focus a file or folder link and Enter to open it.

Use the sort menu to order files by name, size, date or extension.
Folders appear first.
**Next** and **Previous** move between pages.
The browser requests up to 100 entries per page.
Your server can set a lower page limit.

## Search

Open **Search** or press Ctrl+F or Cmd+F.
Enter at least two characters and choose a scope.

| Scope | Results |
| --- | --- |
| Names | File or folder names containing the query |
| Contents | Indexed documents matching all search terms |
| Both | Name or content matches |

Search starts in the current folder and includes its descendants.
Filter by type or page through the results, 50 at a time.
Open a matching folder to browse it.
Press Escape to close search.

Content indexing covers supported text formats up to 1 MiB, including Markdown, JSON, source code and plain text.
A larger file can still appear in a name search.
After a large import, allow time for indexing.

## File operations

Select **New folder** and enter one folder name.
Use the checkbox beside an entry to select it.
Bulk selection applies to the current page.
Changing the folder, filter, sort or page resets the selection.

Choose **Download ZIP** to package selected entries.
A folder's download control creates a ZIP of that folder.
To extract a ZIP, TAR.GZ or TGZ file on the server, choose **Extract here**.
For example, `reports.zip` extracts into a sibling folder named `reports`.
Existing destination entries can cause a conflict.

Review the paths before confirming deletion.
Deleting a directory removes its contents permanently.
Deleting a symbolic link removes the link itself.
The [filesystem API](/api/filesystem/) also supports rename and move.

## Text editor

Open a supported UTF-8 file up to 5 MiB and edit its contents.
Use **Save**, Ctrl+S or Cmd+S after loading completes.
A text file can be empty, but a failed read is an error.
If your session expires, sign in with the same account in the same tab to recover your draft.
The draft stays in memory only.
Reloading or closing the tab clears it.
If another edit changed the revision, copy your draft somewhere safe, reload the latest version and merge your changes.

## Share files

Choose **Share** beside a file or folder.
A download link gives recipients a file or a ZIP of the folder.
For a folder, select **Drop** to create an upload-only link.

Choose an expiry and optionally set a password.
Select **Create Link**, verify the target and copy the URL.
Test it in a separate signed-out browser before sending.
Use **Shares** to review and revoke links.
Links refer to paths, so replacing a file at a shared path can change what recipients receive.
Revoke links before reusing a path for unrelated content.
