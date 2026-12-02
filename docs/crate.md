# Crate identity repair

`stems` writes STEM siblings. [music_migration](https://github.com/ixamal/music_migration) remaps Traktor/Rekordbox after files move. **This package** started as identity repair in `~/Music/stems_audio` and grew into the Music.app crate toolkit: relink, pull a migration home, promote leftover genres, drop ghosts, un-break WAVs, STEMIT.

Audio never enters git. Reports and lookup cache: `~/local_tools/crate/`. Steal the ideas: README *Crate toolkit*. Do not copy our `/Users` paths.

## Cascade (every family)

1. **Filename** — `Artist - Title` or `Artist - Album - Title`, junk stripped. `Artist _ Title` and `Artist | Title` only when the left side is ≤4 words.
2. **Tags** — mix-file tags only; ignore role-file `instrumental` / `vocals`.
3. **iTunes + Deezer** — title + duration (or both catalogs agree). Mashups, clips, and mixes ≥20 min stay out.
4. **MusicBrainz** — fill album only when artist is already known.
5. **Ollama** — `127.0.0.1:11434` JSON. Default `qwen2.5:7b`. Coder models are skipped. Artist must appear in the filename.
6. **`Compilations/Mashups/Miscellaneous/`** — leftover bucket after lookup. Never `Unknown Artist` / `Unknown Album`. Scan still starts from `_outliers/Inbox/`.

No skips. Families (mix + stem + vocals/instrumental) always move together.

Mashups: `Compilations/Mashups/{Artist}/`. Also moves `{Artist}/Mashups/` and placeholder albums (`Unknown Album`, `_ album title goes here _`). Artist description is the parent folder name.

## Commands

```bash
cd ~/github/ixamal/ix
cd crate && PYTHONPATH=. python3 -m unittest tests.test_identify tests.test_stemit -q
cd ~/github/ixamal/ix
PYTHONPATH=crate python3 -m ix_crate unknown-album            # dry-run + lookups
PYTHONPATH=crate python3 -m ix_crate unknown-album --offline  # filename/tags only
PYTHONPATH=crate python3 -m ix_crate unknown-album --execute  # after you read the report
PYTHONPATH=crate python3 -m ix_crate outliers                 # re-ID _outliers/Inbox (dry-run)
PYTHONPATH=crate python3 -m ix_crate outliers --execute       # after you read the outliers report
PYTHONPATH=crate python3 -m ix_crate mashups                  # Compilations/Mashups dry-run
PYTHONPATH=crate python3 -m ix_crate mashups --execute
PYTHONPATH=crate python3 -m ix_crate music-dupes              # Music.app same-file rows (dry-run + HUD)
PYTHONPATH=crate python3 -m ix_crate music-dupes --execute    # drop extra library rows; file stays
PYTHONPATH=crate python3 -m ix_crate music-repair             # Locate ! rows (dry-run + HUD)
PYTHONPATH=crate python3 -m ix_crate music-repair --execute   # set location + fill empty identity/genre
PYTHONPATH=crate python3 -m ix_crate music-reconcile          # relink ! rows from the iTunes XML (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-reconcile --execute
PYTHONPATH=crate python3 -m ix_crate music-genre              # promote 'EDM, X' → 'X' (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-genre --execute    # write file tags + Music.app genre
PYTHONPATH=crate python3 -m ix_crate music-genre --xml        # fill empty rekordbox Genre from Traktor + Music XML (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-genre --xml --execute
PYTHONPATH=crate python3 -m ix_crate music-playlist          # refill a Music.app playlist from Downloads filenames
PYTHONPATH=crate python3 -m ix_crate music-playlist --execute
PYTHONPATH=crate python3 -m ix_crate music-replicants         # same recording, two filenames (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-replicants --execute
PYTHONPATH=crate python3 -m ix_crate music-cull               # drop ! / missing / unreadable rows (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-cull --execute
PYTHONPATH=crate python3 -m ix_crate music-organize           # disk names from Music.app metadata (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-organize --playlist Fix
PYTHONPATH=crate python3 -m ix_crate music-organize --execute
PYTHONPATH=crate python3 -m ix_crate riff-repair              # restore ID3-headed WAV, drop (2)/(3) twins (dry-run)
PYTHONPATH=crate python3 -m ix_crate riff-repair --execute
PYTHONPATH=crate python3 -m ix_crate consolidate SOURCE       # pull audio back into ~/Music (dry-run + HUD)
PYTHONPATH=crate python3 -m ix_crate consolidate SOURCE --execute
PYTHONPATH=crate python3 -m ix_crate music-fix                # playlist Fix identity (dry-run + HUD)
PYTHONPATH=crate python3 -m ix_crate music-fix --execute      # write file tags + Music.app artist/album/genre
PYTHONPATH=crate python3 -m ix_crate music-fix --library-va   # library Various Artists (dry-run)
PYTHONPATH=crate python3 -m ix_crate music-fix --library-va --execute
PYTHONPATH=crate python3 -m ix_crate stemit --sync-playlists
PYTHONPATH=crate python3 -m ix_crate stemit --sync-playlists --execute
PYTHONPATH=crate python3 -m ix_crate stemit --fix-role-titles
PYTHONPATH=crate python3 -m ix_crate stemit --fix-role-titles --execute
PYTHONPATH=crate python3 -m ix_crate stemit --fix-role-titles --nml --execute
PYTHONPATH=crate python3 -m ix_crate stemit --fix-industry-artists
PYTHONPATH=crate python3 -m ix_crate stemit --fix-industry-artists --execute
PYTHONPATH=crate python3 -m ix_crate stemit --fix-titles
PYTHONPATH=crate python3 -m ix_crate stemit --fix-titles --execute
PYTHONPATH=crate python3 -m ix_crate stemit --genres
PYTHONPATH=crate python3 -m ix_crate stemit --genres --execute
PYTHONPATH=crate python3 -m ix_crate stemit --dedupe
PYTHONPATH=crate python3 -m ix_crate stemit --dedupe --execute
PYTHONPATH=crate python3 -m ix_crate stemit --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate stemit --playlist "Never Forget 50th v01" --execute
PYTHONPATH=crate python3 -m ix_crate stemit --genre Rock --limit 100
PYTHONPATH=crate python3 -m ix_crate stemit --genre Rock --limit 100 --execute
PYTHONPATH=crate python3 -m ix_crate stemit --genre Rock --offset 100 --limit 100 --execute
PYTHONPATH=crate python3 -m ix_crate traktor-nml
PYTHONPATH=crate python3 -m ix_crate traktor-nml --execute
PYTHONPATH=crate python3 -m ix_crate crates --from music --to xml --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate crates --from music --to xml --playlist "Never Forget 50th v01" --execute
PYTHONPATH=crate python3 -m ix_crate crates --from nml --to xml --playlist "Humid chills"
PYTHONPATH=crate python3 -m ix_crate crates --from xml --to music --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate favorites
PYTHONPATH=crate python3 -m ix_crate favorites --execute
PYTHONPATH=crate python3 -m ix_crate favorites --execute --playlists
PYTHONPATH=crate python3 -m ix_crate favorites --execute --snapshot
PYTHONPATH=crate python3 -m ix_crate dj-set-remaster-release --path ~/REC.aiff
PYTHONPATH=crate python3 -m ix_crate dj-set-remaster-release --path ~/REC.aiff --preset standard_plus --dest ~/REC_remastered.wav --execute
```

## After this dump

Unknown Album, mashups, and Inbox are executed. `_outliers` is gone. Unidentified leftovers: `Compilations/Mashups/Miscellaneous/`.

1. Traktor remapped. Path-stable crate confirmed (TODO 3).
2. Genre pass done (TODO 4): owned `Media.localized` tags + Music.app library.

Do not casually move Apple Music `Media.localized`. The named mover is `music-organize` (dry-run first; remap Traktor / Rekordbox after). In-place genre on owned `.mp3`/`.m4a` was TODO 4 only. Never commit `/Users/<name>/` paths.

## Music.app media folder

Copy-on-add is the default and it works. Drag Beatport / Traxsource files onto Music.app.

The library media folder is `~/Music/Music/Media.localized`. The DJ crate already lives as **Artist / Album** folders at that root (Traktor and Rekordbox point there). New copies from Music.app go into a real subdirectory:

`Media.localized/Music/Artist/Album/file`

Do **not** turn `Media.localized/Music` into a symlink to `.`. That leftover iTunes loop made drag-and-drop fail with **Attempting to copy to the disk “Data” failed. A duplicate file name was specified.** (“Data” is the APFS user volume, not a second disk.) Replaced with a real `Music/` folder 2026-09-03; Traxsource drag-and-drop confirmed.

Removing the loop had a cost that was not caught the same day. 7,110 rows had been written while it existed, so they record `Media.localized/Music/Artist/...` for a file that actually sits at `Media.localized/Artist/...`. The loop made both spellings resolve; a real folder does not. 5,368 rows went to **!** immediately. `music-reconcile` repaired them by pointing each row at the real path, so the library no longer depends on the loop existing.

Leave **Sync Library** Off. Leave **Keep Music Media folder organized** Off — that switch would dump the artist-root crate into `Music/` and break the path-stable Traktor / Rekordbox crate. `music-organize` is how files get Artist / Album / `NN Title` names without hoisting. Do not hoist new `Music/` files up onto the artist-root crate. Do not delete `Music/` to “flatten” the library. `music-repair` indexes both trees and skips `Music/` as an artist name.

## music-reconcile

`music-repair` matches a dead row by artist/title against what is on disk, which only lands when the title is unique. `music-reconcile` starts from `Media.localized/iTunes Music Library.xml` instead: it records **persistent ID → path**, and the live library still uses those same IDs. That turns a guess into an exact per-row lookup.

For each row Music.app reports as `missing value`, in order:

1. the path the XML recorded, if that file is still there
2. the same path with the `Music/` container removed (the symlink fallout above)
3. the same path rebased onto a backup `Media.localized` root (`--external`)
4. artist/title match over a wider external tree (`--external-scan`)

A candidate is only used when no live row already holds it, so a relink can never mint a duplicate. Rows whose file is already claimed are reported as `duplicate_rows` and left for `music-dupes`.

Two things about reading the library that cost a day:

- Read `location` in **bulk** (`location of file tracks i thru j`). The per-track form inside a repeat fails to coerce on this library and reports every row as dead — that is where the bogus "14,127 missing" first came from.
- Relinking **reorders** `library playlist 1`, so a position captured during the scan goes stale mid-run. Each write re-checks the persistent ID at that index and skips on mismatch, and `--passes` re-scans until it converges. The first single-pass run relinked 7,580 and skipped 5,536 purely from drift.

```bash
PYTHONPATH=crate python3 -m ix_crate music-reconcile            # dry-run
PYTHONPATH=crate python3 -m ix_crate music-reconcile --execute  # relink, re-scanning until stable
PYTHONPATH=crate python3 -m ix_crate music-reconcile \
  --external     "/Volumes/<drive>/MIGRATION_MASTER/Music/Music/Media.localized" \
  --external-scan "/Volumes/<drive>/MIGRATION_MASTER/Music"
```

2026-09-03: **8,748 → 21,850** rows holding a file (13,102 relinked, 7,748 at their recorded path, 5,368 hoisted out of `Music/`). Then `consolidate` brought the crate back local and a second pass with `--external-scan ~/Music/Music/Media.localized` relinked 291 more.

**22,173 of 22,873 rows now resolve, all under `~/Music`. No row points at `/Volumes`.** After `music-genre` and `music-replicants` (2026-09-04): **22,251** file tracks. After Terrarum recover + `music-cull`: **21,824** file tracks, **0** leftover `!` / unreadable rows. No leftover `EDM,` genre.

Never relink to a removable volume. Those rows go **!** again the moment it unmounts. Copy in first with `consolidate`, then relink against the local tree.

## consolidate

An earlier migration moved audio out of `~` onto Terrarum. That is the root cause of the library rows with no file, and the reason the crate has to be pulled back rather than merely relinked.

`consolidate` walks a source tree, drops what is already held locally, and files the rest under `~/Music` as **Artist / Album**.

**Tags decide the destination, not source paths.** The exFAT copy truncated long filenames and rewrote `/` as `_` (`08 Head Affect _ Afrochrome [Gent.mp3`), so the source layout cannot be trusted, but the tags survived. Untagged audio falls back to the folders around it, ignoring containers that say nothing about who made it (`Desktop`, `Documents`, `Downloads`, `Library`, `CloudStorage`). Separator output named for the role alone (`vocals.wav`) is routed to `stems_audio` keeping its project folder as the album — otherwise thousands of identically named files pile into one directory.

Duplicate test is exact byte size plus normalized title, confirmed by hashing the leading 4MB only when a pair ties. Size alone collides across encodes of the same length, title alone collides across compilations. Both the tag title and the filename title count, because truncation makes them disagree. iTunes names a second copy `Track 1.m4a`; that trailing marker is stripped from the title key so a held track is not copied in again.

Copy only. Sources are never moved or deleted, existing files are never overwritten, a colliding name gets a numbered suffix, and each file lands via a size-checked `.partial`. A run is repeatable and safe to interrupt.

```bash
PYTHONPATH=crate python3 -m ix_crate consolidate "/Volumes/<drive>/<path>" --index-cache ~/local_tools/crate/local-audio-index.json
PYTHONPATH=crate python3 -m ix_crate consolidate "/Volumes/<drive>/<path>" --index-cache ~/local_tools/crate/local-audio-index.json --execute
```

`--index-cache` is worth passing. Reading tags across the whole local library takes about half an hour, and the cache makes it reusable — but **delete it after copying**, or the next run will still believe the new files are absent.

2026-09-03: 26,640 scanned, 790 already held, **22,457 copied (273 GB)**. The run then stopped: Terrarum unmounted mid-copy and the remaining 3,393 all failed on a vanished source. `consolidate` now tells a lost volume apart from one unreadable file and stops on the first rather than reporting one problem 3,393 times.

## music-genre

The 2026-08-30 genre pass cleared `EDM, …` from the crate. Consolidating the migration drive brought the spelling back on tracks that had never been through that pass.

`music-genre` uses `clean_genre`: leading `EDM,` then House comma compounds (`EDM, House, Deep` → Deep House), Accapella spelling, Hip-Hop → Hip Hop. Music.app does **not** re-read file tags, so the default write is two-layer: mutagen on owned `.mp3` / `.m4a` (never `.m4p` or WAV/AIFF), then AppleScript `set genre` on the library row. `--xml` patches `TRACK Genre` on `~/Music/PioneerDJ/rekordbox.xml` the same way (quit Rekordbox first; reload the `<>` xml crate). `--passes` re-scans Music.app because editing a row can reorder `library playlist 1`. Click off a stale genre selection in the column browser after a Music.app run.

```bash
PYTHONPATH=crate python3 -m ix_crate music-genre
PYTHONPATH=crate python3 -m ix_crate music-genre --execute
PYTHONPATH=crate python3 -m ix_crate music-genre --xml
PYTHONPATH=crate python3 -m ix_crate music-genre --xml --execute
```

2026-09-04: **229** rows (182 `EDM, House` → `House`, 23 Ambient, 20 Electronica, 4 `House, Deep`). File tags 229, library rows 229, leftover `EDM*`: **0**.

Same day, after the Terrarum recover: **66** more (42 House, 13 Electronica, 9 Ambient, 1 `House, Deep`, 1 `Electronica / Downtempo`). Those copies still wore the old prefix; Music.app showed it when the rows came back. Leftover `EDM*`: **0**.

## music-replicants

`music-dupes` groups rows by path. It cannot see the other shape: two rows, two files, identical audio. iTunes writes a second copy as `Track 1.m4a`, and `consolidate` added more of those until the title key learned the marker.

`music-replicants` groups by artist/album/title, then compares **decoded** audio (ffmpeg mono 22 kHz MD5). Tag bytes on a re-saved `.m4a` differ while the recording does not; a raw-byte test called hundreds of real twins distinct. DRM that will not decode falls back to leading bytes. A group that disagrees is left alone — alternate takes share a title legitimately. Playlist membership wins the keeper so a crate slot is never emptied. Deleting an extra row may bin that row's own file; the kept copy is re-checked after every delete and the run stops if it vanished.

```bash
PYTHONPATH=crate python3 -m ix_crate music-replicants
PYTHONPATH=crate python3 -m ix_crate music-replicants --execute
```

2026-09-04: **476** extra rows dropped (decoded-audio twins) plus **146** same-file extras via `music-dupes`. Remaining same-title groups are different audio (left). The dead `!` rows next to them were later culled.

## music-cull

Terrarum `MIGRATION_MASTER` has been searched. Rows that are still `!` and not on that drive stay off the hunt. `music-cull` drops the Music.app row when the location is empty, the path is not a file, or the file is unreadable (empty, or a WAV/AIFF that no longer starts with RIFF/FORM). Valid files stay. `.m4p` purchases stay even if ffmpeg cannot decode them. Dry-run is the default.

```bash
PYTHONPATH=crate python3 -m ix_crate music-cull
PYTHONPATH=crate python3 -m ix_crate music-cull --execute
```

2026-09-04: **425** rows dropped (424 empty location, 1 leftover `.itlp`). **0** corrupt WAV/AIFF on disk. Library **21,824** file tracks, leftover drop **0**. What is not on Terrarum is a later hunt, not a Music.app ghost.

## music-organize

`music-fix` writes artist / album / title into Music.app. It does not rename the file. That is why Songs can say Moby / Play / Honey while `ls` still shows `Track 01.m4a`. DJ software and a zsh listing see the disc name.

`music-organize` is file management for that gap. Music.app metadata is the source of truth:

* folder = album artist (else artist) / album (or `Singles`)
* file = `NN Title` when the library has a track number, else `Title`
* stay in the tree you already live in (`Media.localized/Artist/…` or `Media.localized/Music/Artist/…`). Never hoist.
* a real filename stays (Beatport `Artist - Title` is only *moved* if the folder is wrong)
* `Track 01` is renamed only when Music.app already has a real title. No metadata, no rename.
* never overwrite, never touch `.stem.m4a` / `.m4p`
* a cut already under `Compilations/` stays there unless Music.app has a real album artist (the DJ). Track artist alone must not explode a mix CD.
* a Compilations / Various Artists album that would split across dest artists stays put.
* folder moves inside `Media.localized/Music/` do not stick. Music.app restores the old path and deletes the dest. Artist-root crate can move; copy-on-add then pulls those files into `Music/`.

Keep **Keep Music Media folder organized** Off. That switch would reshuffle the artist-root crate into `Music/` and break path-stable Traktor / Rekordbox. This command organizes in place and writes `remaps[]` in `~/local_tools/crate/reports/music-organize-*.json` for [music_migration](https://github.com/ixamal/music_migration).

`--placeholders-only` renames `Track 01` junk and leaves folder-only moves. Playlist `Fix` is gone. Dry-run the library first.

```bash
PYTHONPATH=crate python3 -m ix_crate music-organize
PYTHONPATH=crate python3 -m ix_crate music-organize --placeholders-only
PYTHONPATH=crate python3 -m ix_crate music-organize --placeholders-only --execute
```

2026-09-06: first dry-run wanted **6,818** folder moves — mostly `Compilations/` → per-cut track artist (would smash GU / mix CDs). Compilations stay unless album artist is the DJ; split compilations stay together. **17** `Track 01` files renamed (`--placeholders-only`). Second pass: **606** artist-root tracks now play from `Media.localized/Music/Artist/Album` (copy-on-add). **472** files already in the `Music/` tree did not move — Music.app restores that path if you rename out of it. All **1,078** Songs rows still have a file (`location as alias`). Report `~/local_tools/crate/reports/music-organize-20260906T183808Z.json`. Remaps for the 606: Rekordbox XML **539** + Collection **38** applied 2026-09-06. Traktor **561** wait in `~/local_tools/crate/reports/collection.nml.organize-606` (quit Traktor before swapping). Leftover junk with tags/filename identity: **51** added to Music.app.

## riff-repair

`music-fix` / EasyID3 wrote `ID3` onto `.wav` files. That is where `RIFF` belongs, so Music.app and ffmpeg refuse the file (*invalid start code ID3[3]*). `consolidate` then copied the still-valid Terrarum original in as `Track (2).wav` (and later `(3)`) because the bloated corrupt file no longer matched on size.

`riff-repair` walks a folder (default `Media.localized`, recursive), groups `Name.wav` / `Name (2).wav`, keeps the unnumbered name, copies a valid RIFF (local sibling or `--source`) over the corrupt keeper, and deletes extras only when decoded audio matches. Music.app rows that pointed at a deleted `(2)` / `(3)` are relinked to the keeper. Dry-run is the default. The tag writers now skip WAV/AIFF entirely (`RIFF_NO_ID3`).

```bash
PYTHONPATH=crate python3 -m ix_crate riff-repair
PYTHONPATH=crate python3 -m ix_crate riff-repair --execute
```

2026-09-04: library-wide pass on `Media.localized` — **699** `.wav`, all `RIFF`, **0** ID3-headed leftovers, **0** leftover `(2)` / `(3)` groups.

## STEMIT

STEMIT folder-droplet product spec (macOS `.app`, not in git yet): [stems `docs/APP_DEV.md`](https://github.com/ixamal/stems/blob/main/docs/APP_DEV.md) (local clone: `~/github/ixamal/stems/docs/APP_DEV.md`).

Name for the local stem factory job: Music.app playlist → hardlink the mix into `~/Music/stems_audio/Artist/Album/` → [ixamal/stems](https://github.com/ixamal/stems) `py.exec.separate` as the RUNBOOK does (`PATH` = stems `.venv/bin` first, then that venv’s `python -m py.exec.separate`). Mel vocals/instrumental + `{name}.stem.m4a`. Aqua HUD is `py.utils.progress`. Homebrew Python 3.12 `.venv` in the stems repo. ~3.8 min/track. `audio-separator` lives in that venv — do not call the factory with system PATH.

Never write Apple Music. Acapellas stay in `stems_audio`. A FairPlay file (`drms` in the m4a header) skips as `apple drm` — the separator cannot decode it. Anything over 45 min (Music.app duration) skips as `mix set over 45 min`: DJ sets are not mined for samples, take 45–100 min each, and the longest ones get killed for memory (`-9`). `--sync-playlists` works in any state — factory or not. It first runs stems ``py.exec.extract_stems --inplace --dot`` on every ``.stem.m4a`` (``Title.drums.m4a`` etc.; skips stream 4 when `` - vocals.m4a`` already exists), then walks ``stems_audio`` and rewrites Traktor + Rekordbox crates **Mixes / Stems / Acapellas / Instrumentals**. **STEMIT/Genres/&lt;Genre&gt;** keeps those four and adds **Tracks** → vocals / drums / bass / other for Traktor remix decks. Mixes is the hardlink / parallel original. Files not yet in the collection get a location row so the crate exists before Import / Analyze. Analyze stays in-app. `--fix-role-titles` writes a real title onto factory `.mp3` / `.m4a` pairs whose tag is `vocals` / `instrumental` (filename, mix sibling, or IndustryStems folder — not MusicBrainz). Never mutagen-write `.wav` or `.stem.m4a`. After tags: quit Traktor, `--fix-role-titles --nml --execute`. Rekordbox STEMIT folders follow `stemit --genres --execute` into `rekordbox.xml`. Cues and grids on new rows wait for in-app Analyze. `--fix-industry-artists` fills artist on Industry Stems packs from the crate (then iTunes leftovers), patches Traktor NML ARTIST (never WAV tags), and keeps one STEMIT playlist row per identity. `--genres` applies the same `EDM, …` / `House, …` cleanup as `music-genre` to STEMIT NML INFO GENRE (keepers plus leftover collection rows), then rebuilds `STEMIT/Genres/<Genre>/{Mixes,Stems,Acapellas,Instrumentals}` from crate keepers. `--genres --execute` promotes that tree into `rekordbox.xml` (NML stays unless `--nml`). Quit Rekordbox first. Refresh or drag STEMIT from the XML crate in Rekordbox. Safe to re-run after adds or copies. Never mutagen-writes `.wav` / `.stem.m4a`. `--dedupe` then deletes confirmed copies from Finder (Mashups dumps, Unknown Album, same-audio twins) and rebuilds crates. Unique mashups and Industry Stems WAV packs stay. Never ffmpeg-decode `.stem.m4a`. Specimens: `docs/examples/stemit-industry-artists.py`, `docs/examples/music-set-industry-artist.applescript`. `traktor-nml` drops duplicate playlist PRIMARYKEYs, copies sibling COVERARTID when the Coverart cache file exists, and drops Finder `(2)` copies when mutagen length matches and decoded audio is identical, then rewrites STEMIT crates from disk. Mix / stem / vocals / instrumental are four files, not copies. Never stem **Acapella**. Skip if that dest already has `{name}.stem.m4a`. Dry-run unless `--execute`. Queue m3u + reports: `~/local_tools/crate/` (off git).

The mix is a **hardlink**, not a copy: one set of bytes, two paths (Apple Music + `stems_audio`). Deleting the `stems_audio` name never deletes the Apple Music file.

First run, 2026-09-03 — Music playlist `Never Forget 50th v01`, **21 tracks**: 21 `.stem.m4a`, 20 full Rekordbox pairs, 42/42 factory writes, **0 fail**, 1.50 GB, **78 min** (3.7 min/track, ~38 s per audio minute). Lords Of Acid *Undress and Possess* hit `we found none` — Mel found no separable vocal, so **both** pair files dropped and the container still muxed. That is correct: the mix already is the instrumental.

**2026-09-24 — Rock genre batch done.** `--genre Rock` pages + catch-up finished. FairPlay `drms` skips as `apple drm`. Off the open TODO ([milestone 12](https://github.com/ixamal/ix/milestone/12)). Library conversion ≈ **23%** of `MUSIC/GENRES` (**3,691** mixes / **15,881** genre-crate files). Daily playlist refresh is **CRATER** (never the factory).

The shell can look like it ran for hours after the batch ends — the Aqua HUD stays open until **Close**. Read `summary.wall_s_total` in the run JSON for real time, not shell elapsed.

`music-dupes` only deletes extra Music.app *rows* that share one existing file. It does not unlink audio. If a delete would trash the file, it restores from Trash and stops.

`music-repair` relinks Songs rows with no file (the Locate / ! mark) to a unique match under Media.localized. It does not move Apple Music files. Empty artist/album/title uses the crate cascade. Empty genre uses iTunes only.

`music-fix` fills identity on a playlist (default `Fix`). Default is **aggressive**: Chromaprint/AcoustID, duration-matched iTunes or Deezer, MusicBrainz length match, then **Shazam** (`shazamio` in `~/local_tools/crate/shazam-venv`; optional `songrec`) for cuts catalogs missed. Unidentified leftovers stay as they are — crate does **not** salvage them as Various Artists. `--library-va` scans the library artist instead of a playlist. `--strict` is dual-catalog only. Gaps only unless `--all`. Cream Live album stays. Dump folders become `Singles` when a real artist is found. Hits write album artist and clear the compilation flag so Apple Music files them under the artist, not Various Artists. In-place tags on owned audio. Disk names are `music-organize`, not this command. The crate CLI never Discogs-blasts.

`music-playlist` refills a Music.app user playlist from download filenames (Beatport `123_Title_(Mix).mp3` and `Artist - Title.mp3` in `~/Downloads` plus `beatport_tracks_*`). It matches existing Songs rows under `Media.localized`. It does **not** copy Downloads in, and it does not add a second library row. After a reorg empties a playlist (STEMIT / organize), refill from the download list rather than dragging files again. 2026-09-08: **Never Forget 50th v01** 21/21.

```bash
PYTHONPATH=crate python3 -m ix_crate music-playlist --playlist "Never Forget 50th v01" --from ~/Downloads
PYTHONPATH=crate python3 -m ix_crate music-playlist --playlist "Never Forget 50th v01" --from ~/Downloads --execute
```

## crates (Music ↔ Traktor ↔ Rekordbox)

Playlist membership only. Cues, energy, comments, beatgrids, and Mixed in Key fields stay on existing collection rows. Match is the file: resolved path, or the other hardlink (Apple Music mix ↔ `stems_audio` mix). Files that exist on disk but are not yet in the dest collection get a **Location** row (Name / Artist / path) so Rekordbox and Traktor can import and analyze — that is how empty MUSIC crates like DJ Sets fill. Skip `.m4p` and missing files. Never a stub without a file (0.00 BPM). `--no-ingest` is the old skip-only behavior.

STEMIT stays `stemit --genres`. Cues and grids on tracks Rekordbox does not already have wait for in-app Analyze.

```
Music.app  --crates-->  rekordbox.xml/MUSIC/…
Traktor NML --crates-->  rekordbox.xml/TRAKTOR/…
rekordbox.xml/MUSIC/…  --crates-->  Music.app or NML/MUSIC/…
```

`--from` / `--to` are `music`, `nml`, `xml`. Default is Music → xml. `--playlist` (repeatable) or `--all` (every user playlist except STEMIT, smart lists, library lists). Dry-run default.

Quit Rekordbox for `--to xml`. Quit Traktor for `--to nml`. Music.app must be open for `--from music` / `--to music`. Reload the xml sidecar (`<>`). Do not File → Import Collection. If Rekordbox asks to load tags over existing tracks: **Don't ask again + No**.

```bash
PYTHONPATH=crate python3 -m ix_crate crates --from music --to xml --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate crates --from music --to xml --playlist "Never Forget 50th v01" --execute
PYTHONPATH=crate python3 -m ix_crate crates --from nml --to xml --playlist "Humid chills"
PYTHONPATH=crate python3 -m ix_crate crates --from xml --to music --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate crates --from music --to nml --playlist "Never Forget 50th v01"
PYTHONPATH=crate python3 -m ix_crate crates --from nml --to music --playlist "Humid chills"
```

`--to music` needs Share iTunes Library XML so crate can map path → persistent ID (`Media.localized/iTunes Music Library.xml`).

2026-09-08 `--from music --to xml --all --execute`: **107** playlists (House 14, Origin Stories 90, three root). **5,131** matched. Rekordbox imported MUSIC; David playing. Import skipped 21 files (16 missing, 4 `.m4p`). How/why for the night: `docs/TODO.md` item 38.

2026-09-10 ingest: Music → NML + xml **111** playlists. **DJ Sets 0 → 230** (6 `.m4p` skipped). MUSIC empties **28 → 5**. IndustryStems **209/209**, xml/NML artist **0**. Analyze new rows in-app. TODO **39**.

## CRATER (daily celestial crate pass)

**CRATER** is the one daily command: play harvest + `MUSIC/GENRES` + `MUSIC/ACAPELLAS` + STEMIT four crates + `STEMIT/Genres`, then Music.app user playlists when Music is open. Never runs the stem factory. Never writes Apple Music media.

```bash
PYTHONPATH=crate python3 -m ix_crate crater
PYTHONPATH=crate python3 -m ix_crate crater --execute
# LaunchAgent / log-only (no Tk, no iPhone JSON):
PYTHONPATH=crate python3 -m ix_crate crater --execute --plain
```

**CRATER HUD (same stack as BABYLON).** `--execute` from a Terminal opens stems **ProgressPanel** titled **CRATER**, tees every phase subprocess to the window and stdout (`=== phase N/M: stemit-sync ===`), writes RunLogger JSON under `stems/log/*ix.crate.crater*`, and updates **`babylon-status.json`** on iCloud (title **CRATER**) once a minute. STEMIT extract runs with **`--no-gui`** so you do not get a second STEMS window. **`--plain`** or **`--no-gui`** keeps the old linear pass (nightly `crater-nightly.sh` uses `--plain`).

Nightly 5:00: `docs/examples/crater-nightly.sh` + `ai.ixamal.crater.plist`. Quit Traktor for NML; quit Rekordbox for xml. `favorites-nightly.sh` still works as a thin wrapper to CRATER.

End to end: `docs/examples/stemit-crater.sh` opens Music, stems the next `BUDGET` tracks (default 200) via `ix_crate stemit-chain`, asks Traktor and Rekordbox to quit, then runs CRATER with `--skip-follow`. `SKIP_STEMIT=1` is CRATER only. `FOLLOW=1` adds MusicBrainz and Shazam. `HYGIENE=1` runs `docs/examples/library-hygiene.sh` first (Music relink + `music-genre`, then xml genre + `xml-prune` + CRATER). A factory failure still continues into CRATER. NML and `rekordbox.xml` are replaced with `xml_io.write_tree` (temp file, then rename). A reboot during an older in-place write left `rekordbox.xml` truncated on 2026-10-02; CRATER now stops and names `rekordbox.xml.prune.bak` instead of parsing that file.

**BABYLON** (`docs/examples/babylon.sh` → `python3 -m ix_crate babylon --execute`) is the daily uber macro. From a **Terminal**, the script stays **attached** by default and uses stems **`.venv` Python** for the **RunLogger / Tk HUD**. After hygiene it **AppleScript-quits** Rekordbox and Traktor (**Traktor Pro 4** included) before STEMIT and CRATER deck writes (click through save dialogs). Optional `BABYLON_CONFIRM_DECK_QUIT=1` for a `[y/N]` prompt first. `BABYLON_DETACH=1` for a background log-only job. full library hygiene then CRATER (Mixed In Key mashup playlists, GENRES/ACAPELLAS, STEMIT crates, samples/remix). Default **`BUDGET=0`** (no stem factory). Optional `BUDGET=N` or `STEMIT_BATCHES="50 100 200"` for multiple genre walks. Mixed In Key may stay open (`Collection11.mikdb` is read-only). **`--force`** prompts once, then AppleScript-quits Rekordbox and Traktor (before detach when launched from a terminal). Live progress uses stems **RunLogger** + optional **ProgressPanel** (phase rail for every BABYLON step; STEMIT factory stays in that window with ``--no-gui`` on the child factory; `music-genre` scan lines update the bar). Artifacts: detached `babylon-*.log`, stems `log/*ix.crate.babylon*.json` (+ charts), copy at `babylon-*.json` beside the shell log. Mail on finish via `notify_complete`. Rough ETA: **20–45 min** without stems; **~3.5–4.5 min per stem** when budgeting; `FOLLOW=1` adds hours.

**BABYLON on iPhone.** Every `--execute` run also writes `babylon-status.json` (phase, stem passes done / total / failed, current track and its %, ETA, last update) to your own iCloud Drive (`crate/ix_crate/phone_status.py`). An iPhone [Scriptable](https://scriptable.app) widget reads it (`docs/examples/iphone/babylon-widget.js`). There is no server or listener on the Mac and no third-party service: the file syncs only to the Apple ID signed in on both devices, so it works away from home and nobody else can see it. Track names only, never disk paths. The Tk HUD and terminal output are unchanged.

1. iPhone: install Scriptable, open it once (that creates its iCloud folder). New script → paste `babylon-widget.js` → name it `BABYLON`.
2. Home or lock screen: add a Scriptable widget → Script `BABYLON`.
3. Mac: the next BABYLON writes to Scriptable's iCloud folder `ix/` automatically. Until Scriptable has synced there it writes `iCloud Drive/ix/`; point Scriptable at that with Settings → File Bookmarks → `ix`.

iOS refreshes widgets every 5–15 min on its own budget, and the iPhone pulls changed iCloud files lazily (later still in Low Power Mode). `iCloud behind` means the phone's copy is over 10 min old: usually sync lag, sometimes the Mac asleep or the run killed. The widget always asks iCloud for the newest copy, so tapping it (opens Scriptable) is the freshest view. For a run started before this existed, or any other long log: `PYTHONPATH=crate python3 -m ix_crate phone-status --log <babylon-….log> --pid <babylon pid>`. `IX_STATUS_DIR` overrides the folder; `IX_PHONE_STATUS=0` turns it off. Cost: one sub-1 KB write a minute.

**Library hygiene (EDM + dead xml rows).** CRATER never runs `music-genre`; it only uses `clean_genre` when naming `MUSIC/GENRES` crates. Beatport `EDM, …` on files and Music.app rows needs `music-genre --execute`. Rekordbox’s grid often shows the **file** genre; the xml sidecar may already be clean. Autolocate failures split two ways: `xml-prune` drops sidecar rows whose `Location` file is gone (or `.m4p`); rows that exist only in encrypted `master.db` are fixed in Rekordbox (relocate/remove) after you reload `<>`.

```bash
PREFLIGHT=1 docs/examples/library-hygiene.sh   # counts; Rekordbox can stay open
docs/examples/library-hygiene.sh              # full pass (detached)
HYGIENE=1 BUDGET=100 docs/examples/stemit-crater.sh
```

Order: `music-reconcile` → `music-repair` → `music-genre` (Music open) → quit Traktor + Rekordbox → `music-genre --xml` → `xml-prune --verbose` → CRATER. Reload rekordbox xml (`<>`); Don't ask again + No on tag overwrite.

Steps (see `crate/ix_crate/crater.py`): favorites playlists (force on `--execute`), follow unmatched ACAPELLAS (MusicBrainz then Shazam), `stemit --sync-playlists`, `stemit --genres --nml`, optional `crates --from music --all` when Music.app is open, then `xml-prune`, then **rekordbox-sample-crate** (Pioneer `Sampler/Capture` → `Saved`, playlist `SAMPLES/Samplers` in NML + xml), then **traktor-remix-crate** (all NML remix sets → `SAMPLES/Remixes/<set>/`, deck captures → `SAMPLES/Remixes/Deck Captures`; metadata copied both ways on ingest), then **mixed-in-crate** (Mixed In Key user playlists → `MIXED IN KEY` in NML + xml).

Standalone (quit decks first for `--execute`):

```bash
PYTHONPATH=crate python3 -m ix_crate rekordbox-sample-crate
PYTHONPATH=crate python3 -m ix_crate rekordbox-sample-crate --execute
PYTHONPATH=crate python3 -m ix_crate traktor-remix-crate
PYTHONPATH=crate python3 -m ix_crate traktor-remix-crate --execute
PYTHONPATH=crate python3 -m ix_crate mixed-in-crate
PYTHONPATH=crate python3 -m ix_crate mixed-in-crate --execute
docs/examples/rekordbox-sample-crate.sh --execute
docs/examples/traktor-remix-crate.sh --execute
```

**Rekordbox after CRATER / BABYLON.** Traktor picks up NML on disk; Rekordbox does not. Playlists and cues land in `~/Music/PioneerDJ/rekordbox.xml` until you open Rekordbox, expand the **rekordbox xml** tree, and press **`<>`** (reload — not File → Import Collection).

**Genre column blank?** Two different layers:

1. **Sidecar xml** — `music-genre --xml --execute` fills `TRACK Genre` from Traktor NML + Apple Music library XML, and (by default) writes **empty file tags** so the main collection grid can read genre from the audio file.
2. **Collection (`master.db`)** — Rekordbox 6/7 often **does not refresh metadata** for tracks already in the collection when you only press `<>` (Pioneer reimport bug). Check **rekordbox xml → All Tracks** first; if Genre is filled there but not in **Collection → All Tracks**, select the xml tracks (Cmd+A), **Import To Collection**, and answer **Yes** to load tag information (once, or use the two-step playlist import workaround in [Pioneer's forum](https://forums.pioneerdj.com/hc/en-us/community/posts/360053170652)). Use **No** on that dialog only when you want to protect in-app cues/grids from being overwritten by stale **file** tags — not when you are trying to pull **xml** genre into the collection.

MiK-only without a full pass: `PYTHONPATH=crate python3 -m ix_crate mixed-in-crate --execute` (quit Rekordbox and Traktor first).

**mixed-in-crate.** Reads `~/Library/Application Support/Mixedinkey/Collection11.mikdb` and writes each user playlist under `MIXED IN KEY` in `rekordbox.xml` and Traktor NML. Cue points become hot cues named `Energy N` (Rekordbox `POSITION_MARK` `Num` 0–7, Traktor `CUE_V2` `HOTCUE` 0–7). Key is Camelot (`Tonality`, Traktor `KEY` + `MUSICAL_KEY`). Energy and the file note land in the comment as `5A - Energy 6 - Purchased at Beatport.com`, which `favorites` already parses. Grids, BPM, and memory cues stay. The Library, and a playlist that contains every Library track, is skipped so CRATER does not restamp the whole collection. `--playlist "Dance Beats"` opts into that mirror. Quit Rekordbox and Traktor before `--execute`. Reload the xml sidecar (`<>`). Don't ask again + No on tag overwrite.

**xml-prune (2026-09-30).** Rekordbox re-reads every `rekordbox.xml` row on each `<>` reload and writes `~/Documents/rekordbox/Import Log - <date>.txt` (UTF-16) for the ones it rejects. The same 29 files had repeated since 09-16: moved or renamed `.m4a` / `.stem.m4a` / `.wav`, plus DRM `.m4p`. Ingest already skipped those for new rows, but stale rows never left. `xml-prune` drops `.m4p` and missing-file rows plus their playlist `TRACK Key` refs, keeps `/Volumes` rows (unplugged drive ≠ dead file), and backs up to `rekordbox.xml.prune.bak`. It runs near the end of every CRATER pass, before the sample, remix, and Mixed In Key crates. First run: **9,179 of 55,247** rows (15 `.m4p`).

```bash
PYTHONPATH=crate python3 -m ix_crate xml-prune --verbose
PYTHONPATH=crate python3 -m ix_crate xml-prune --execute
```

## favorites (play history)


`favorites` reads Traktor NML + rekordbox.xml and writes a **local** inventory (`configs/favorites.json`, gitignored) plus compact **play-patterns.json** for the local LLM: genre, BPM band, energy, vibe. Artist/title only — no disk paths. Mixes count; STEMIT roles skipped. `Played` crate = 100 most recent. Daily `Not Played But Should` / Neglected genres / Random / Favorites (12 each); skipped if you have not played since last run. Library tracks whose genre or title says acapella stay out of those three picks. `--playlists` also writes `MUSIC/GENRES/<Genre>` for every Apple Music genre, and `MUSIC/ACAPELLAS/<Genre>` for STEMIT vocals matched to that library (`crate/ix_crate/library_genres.py`, `crate/ix_crate/acapella_crates.py`). Music.app (if open) gets the flat played / NPBS lists. NML and xml get those plus the two folders. `--snapshot` is the quarterly git copy in `configs/quarterly/` (played + patterns only — the 22k sitting tracks stay local). Dry-run default.

```bash
PYTHONPATH=crate python3 -m ix_crate favorites
PYTHONPATH=crate python3 -m ix_crate favorites --execute
PYTHONPATH=crate python3 -m ix_crate favorites --execute --playlists
PYTHONPATH=crate python3 -m ix_crate favorites --execute --snapshot
```

### Process

1. **Harvest (any time, or 5am).** `favorites --execute` reads NML `PLAYCOUNT` / `LAST_PLAYED` and rekordbox.xml `PlayCount`. Encrypted `master.db` stays unread. STEMIT stems / vocals / instrumentals are skipped. Merge keeps the higher count unless `--replace`.
2. **Patterns for the local LLM.** Same run writes `configs/play-patterns.json`: genre / BPM band / energy / vibe histograms, weighted by play count. Vibe is `{genre}|{bpm-band}|e{energy}|{key}` from tags (MiK `06A - Energy 5`). Hex iTunes comments are ignored. Do not invent genres. Ollama stays on `127.0.0.1:11434`.
3. **Daily crates.** `--playlists` writes stable names: `Played` (100 most recent `last_played`) and `Not Played But Should` / Neglected genres / Favorites / Random (12 each). Favorites-match uses genre + BPM ±6 + energy ±1. Random is last so it does not steal the match pool. Library acapella titles stay out of those picks. Skip the rewrite when the play fingerprint is unchanged. Quit Rekordbox for xml; quit Traktor for NML. Music.app only if it is open (flat `NPBS …` names).
4. **GENRES and ACAPELLAS.** Same `--playlists` write. Code: `crate/ix_crate/library_genres.py` and `crate/ix_crate/acapella_crates.py`. `MUSIC/GENRES/<Genre>` is every Apple Music file of that genre (shared iTunes library XML, `clean_genre`, file has to be on disk, `.m4p` skipped). `MUSIC/ACAPELLAS/<Genre>` is STEMIT vocal files (`Song_vocals.m4a`, `vocals.m4a`). Artist and title come from the filename with the role suffix removed, then the folder. Match the Apple Music library by artist + title, then by title with mix/feat tails removed. When several rows share the title, the folder artist picks; when every remaining row shares one genre, that genre is used. No Apple Music equivalent: MusicBrainz identifies the recording and the library match is tried again, then Shazam listens to the vocal and the library match is tried again. A Shazam or MusicBrainz genre is kept only when the song is still absent from Apple Music. There is no Untagged playlist. Open vocals are finished with `follow_unmatched()` in that module (MusicBrainz, then Shazam) and written back to `ACAPELLAS` only. A file already in the collection keeps that row; a new file gets a location row. Analyze stays in-app. Apple Music media is never written. The retired flat `Acapella` list and the older `Acapellas` folder are cleared on the next write.
5. **Quarterly git.** Live JSON is gitignored (~7 MB sitting list). Once a quarter: `--execute --snapshot` → `configs/quarterly/favorites-YYYYQn.json` (played + stats) + `play-patterns-YYYYQn.json`, then commit those two. First draft: **2026Q3**. Not nightly.
6. **Nightly agent (optional).** Example: `docs/examples/favorites-nightly.sh` + `ai.ixamal.crate-favorites.plist` (5:00). Not loaded until David asks.
7. **Reviews.** Week 1 **2026-09-16** and month 1 **2026-10-09**: are the three NPBS trees useful, is energy still too sparse, load the 5am agent, keep the model in crate or split. Own-repo the oracle only when a fine-tune, eval set, or pattern corpus is a product — still loopback, no collection paths. Cadence after that is quarterly.

First harvest 2026-09-09: **812** played, **22,266** not played, **9** star-rated, **162** with Energy comments. House / Deep House / Electronica; BPM pile **122–128**.

## dj-set-remaster-release

Offline remaster for Rekordbox / Traktor **REC** files (WAV, AIFF, FLAC). Dry-run default: ffprobe, volumedetect, EBU R128, proposed ffmpeg chain. **`--execute`** writes PCM WAV beside the source or at **`--dest`**.

**Chain (wet):** high-pass → optional afftdn → compressor → two-pass **loudnorm** (integrated LUFS + true-peak target).

**Post (defaults on):** **`--blend-dry`** (default **0.2**) mixes unprocessed source with the wet chain (`amix`, normalize off). **`--peak-normalize-ceiling`** (default **−1.0 dBFS**) scales the final file so the sample peak hits that ceiling. **`--no-peak-normalize`** skips the last step. **`--blend-dry 0`** is wet-only.

**Presets:** **`--compare-presets`** renders gentle / standard / broadcast / clean for Audition A/B. **`--preset standard_plus`** is −16 LUFS, denoise off, 44.1 kHz PCM. **`--preset`** accepts **`--dest`** for names like `*_remastered.wav`.

**Visuals:** **`--waveforms`** / **`--spectrogram`** PNGs under `<stem>_waveforms/`; **`--magick-deltas`** wedge panels when comparing presets.

Does not touch rekordbox.xml, NML, or Music.app. JSON reports: `~/local_tools/crate/reports/dj-set-remaster-release-*.json`. Requires Homebrew **ffmpeg**. For Rekordbox / FLX10, ALAC **`.m4a`** is a separate ffmpeg step (not written into Apple Music media).

## Screenshot compilations

Batch fingerprinting (TODO 21) cannot fix a mix CD that already has *wrong* artists (every cut tagged as the DJ). When David sends a screenshot of one album:

1. Identify **that** release on Discogs / iTunes / Wikipedia. One compilation at a time. Do not walk the library.
2. Strip leading `01 ` / `02 ` from **titles**. Mix-CD `01 Artist` in the **artist** field is the same junk — keep real numbered names (16 Bit Lolitas, 28 East Boyz, 51 Days, 68 Beats, 95 North).
3. Write the liner/Discogs track artist. Album artist is the DJ or series brand (Tenaglia, Farina, Lazy Dog), not Various Artists and not a guess from another screenshot. Compilation **off** so the album stays under that album artist.
4. Unify name variants (`Vol. 2` vs `Volume 2`, `[Disc 1]` vs `(Disc 1)`) onto one album + disc numbers. Drop extra Music.app **rows** only — never unlink audio, never move `Media.localized`.
5. Prefer the row that still has a file. If the keeper is a Locate `!`, re-add the rip (`Music add POSIX file`) and delete the empty row. AppleScript `POSIX path of location` often lies on these files; `location as text` (HFS) is the check.
6. After a large write, Music.app may need a quit/reopen before Next follows disc/track order. Shuffle in the transport is independent of tags.

Reports and lookup cache stay in `~/local_tools/crate/` (off git).
