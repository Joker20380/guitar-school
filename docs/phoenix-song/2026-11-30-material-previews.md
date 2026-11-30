# GS-MATERIAL-PREVIEW-20261130 — lesson materials

## Scope and version

Owner requested separate-window PDF viewing, then visible materials directly in
the lesson. Work is confined to Phoenix Song, branch
`modernization/phoenix-song-20261119`; production predecessor is
`672a7e6c227791f9c5974af9e11ca436e5535731`.
This record is initially a source checkpoint, not an installation/acceptance claim.

## Changes

- Uploaded PDF/TXT, images and audio/video use an explicit safe MIME allowlist and
  inline disposition; `?download=1` preserves intentional downloading.
- Course and lesson materials become localized visual cards: PDF/TXT viewers,
  image previews, native media controls, file-format badges and separate actions.
- Office, archives, score-editor formats and external links use explanatory cards;
  no third-party document upload, fetch or viewer service is introduced.
- GET/HEAD/Range/download use the existing authorization checks. Private storage,
  no-store, nosniff and sandbox CSP remain. Only private-file responses allow
  SAMEORIGIN framing; the site's other pages retain their existing frame policy.
- HTML/SVG and unsupported formats remain attachment/octet-stream. Text previews
  are sandboxed and served as plain text. No autoplay; image/document previews load
  lazily. Existing uploads need no conversion or re-upload.

## Verification

- Focused media/access checks passed before the card extension.
- Full local Python 3.14 suite: 94 tests, 92 passed, 2 PostgreSQL-only concurrency
  skips on SQLite. `makemigrations --check --dry-run`: no changes.
- `scripts/check_material_previews.py` uses a temporary SQLite DB and synthetic
  PDF/image/audio/video/text/files. It checks bilingual responsive layout,
  actual browser rendering, playback, separate tabs and byte-exact downloads.
  EN/RU at 320/390/768/1440 passed; actual PDF content was visually inspected at
  390 and 1440. Audio/video playback, sandboxed literal text, new-tab PDF and
  byte-exact downloads passed with no overflow or page JavaScript errors.
  Screenshots/results remain ignored under `.preview/material-previews/`.
  Native Python 3.12 results remain to be recorded.
- RU Markdown and HTML administrator guides are updated together.

## Deployment and rollback

Planned private backup directory:
`/opt/apps/guitar-school/backups/material-previews-20261130/`.
Before installing, guard predecessor/image/file hashes, stop only school web,
archive changed sources/static/marker and take a private database backup and
fingerprint. Keep the existing image, environment, database and uploaded files.
No migrations, package installation, nginx edits or unrelated service operations.

Install only the explicit file manifest, run Django check/collectstatic and verify
data before reopening web. Record the exact runtime SHA, hashes, backup checksums
and HTTPS result; do not infer publication from Git HEAD.

Rollback: preserve later work first; stop school web, restore the scoped
`source-before.tar.gz`, remove only manifest entries with `before: null`, verify
predecessor hashes and restart via `docker compose up -d --no-deps --no-build web`.
Never restore the database over new activity. Backups and private evidence stay
out of Git. This is a prepared rollback, not an executed recovery.

Browser PDF preferences or limited mobile PDF/codecs support may still require
the separate-tab or download fallback. Real uploaded student materials are not
copied into tests or external services.
