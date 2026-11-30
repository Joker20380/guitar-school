# Phoenix Song — current plan

## Current priority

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
