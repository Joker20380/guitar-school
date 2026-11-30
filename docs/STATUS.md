# Phoenix Song — current status

## 2026-11-30 — GS-MATERIAL-PREVIEW-20261130, in progress

Selected owner request: uploaded PDFs should open separately, and all lesson
materials should be visibly represented inside the lesson, not just download rows.
Working branch: `modernization/phoenix-song-20261119`.
Current production remains `672a7e6c227791f9c5974af9e11ca436e5535731` until installation.
No changes to neighboring services or Family Connect are authorized by this task.

Implemented: safe inline MIME allowlist, explicit downloads, new-tab actions,
PDF/text frames, image previews, audio/video players and fallback file/link cards
in both languages, retaining all private-course access checks. No model migration
or dependency change. Source publication, native-image validation and installation
are pending; the predecessor is not to be reset to the server's historical Git HEAD.

Local suite: 94 tests, 92 passed, 2 PostgreSQL-only concurrency tests skipped.
Migration drift check passed. Chromium EN/RU at 320/390/768/1440 passed PDF
viewing, new-tab/download actions, media playback and overflow checks using only
synthetic files and a temporary database. Rollback and exact installation evidence
will be recorded in [release record](phoenix-song/2026-11-30-material-previews.md).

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
