# Al Garete | Noticias de Puerto Rico Hoy

Daily faceless YouTube news channel for Puerto Rico and the Puerto Rican diaspora in the US. Spanish, crime-heavy news with Boricua humor.

| Folder | What it has |
|---|---|
| [`docs/history.md`](docs/history.md) | **Start here:** everything discussed and done so far, in order |
| [`docs/competitor-full-teardown.md`](docs/competitor-full-teardown.md) | Full teardown of the competitor show |
| [`docs/competitor-video-pattern.md`](docs/competitor-video-pattern.md) | Video vs photo per story, 7-beat script structure |
| [`docs/similar-channels.md`](docs/similar-channels.md) | Similar channels that get views, with numbers |
| [`docs/competitor.md`](docs/competitor.md) | Teardown of @puertoricoinforma: format, numbers, audience, weaknesses |
| [`docs/sources.md`](docs/sources.md) | Where the news comes from and how each source is fetched |
| [`docs/script-style.md`](docs/script-style.md) | Slang, story formula, our rules, sample script |
| [`docs/visual-style.md`](docs/visual-style.md) | Look of the demo video: layout, colors, fonts, thumbnails |
| [`docs/workflow.md`](docs/workflow.md) | Daily pipeline, split between scripts, Muse, Claude and the owner; open items |
| `news-collector/` | Fetches the last 24h from 13 PR outlets + NWS. Python 3.11, no dependencies |
| `demo/` | 3-story demo: script and Remotion template |
| `scripts/` | Media downloader and clip builder used for the demo |
| `voice/` | ElevenLabsOfficial API client. See `voice/README.md` |
| `research/` | Similar channels |

## Quick start

```
python news-collector/collect.py
```

```
cd demo/template
npm install
npx remotion render src/video.tsx Demo ../out/demo-video.mp4
```

Not in the repo: third-party footage and photos, music, voiceover MP3s, rendered videos, API keys. To render the demo, put the media in `demo/template/public/`.
