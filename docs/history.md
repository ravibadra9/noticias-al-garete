# Project history: everything discussed and done (15-17 Dec 2026)

Detailed log of the working chats, Puerto Rico channel only. (A separate US weather channel was researched in the same period; it is a different project and is not in this repo.) Raw transcripts are not committed because they contain a pasted API key.

## Session 1: 15-16 Dec

1. **Competitor teardown.** Owner shared @puertoricoinforma to study. Full write-up: [competitor-full-teardown.md](competitor-full-teardown.md).
2. **Can we make the same videos?** Owner's observation: the competitor shows source video first where it exists, writes their own script, collects news all day and uploads daily at a fixed time. Plan: Claude finds news, downloads media, writes, voices, edits; owner reviews and uploads.
3. **What can be downloaded from where.**
   - Works well: public X, public TikTok mostly, photos from most public sites, many news-site players.
   - Hit or miss: Facebook public video (where PR Police and locals post most), Instagram (usually needs login), paywalled players.
   - Not possible: private groups/accounts, private WhatsApp/Telegram, DRM.
   - On this PC YouTube downloads are blocked by a bot check; WAPA blocks some requests. No bypassing.
   - Fallback order: same clip on another site, owner screen-records it, photo + zoom, map / B-roll.
4. **Download test on 10 real stories (15 Dec news).** 3 videos downloaded automatically (Bayamón 7.5 min, Dorado 6 min, Carolina 3 min, all Telemundo), photos found for 9 of 10. Camuy got neither.
5. **Voice.** Owner's API is ElevenLabsOfficial (elevenlabsofficial.com), not elevenlabs.io. A client was built in `voice/`. Demo voice: Alberto Rodríguez, "Serious, Narrative", id `EL:l1zE9xgNpUTaQCZzpNJa`, engine `el`. ~3,850 credits for the 4-minute demo. The key was pasted in chat once; rotating it was recommended.
6. **3-story demo built** (3:56, 1080p): intro 0:00, Bayamón 0:34, Dorado 1:45, Carolina 2:41, outro 3:41. Script in `../demo/script.md`, look in [visual-style.md](visual-style.md). Owner approved it and wants our own branding and lower third later.
7. **Owner's editing rules:** no channel anchors or reporters on screen; remove source channel branding with crop + zoom; no body or blood shots. Notes: cropping does not stop Content ID; clips kept to 4-6 s; credit the source in the description; music in the demo came from another project of the owner and its use on this channel is to be confirmed.
8. **Competitor episode count:** 15 Dec video had 19 stories + weather in 38:58.
9. **Video vs photo and script pattern.** Only 4 of 19 stories had real video, 14 were photos only. 7-beat story structure and how to make it catchier: [competitor-video-pattern.md](competitor-video-pattern.md).
10. **Search for similar, more viral independent channels:** [similar-channels.md](similar-channels.md), links in `../research/channel-links.txt`.
11. **Packaging decision by the owner:** views first. Aggressive thumbnail, title and hook (decided while looking at a weather channel, applies to the owner's channels). Numbers, deaths and warnings must always be real.
12. **First GitHub push:** code went to `ravibadra9/puerto-rico-informa` (later made public on the owner's instruction). This repo supersedes it.

## Session 2: 16-17 Dec

1. **Re-observed the last 3 uploads** (15, 14, 12 Dec): format, visuals, titles, thumbnails. See [competitor.md](competitor.md).
2. **Automation with Muse** (owner's 24/7 agent). Agreed split: Muse manages and triggers, watches Facebook / viral video / breaking news; scripts collect websites for free; Claude selects, verifies, writes, voices, edits; owner approves. Rollout: one full video by hand and approved, then a few scheduled days, then hand to Muse. Concerns: PC must be on, voice credits, Claude usage limits, wrong mugshot or name = defamation risk.
3. **Where the competitor gets news.** Traced stories to the originals:
   - Bayamón double murder: El Vocero, El Nuevo Día
   - Dorado child tied to tree: Metro, Primera Hora (mother arrested; competitor said father)
   - Camuy "El Chumbe" arrests: Telemundo PR, Primera Hora
   - Canóvanas massacre: Primera Hora, Metro (174 = evidence pieces, not shots)
   - Río Piedras gingerbread theft: WAPA, El Nuevo Día
   - Guayama $888 case in the 14 Dec video: Metro article from 22 Nov, i.e. three weeks old
4. **Built the news collector** for 13 outlets + NWS with clustering of the same story across outlets. First full day: 523 articles, 398 stories, 89 policiaca; the Dorado story was picked up by 9 sources. Details in [sources.md](sources.md).
5. **Audience and slang study.** Full transcript of the 15 Dec episode read in the YouTube transcript panel; top 20 comments read (Bronx, Brooklyn, Philadelphia, Allentown, Maryland, Utah). US diaspora views should carry higher RPM. Slang, formula and our improvements: [script-style.md](script-style.md).
6. **Continuing from Muse.** Options discussed: resume the local Claude Code chat with the CLI (CLI was not installed) or a GitHub repo with all context. Owner chose GitHub.
7. **Channel name.** Checked YouTube search suggestions: "noticias de puerto rico hoy" is the main query, then "noticias pr hoy", "noticias de puerto rico última hora"; "noticias pr informa" is people searching for the competitor. Candidates: Noticias Al Garete (`@noticiasalgarete`), Boricua Informa (`@boricuainforma`, sounds like a clone), Noticias PR Hoy (`@noticiasprhoy`, no personality). **Owner approved Al Garete.** Handles looked free by URL check only; no trademark check.
8. **This repo created**, private.

## Owner preferences
- Speaks Hinglish; wants short, plain explanations.
- Wants Claude to do the work end to end and only review and upload.
- Browser YouTube videos muted while researching.
- Channels are set up one at a time.

## Where we stopped
See [workflow.md](workflow.md), "Open". Next natural step: full script for one real day in the Al Garete style, pick the voice, rebrand the template, produce the first full episode.
