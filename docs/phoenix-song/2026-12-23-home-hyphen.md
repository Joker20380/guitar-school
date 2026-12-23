# GS-HOME-HYPHEN-20261223

Published 2026-12-23 at 11:26:18 UTC. Exact one-hyphen change in
`templates/home.html`; English caption unchanged. Base production source remains
`b5498e58880b86fbf9d591788b7a70a8189ac1ad` plus this scoped template patch;
the base deployment marker is retained and is not a full-tree identity for this patch.
Source branch: `fix/phoenix-song-december-20261218`.
The earlier local modernization checkout was stale; December production has its
own branch. No stale template was installed.

Prestate template SHA-256:
`c3ad32697999dad851dc488f57cc5dcf167872128dbc1dfbacaaa5a3e1464662`.
Installed template SHA-256:
`0e934e707c69bc6fd8627b799ee00d8129df4ee8e29e3afe8fb1f51487609670`.
Prestate hash matched the December source; guarded replacement occurred once.
Django compiled the template successfully; school web alone restarted.
Public HTTPS returned 200 and the exact corrected Russian caption using
`phoenix_songs_language=ru`; English retained `Online lessons worldwide`.
No broader regression suite was required for a single text-character correction.
No remaining checks for this spelling task; no unrelated task is selected.

Private server backup: `/opt/apps/guitar-school/backups/home-hyphen-20261223/`.
It contains `home.html`, `deployment-before.json` and `receipt.json`.
Rollback, if needed: first verify there are no newer template edits, restore only
that saved home.html to templates/home.html and restart only school web with
`docker compose restart web`. Do not restore the database or older application tree.
No rollback was performed. Database, uploaded files and other services unchanged.
