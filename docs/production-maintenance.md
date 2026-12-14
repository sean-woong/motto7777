# Production maintenance

## Ownership and URL policy

As approved on 2026-10-29, `/` temporarily presents equal cover links to 「난 모르겠어」 and 7777 ARCHIVE on a white background. The existing single page now lives at `/single.html`; `/archive.html` remains the canonical archive home. Do not replace either project or the entrance during archive maintenance. Legacy root archive queries still redirect to `archive.html` with their query parameters and hash preserved. Clean section/work entry pages continue to provide static social metadata and archive redirects. The sitemap includes the entrance, single page, and archive.

GitHub Pages publishes the root of `main` in `sean-woong/motto7777`, using the custom domain `motto7777.com`. Commit and push only the reviewed files; do not include unrelated dirty worktree changes or historical V2 files. Confirm the Pages build and the custom-domain response after deployment.

## Source and release

1. Inspect `git status`; preserve unrelated work.
2. Edit archive behavior in root `app.js`, styles in `styles.css`, shell in `archive.html`.
3. Copy `app.js` and `styles.css` to new versioned release files; update the archive shell script reference. The current local revision uses `app.20260930-entry.js` and `styles.20260930-entry.css`. It includes the prior motion fixes.
4. Verify `app.js` and the referenced release snapshot are byte-identical. Historical release files are retained unchanged. Changing only `app.js` does not update the served app.
5. Preview through a local HTTP server. Check 1440px, 768px, 390px, keyboard and touch, first-click playback, pause/resume, media failure/retry, reduced motion and route changes.
6. Publish only the reviewed archive changes and required media using the established deployment workflow. Deployment authorized by the artist on 2026-09-30. No credentials belong in the repository.
7. Verify public HTML references the new release and CSS version; test canonical URLs and first-play behavior on the public site. Local verification is not proof of publication.

The current public release was `app.20260815d.js` when this maintenance pass began. `v2/`, `js/app.js`, and `css/style.css` are separate historical implementations. Do not copy them over the current archive.

## Motion assets

`media/controlled-motion/` contains MP4/WebP derivatives of the existing UT02, animated mark, VHS signal, and album profile GIFs. Original files remain the source of truth. Playback is requested explicitly; GIF hover previews have been removed because they cannot be paused. Video posters load first, only selected motion loads. Native controls become available after first selection for home/process videos; short GIF-derived loops use the explicit play/pause button to keep controls legible on small screens; visible buttons remain available for play/pause/retry. New playback pauses other local media. Hidden documents and enabling reduced motion pause video without automatic resume.

Maintain exact source dimensions and frame timing when regenerating derivatives. Any encoded frame-timing difference must be checked; do not invent artwork metadata.

## Confirmed credits and pending material

The artist confirmed @cheesepizza authored the GET LO visualizer and the selected motorcycle clip used in the project teaser. Sean Woong retains teaser film/edit credit; Haz Haus retains teaser sound credit. Existing public credits should remain.

Public email and EN/KO/JA are already visible. Japanese editorial sign-off and external service/access status are not inferred from old launch notes. Received 2026-09-27: leather gloves (one photograph) and shemagh (two wearing photographs), integrated locally without cropping. The MOTTO band T-shirt video has also been supplied and integrated. No required object record remains empty. Original and web-delivery files are mapped in `source-media/objects/manifest.json`; Downloads is not a runtime dependency.

## Local verification for this revision

`python3 scripts/qa_archive_motion.py` starts a temporary localhost server and uses installed Python Playwright plus Chrome. It covers all eight controlled players at 1440/768/390px (keyboard and touch), initial poster-only loading, play/pause/resume, reduced-motion changes, single-active playback, VHS looping, failed media retry, canonical/entry routes and preservation of the latest-project root. GIF-derived videos preserve source dimensions and frame counts; measured duration differences from encoding are below 7ms per cycle. This is local Chromium verification, not an iOS Safari or public deployment test.

## Release scope — 2026-09-30

Publish the reviewed archive source, fingerprinted JS/CSS, archive shell, static route metadata, sitemap and web media under `media/controlled-motion/` and `media/vault-objects/`. Keep the latest-project `index.html` unchanged. Raw object sources in `source-media/objects/` remain locally preserved and are not required for public delivery. Earlier unshipped snapshots and unrelated worktree changes are excluded.

## First-visit introduction — 2026-09-30

Artist-approved exception to the no-intro rule: a localized dialog remains for approximately three visible seconds on first archive visit only. Click/tap anywhere, Enter on the entry button, or Escape dismisses it immediately. `motto-archive-entry-seen` in localStorage skips it on subsequent visits in that browser. If browser storage is unavailable, persistence cannot be guaranteed. No animation is required, including under reduced motion. The main app loads concurrently; a neutral loading status covers slow data after dismissal. The latest-project root is unaffected. Test with `python3 scripts/qa_archive_entry.py`; use a fresh browser profile/private window to review first-visit behavior.

## Two-project entrance — 2026-10-29

The artist approved the connected `/v2/entry-preview/` preview and explicitly authorized public deployment. Publish `index.html`, `single.html`, `entry.20261029.css`, and the updated sitemap. Reuse the existing logo and static cover assets. The entrance has no animation, media autoplay, or extra introduction. Desktop/tablet show the covers side by side; portrait mobile shows them vertically with both entries in the first viewport. The single's logo and footer provide links back to the entrance. Archive content, release snapshots, and canonical URLs remain unchanged.

Check 1440px, 768px, and 390px layouts, the relocated single's images and music links, keyboard/touch navigation, browser Back, and legacy root archive queries. After the Pages build, verify the public entrance, single, CSS, assets, and archive connection. The earlier release sections above are historical and describe the root before this approval.

## Site icon — 2026-12-14

The artist selected the first `m` from the existing MOTTO wordmark for the browser icon. `scripts/build_site_icons.py` (Pillow) extracts its original silhouette from `single-assets/motto-logo.webp` and centers it on a black square. The entrance, single, and archive reference versioned 64px PNG and 180px Apple touch assets; root `favicon.ico` provides 16/32/48/64px fallback sizes. Retain the historical artwork icons and use new filenames for future icon revisions to avoid browser cache collisions.
