# Visual style (from the 3-story demo)

Implemented in `demo/template/src/video.tsx`; brand name, date, ticker and colors in `brand.json` (the demo still says "LA RUTA PR", to be replaced with Al Garete).

- 1920x1080, 30 fps, Remotion.
- Colors: red `#E4002B`, blue `#0A2A66`, dark `#07112B`, accent yellow `#FFD400`.
- Fonts: Anton for headlines and numbers, Inter 500/700/800 for body.
- **Top bar:** brand block (red) + date block (white, blue text) top left; story counter `01 / 03` in yellow top right.
- **Ticker:** blue strip with red top border along the bottom, yellow "HOY" tab, the day's stories.
- **Intro:** blurred dark photo, "LA RUTA DE HOY / 3 NOTICIAS", story rows sliding in one by one with number, town and teaser.
- **Lower third:** first 8 s of a story a full-width gradient band with yellow town/date tag and big Anton headline; afterwards a compact "TOWN · Story" label bottom left.
- **Clips:** muted source footage with a slow 5% push-in; source channel branding removed by crop + zoom.
- **"LO QUE SE SABE" card:** framed photo left, six fact rows right appearing one by one (red edge, last row yellow for status).
- **Outro:** "¿DE QUÉ PUEBLO TE MONTASTE?" + Suscríbete / Dale like / Comenta buttons.
- **Audio:** voiceover per section, looping music bed at 6% volume.

Thumbnail direction: big face or scene photo, town name, date, one short shocking line that is true.
