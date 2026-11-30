# Homepage refresh — 2026-11-30

Task **GS-HOME-20261130**. Owner's six screenshots and explicit authorization to
publish on the school host. Scope is only `/opt/apps/guitar-school`.

## Published result

**COMPLETE — https://phoenix-song.com/**, 2026-11-30 14:10:58 UTC.
Installed runtime source: `672a7e6c227791f9c5974af9e11ca436e5535731`; pushed to the
agreed branch and remote SHA independently confirmed before deployment. The
subsequent receipt/test-readiness commit does not change the running application.

- All 19 installed files match the release manifest; backup SHA256 values match.
- Exact committed-byte candidate, existing Python 3.12 dependency image: 88 tests,
  86 passed / 2 existing SQLite concurrency skips. No new dependencies or image build.
- Only `guitar_school_web` stopped/restarted. PostgreSQL container ID/start time,
  `.env` and all 24 pre-existing table fingerprints remained unchanged. No migrations.
- Static collection copied 3 changed files, retained 272 unmodified files and
  post-processed 637 assets. Old hashed assets were not cleared.
- Public HTTPS Chromium: **12/12 PASS**, EN/RU at six widths. Correct order,
  emphasis, symbol, community width, three article links, keyboard/swipe ribbon,
  mobile/desktop anchors, cross-page navigation, tuner and metronome confirmed.
- There are 10 published articles and 1 published review; homepage shows three
  latest articles. No synthetic content, real requests, email or Telegram messages
  were added/sent. Screenshots cover only directions/community/tuner, not review data.
- Live RU community screenshots at 390/1440 were inspected. Sanitized check receipt:
  [home-refresh-live-checks.json](home-refresh-live-checks.json).

The first live run timed out waiting for `networkidle` on the existing blog.
A separate diagnostic returned HTTP 200 with the correct heading while requests
to `cdn.culture.ru` and `ic.pics.livejournal.com` were still pending. The regression
runner now waits for DOM/deferred scripts and fonts, then asserts actual controls,
rather than treating external cover downloads as application readiness. The full
12-case run subsequently passed. Slow/missing external covers are not fixed or
claimed reliable; title links remain usable. No physical microphone was accessed.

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

## Rollout and rollback

Executed with predecessor file/image guards and a scoped installation lock.
Private backups remain under `/opt/apps/guitar-school/backups/home-refresh-20261130/`
(directory 0700): `source-before.tar.gz` includes changed predecessor files, static
assets and the deployment marker; `database-before.dump` is a closed backup, not a
rollback instruction. `data-before.json`, `install-manifest.json`,
`backup-checksums.json`, `prestate.json`, `installed.json` and `operations.log` retain
the exact local/server evidence. No database content or secrets are committed.
The existing dependency image and database are retained; there were no migrations,
rebuilds, nginx changes or operations on neighboring services.

For rollback, first preserve any subsequent school changes. In the school project,
`docker compose stop web`; remove only `install-manifest.json` entries whose
`before` is null, restore `source-before.tar.gz`, verify predecessor hashes, then
`docker compose up -d --no-deps --no-build web`. Check EN/RU HTTPS and the old marker.
The dependency image did not change. Never restore the old database over new user
activity. This rollback path is prepared, not executed. Private environment,
sessions, database contents and keys remain on the server and out of Git/output.

All requested implementation/publication gates are complete. Remaining manual or
external checks: physical microphone quality and third-party cover-host availability.
Human notification delivery is unrelated and was deliberately not exercised.
