# Phoenix Song — current status

## 2026-11-30 — GS-HOME-20261130, source qualified; publication pending

Selected task: the owner's homepage corrections, not the Family Connect queue.
Working branch: `modernization/phoenix-song-20261119`.
Production baseline: `217284fb2fd4c5ca04f0ad5a32a90edf77470210`, published 2026-11-19.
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

Remaining: source commit/push, exact-byte native qualification, private rollback
snapshot, code-only installation, public HTTPS checks and publication receipt.
No migration, dependency change or change to user data is required.
See [plan](PLAN.md) and [release record](phoenix-song/2026-11-30-home-refresh.md).
