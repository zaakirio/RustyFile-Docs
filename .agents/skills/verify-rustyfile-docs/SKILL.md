---
name: verify-rustyfile-docs
description: Check the RustyFile documentation build and compare it with rustyfile.io.
---

# Verify RustyFile docs

Use Node 24, npm and Python 3.10 or later at the repository root.
Run the [feature checks](features.md) below and keep their output outside the checkout.
The build uses local files and needs no server, accounts or credentials.

```sh
git rev-parse HEAD
git status --short
npm ci
npm run build
python3 scripts/check-site.py
```

After the GitHub Pages deployment succeeds for this revision, run `python3 scripts/check-site.py --live`.
Record the deployment revision and page hashes.
A difference in page text or link destinations fails the live check.
