# Homepage refresh — 2026-11-30

Task **GS-HOME-20261130**. Owner's six screenshots and explicit authorization to
publish on the school host. Scope is only `/opt/apps/guitar-school`.

## Source and prestate

- Agreed branch: `modernization/phoenix-song-20261119`, starting at `253b555`.
- Actual production source: `217284fb2fd4c5ca04f0ad5a32a90edf77470210`.
- Existing dependency image: `sha256:715982149db56bdc31c62e1bd7cc40f80102e410fae0f11706f1f4ba41520ec1`.
- Server Git remains on historical `bb08986`; its dirty tree is the previously
  deployed release and must not be reset. All baseline runtime files matched;
  36 historical screenshot/check artifacts were absent/different, not runtime drift.
- The old September laptop copy is untouched. Current checkout:
  `/home/joker/PycharmProjects/phoenix-song-current`.

## Changes

Guitar comes first and Russian follows vertically on desktop and mobile. The
Russian card uses a speech bubble with a musical note. Phoenix Song is emphasized
with escaped semantic `strong` markup, without changing the author paragraphs.

Community content expands to the standard site width. Its ribbon queries at most
three `is_published` articles in descending publication/creation date order with a
stable ID tie-breaker; undated articles use their creation date. The existing blog's
publication flag remains the visibility authority. RU titles/excerpts fall back to
EN exactly like the blog. Mobile visitors can swipe or keyboard-scroll the ribbon;
there is no automatic carousel. Empty/fewer-than-three results stay truthful.

The existing tuner and metronome share localized template partials between `/` and
`/tuner/`. Homepage uses an h2, keeps one h1, and requests microphone access only
after the start button. Both menus link to `/#tuner` and `/#reviews`, including
from inner pages; the review target remains available when no reviews are published.
Sticky-header offsets adapt to mobile header height. Russian blog introduction is
translated; the full English A9 introduction remains unchanged.

## Qualification before publication

- Local Python 3.14 / isolated existing production image Python 3.12: each ran
  88 tests, 86 passed, 2 existing PostgreSQL-only concurrency tests skipped on
  SQLite. No form/concurrency implementation or database schema changed.
- Django system check and migration drift: PASS, no new migrations.
- `node scripts/test_tuner.cjs`: PASS, synthetic 110 Hz/silence and 432/440 reference.
- `scripts/check_home_refresh.py --expected-articles 3`: EN/RU × six widths
  (320/390/768/1024/1280/1440), ordering, emphasis, single h1, article links,
  scrollable mobile ribbon, both anchors, cross-page navigation, reference pitch,
  metronome and synthetic microphone start/stop: PASS. No JS errors/page overflow.
- Screenshots are local `.preview/home-refresh/`; section captures hide the sticky
  header only during screenshot capture to avoid a floating header across tall crops.
  All interaction/anchor assertions run with the normal visible header.
- Local preview articles are synthetic and are never copied into production.

## Publication and rollback

Publication pending at this source checkpoint. Approved procedure: verify old file
hashes and actual image; retain private backups under
`backups/home-refresh-20261130/`; stop/restart only `guitar_school_web`, replace
allowlisted files, collect static without clearing old hashed assets, verify data
fingerprints and public pages. Keep the existing dependency image and database;
no migrations, rebuilds, nginx changes or operations on neighboring services.

Rollback is changed-code/static restoration plus restarting only school web.
Remove only newly created files listed by the backup manifest. Never restore an
old database over new user activity. Private backups, environment, sessions,
database contents and keys remain on the server and out of Git/output.

Remaining gates: exact committed-byte native run; confirmed source push; private
snapshot; installed manifest; public HTTPS checks; final deployment receipt.
Real physical-microphone input and external human delivery are not claimed.
