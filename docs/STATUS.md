# Phoenix Song — current status

## 2026-12-18 — December customer follow-up, qualified candidate

Branch `fix/phoenix-song-december-20261218` builds on modernization
`76c1d10`; production remains `e408c99` pending the guarded rollout.
SQLite and PostgreSQL: 102 tests each (SQLite 2 declared skips);
Chromium EN/RU 12 viewport combinations with empty and synthetic filled
catalog, eight PDF/media combinations, migration 0009→0010 rehearsal,
check and migration drift: PASS. No real student data copied into local tests.
Owner has separately authorized publication and the required checks.
Production predecessor, image and 0009 migration match; guarded scoped
backup, original-data fingerprint, migration, installation and live HTTPS
remain required. Real iPhone/microphone are unverified separate checks.
See [qualification and rollback](phoenix-song/2026-12-18-customer-followup.md).

## 2026-11-30 — GS-MATERIAL-PREVIEW-20261130, published and verified

Selected owner request: uploaded PDFs should open separately, and all lesson
materials should be visibly represented inside the lesson, not just download rows.
Working branch: `modernization/phoenix-song-20261119`.
Current production: `e408c99c515e1d5ae159fe57c9c6bf3da5b7aae8`, published at 15:07:22 UTC.
Rollback predecessor: `672a7e6c227791f9c5974af9e11ca436e5535731`.
No changes to neighboring services or Family Connect are authorized by this task.

Implemented: safe inline MIME allowlist, explicit downloads, new-tab actions,
PDF/text frames, image previews, audio/video players and fallback file/link cards
in both languages, retaining all private-course access checks. No model migration
or dependency change. Source commit/push and remote SHA are verified; native-image
validation and installation passed. The server's historical Git HEAD is not the
deployed version and must not be reset over the installed sources.

Local Python 3.14 and isolated production-image Python 3.12: 94 tests each,
92 passed, 2 PostgreSQL-only concurrency tests skipped on SQLite.
Migration drift check passed. Chromium EN/RU at 320/390/768/1440 passed PDF
viewing, new-tab/download actions, media playback and overflow checks using only
synthetic files and a temporary database. All 18 installed files and private backup
checksums were verified; data fingerprints, environment and database container
were preserved. Only school web was restarted. HTTPS EN/RU public pages and the
published hashed stylesheet passed. Read-only authorized HEAD checks on an existing
lesson PDF confirmed inline/download headers; anonymous HTTPS access is denied and
the same file has no public private_media bypass. No document contents were read
or copied for this live check, and it made no database writes.

No requested implementation remains. Native mobile PDF/codec support and browser
PDF-download preferences remain client-dependent; Office/editor/archive formats
retain download cards. The publication receipt is a separate documentation commit,
not a newer runtime. See [release record](phoenix-song/2026-11-30-material-previews.md)
for the prepared, unexecuted rollback under `backups/material-previews-20261130/`.

## Previous completed task

## 2026-11-30 — GS-HOME-20261130, published and verified

Selected task: the owner's homepage corrections, not the Family Connect queue.
Working branch: `modernization/phoenix-song-20261119`.
Current production: `672a7e6c227791f9c5974af9e11ca436e5535731`, published at 14:10:58 UTC.
Rollback predecessor: `217284fb2fd4c5ca04f0ad5a32a90edf77470210`.
The server's historical Git HEAD is not its deployed source version.

Guitar first, Russian below, meaningful music/speech icon, bold brand name,
wider community block, latest-three published article ribbon, blog button,
embedded tuner, tuner/review navigation anchors, and Russian blog introduction
are implemented. Full author paragraphs and standalone tuner remain available.

Local Python 3.14 and isolated production-image Python 3.12: 88 tests each,
86 passed and 2 PostgreSQL-only concurrency checks skipped on SQLite.
Django check, migration drift check and synthetic tuner signal tests pass.
Chromium EN/RU at 320/390/768/1024/1280/1440 passes layout, anchors, article
links and tuner/metronome controls using a synthetic microphone, not real hardware.

The exact committed candidate passed the native-image suite; its source push and
remote SHA were verified. All 19 installed files and private backup checksums were
independently verified. Existing data in 24 tables, environment and PostgreSQL
container/start time were preserved. Only school web was stopped/restarted.
Public HTTPS passed the same 12 EN/RU viewport cases: the ribbon shows the latest
three of ten published articles; the one published review remains available.
No migration, image/dependency change or user-data modification was performed.
Private rollback: `backups/home-refresh-20261130/` on the school server.

No requested implementation remains. Real physical-microphone input is not tested;
Chromium used a synthetic device. Existing third-party article-cover hosts can be
slow; their availability is not guaranteed. The publication receipt and browser
readiness adjustment are a separate documentation/test commit, not a new runtime.
See [plan](PLAN.md) and [release record](phoenix-song/2026-11-30-home-refresh.md).
