# Daily workflow

Target: video ready for review so it can go up around 4-5 PM Puerto Rico time (AST, UTC-4).

| Step | Who |
|---|---|
| Collect news every 2-3 h | `news-collector/collect.py` |
| Facebook / viral video / breaking watch | Muse |
| Pick the best 15-20, order them, weather last | Claude |
| Read sources, verify, write script | Claude |
| Voiceover | Claude via `voice/elo.py` (paid; a 35-40 min video is ~35k characters) |
| Media, edit, thumbnail, title, chapters, description | Claude |
| Watch and upload | Owner |

## State as of 17 Dec 2026
Done: competitor research, source map, working collector, 3-story demo, name and script style.

Open:
- Logo and YouTube channel/handle
- Rebrand the Remotion template to Al Garete and make it data-driven for 15-20 stories (stories are hardcoded in `video.tsx`)
- Pick the narrator voice and check ElevenLabs credits
- First full-length video, approved by the owner
- Scheduling and Muse hookup, after the first video is approved
