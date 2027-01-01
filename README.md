# sennit.app

The website for [Sennit](https://github.com/bostrot/sennit), served by GitHub
Pages at <https://sennit.app>.

Edit the strings in `build.py`, run `python3 build.py`, commit the output.
No build step on the server and no cookies; visits are counted with the
self-hosted Plausible at analytics.bostrot.com (site "website.sennit.app",
separate from the app's "sennit.app").

The privacy policy, terms and support page stay at
<https://erictrenkel.com/apps/sennit/> (the stores and the app link there);
`/privacy/`, `/terms/`, `/support/` and `/imprint/` here redirect to them.

The press kit lives at `/press/`. Its texts and file lists are in `build.py`
(`PRESS`, `PRESS_SHOTS`, `PRESS_LOGOS`); the files are in `press/assets/`.
`build.py` also writes `press/press-text.txt`, the subtitle `.vtt` files and
`press/sennit-press-kit.zip`, packed with fixed dates so the zip only changes
when a file in it does. Swap a screenshot or video by replacing the file under
`press/assets/` (and its preview in `press/assets/preview/`, a WebP at 440 px
wide for phones, 640 for the tablet, 1400 for desktop) and run `build.py`.

## Chat
Questions or ideas? Join the Matrix room for all bostrot projects: [#bostrot:matrix.aachen.dev](https://matrix.to/#/#bostrot:matrix.aachen.dev). Please report bugs as issues.
