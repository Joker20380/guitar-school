# Phoenix Song — current plan

## Current priority

## 2026-12-23 — GS-HOME-HYPHEN-20261223: COMPLETE, published

Owner requested the production homepage spelling correction:
`Онлайн занятия по всему миру` → `Онлайн-занятия по всему миру`.
Published 11:26:18 UTC as a one-file patch over production `b5498e5`.
Template compilation and public HTTPS RU/EN checks passed; only school web
restarted. No database, environment, dependency or other service changes.
[Receipt and rollback](phoenix-song/2026-12-23-home-hyphen.md).

## Previous completed priority

**GS-DECEMBER-20261218 — COMPLETE, published and checked.**

Owner authorized necessary checks and publication. Qualified source:
SQLite/PostgreSQL 102 tests, migration preservation rehearsal, Chromium
EN/RU empty and populated catalog plus PDF/media. Production source
`b5498e5` follows `e408c99`: 35 exact files, private backup/dump and checked
checksums, fingerprint-preserving migration 0010 of 24 old tables, school-only
restart and 12/12 HTTPS Chromium cases passed. Rollback preserves new DB activity.
Physical iPhone/microphone remain separate unverified checks. Do not start
unrelated queued work. See `docs/phoenix-song/2026-12-18-customer-followup.md`.

## Previous completed priority

**GS-MATERIAL-PREVIEW-20261130 — COMPLETE, published and verified.**

Production source: `e408c99c515e1d5ae159fe57c9c6bf3da5b7aae8`.

Dependencies: deployed source `672a7e6`, private file access/storage and the existing
EN/RU student-course page. Owner authorization is limited to the guitar-school
project on `186.246.51.201:/opt/apps/guitar-school`.

- [x] Open browser-supported materials inline with an explicit download action.
- [x] Show PDF/text/image previews, audio/video players and other-file/link cards.
- [x] Keep course access, private storage, safe MIME handling and separate tabs.
- [x] Run focused access/media tests and full suite; report skipped checks.
- [x] Verify actual PDF rendering, playback, new tabs/downloads and responsive cards.
- [x] Commit/push safe source and docs; verify exact remote SHA.
- [x] Test committed source in the native image; back up and install school only.
- [x] Verify installed bytes, preserved data and HTTPS; record rollback/runtime SHA.

Completion gate: genuine synthetic PDF visible in Chromium, no page overflow at
320/390/768/1440 in EN/RU, functional audio/video and download controls, denied
anonymous/expired/unpublished access, no public exposure of private files, no
external-document proxy, preserved data and a checked source rollback. Formats
without a native browser viewer retain a clearly labeled download card; mobile
PDF support and browser PDF preferences are not promised universally.
Do not start unrelated work after completion.

Gate passed: 92 passes/2 declared SQLite skips locally and in the native image,
eight EN/RU browser cases, 18 installed-file hashes, private backup checksums,
unchanged data fingerprints/environment/database container, live read-only PDF
header checks and protected anonymous HTTPS access. No migration/dependency or
user-data change; no claim of testing a real student's authenticated browser or
every mobile PDF implementation. Existing-file live verification used HEAD only.

## Previous completed priority

**GS-HOME-20261130 — COMPLETE, published and verified on 2026-11-30.**

Production source: `672a7e6c227791f9c5974af9e11ca436e5535731`.

Dependencies: production `217284f`, existing Django Article/Review models and
localized tuner; owner authorization on 2026-11-30 to edit and publish only
`186.246.51.201:/opt/apps/guitar-school`. Family Connect and other services are out of scope.

- [x] Preserve full author copy; put guitar above Russian and replace Aa/Аа.
- [x] Emphasize Phoenix Song in the directions introduction.
- [x] Widen community; show up to three latest published articles and blog button.
- [x] Reuse the localized tuner on the homepage; add tuner/review anchors.
- [x] Translate the Russian blog introduction; preserve English A9.
- [x] Test bilingual content, empty states, ordering, responsive layout and controls.
- [x] Commit/push safe source, tests and documentation; verify remote SHA.
- [x] Back up changed code/static and privately fingerprint data; install only school code.
- [x] Verify exact deployed bytes and public HTTPS EN/RU; record rollback and runtime SHA.

Completion gate: focused regression tests plus existing suite, explicit skip
reporting, six viewport sizes, no clipped page or broken anchor, synthetic-mic
start/stop, no real submissions or fabricated public articles/reviews, exact
deployed-source readback, data-preserving rollback and remote branch verification.
An empty/fewer-than-three public blog shows only available content, never placeholders
presented as real publications. No unrelated queue item starts automatically.

Gate passed: 19 installed-file hashes, unchanged 24-table fingerprints, unchanged
database container/environment, private backup checksum verification, and 12 live
EN/RU viewport cases. Physical microphone remains a manual hardware check; slow
third-party article-cover loading is an existing external dependency, not a claimed fix.
