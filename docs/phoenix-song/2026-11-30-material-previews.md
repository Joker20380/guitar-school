# GS-MATERIAL-PREVIEW-20261130 — lesson materials

## Scope and version

Owner requested separate-window PDF viewing, then visible materials directly in
the lesson. Work is confined to Phoenix Song, branch
`modernization/phoenix-song-20261119`; production predecessor is
`672a7e6c227791f9c5974af9e11ca436e5535731`.
Installed source: `e408c99c515e1d5ae159fe57c9c6bf3da5b7aae8`, published
2026-11-30 at 15:07:22 UTC. Its source push and remote branch SHA were verified.
The subsequent publication receipt is documentation only, not a newer runtime.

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
  Exact committed candidate in isolated native Python 3.12 dependency image:
  94 tests, 92 passed, 2 declared SQLite concurrency skips; no network access.
- RU Markdown and HTML administrator guides are updated together.
- Installed-file hashes (18), private backup checksums, unchanged environment and
  database container/start time: independently verified. Data fingerprint gate
  passed before school web reopened; Django check and collectstatic passed.
- Public HTTPS: EN/RU homepage, courses and journal returned 200; the hashed
  card stylesheet matches committed bytes. Existing lesson PDF: authorized HEAD
  through the installed Django handler returned PDF inline and explicit attachment
  correctly, with SAMEORIGIN/no-store; real unauthenticated HTTPS redirects to login
  and the corresponding private_media path returns 404. No document contents or
  user/session records were created, altered or copied for that read-only check.
- Student-browser interactions were verified with synthetic fixtures, not by
  logging into a real student's account. Public HTTPS checks did not authenticate.

## Deployment and rollback

Verified private backup directory:
`/opt/apps/guitar-school/backups/material-previews-20261130/`.
Installation guarded predecessor/image/file hashes, stopped only school web,
archived changed sources/static/marker and took a private database backup and
fingerprint. The existing image, environment, database and uploaded files remain.
There were no migrations, package installations, nginx edits or unrelated service
operations. Dependency image stayed
`sha256:715982149db56bdc31c62e1bd7cc40f80102e410fae0f11706f1f4ba41520ec1`.

Only the explicit file manifest was installed; Django check/collectstatic and data
verification completed before reopening web. Private `install-manifest.json`,
`source-before.tar.gz`, `database-before.dump`, `data-before.json`,
`backup-checksums.json`, `prestate.json`, `installed.json` and `operations.log`
retain the exact evidence. Runtime identity comes from `.phoenix-deployment.json`,
not the old server Git HEAD. Database contents, sessions and keys stay out of Git.

Rollback: preserve later work first; stop school web, restore the scoped
`source-before.tar.gz`, remove only manifest entries with `before: null`, verify
predecessor hashes and restart via `docker compose up -d --no-deps --no-build web`.
Never restore the database over new activity. Backups and private evidence stay
out of Git. This is a prepared rollback, not an executed recovery.

Browser PDF preferences or limited mobile PDF/codecs support may still require
the separate-tab or download fallback. Real uploaded student materials are not
copied into tests or external services.
