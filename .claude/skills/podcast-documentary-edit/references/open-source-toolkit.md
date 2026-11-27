# Open-source parts worth using

Checked 15 November 2026 — each repository was opened and its stars, last push and licence read on that date. Nothing here is installed. Check the licence again before first use. No maintained skill for two-camera podcast editing was found, and no mature tool that switches cameras from speaker turns, so those are assembled from the parts below.

| Need | Repository | Licence | Use |
|---|---|---|---|
| Transitions inside ffmpeg | `scriptituk/xfade-easing` | MIT | Eased `xfade` and ported shader transitions as filter expressions. Use on short joins only; it is slow on long clips. |
| Transition shader library | `gl-transitions/gl-transitions` | per file | Zoom blur, wipes and directional moves. Check each shader's own licence. |
| Remotion transitions | `remotion-dev/remotion` (`@remotion/transitions`, `@remotion/light-leaks`) | Remotion licence | `TransitionSeries` and light-leak overlays. A company licence applies above the small-team limit. |
| Punch and whip presentations | `Ashad001/remotion-transitions` | MIT | Zoom punch, striped slam and diagonal reveal to copy as a starting point. |
| Official Remotion skills | `remotion-dev/skills` | none detected | Baseline skills for captions and rendering. No podcast logic. |
| Silence removal | `WyattBlue/auto-editor` | Unlicense | Cut list from audio level. Does not remove filler by word. |
| Speaker turns | `pyannote/pyannote-audio` | MIT | Who speaks when. If you record separate tracks, voice detection per track is simpler and needs no gated model. |
| Word timing | `m-bain/whisperX` | BSD-2 | Word-level timestamps for on-footage type and filler removal. |
| Speaker-led cuts and moment scoring | `ghost1412/shortsflow` | MIT | Small and built for vertical clips. Read its speaker-cut and scoring code for cold-open candidates. |
| Edit as data | `kingbootoshi/video-alchemy` | MIT | Cut list, gap squeeze and b-roll timing kept as JSON. Copy the structure, not the tool. |
| Animated captions | `Fats403/remotion-captions-kit` | MIT | Kinetic word presets for Remotion. Restyle to your own brand. |
| Sound effects | `sfxmint/sfxmint-mcp` | CC0 | Search and download with a licence manifest. Five a day without a key. Audition first. |
| Loudness | `slhck/ffmpeg-normalize` | check file | Final loudness pass. |

## How these map to the work

- Reaction cuts and split screen: voice detection on each recorded track → a speaker-turn list → cut to the listener at the measured times.
- Word-level type in the cold open: word timestamps → text keyed to each word.
- Tightening: `auto-editor` for silence, then word timestamps for repeated phrases, with every removal written to a source map.
- Transitions: straight cuts stay the base. Use one eased move for face to proof footage, one for chapter turns. A different transition on every join reads as a template.

Not found with a clear licence: film-burn and light-leak footage packs, and a deep catalogue of free risers. Budget for a licensed pack if the cold open needs them, within your approved cost.
