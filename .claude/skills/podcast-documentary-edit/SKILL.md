---
name: podcast-documentary-edit
description: Prepare and finish long-form video podcasts with truthful cinematic teasers, scene-integrated typography, music direction, interview questions and verified exports. Use for documentary-style podcast edits and feedback revisions, rather than standalone social shorts.
---

# Podcast documentary edit

Make the episode feel deliberately directed: a coherent opening story, typography that belongs to the footage, music that follows the meaning, and an interview that rewards the opening promise. Judge the rendered sequence, not an effects list. Reference shows inform craft; keep the creator's identity and the guest's authentic meaning intact.

> This is a mechanics skill: how to assemble, finish and verify an episode. Bring your own channel's brand (logo, fonts, colours) and your own editing brief — they are not in here.

## Decisions controlling the edit

1. Write the viewer promise and a paper edit with exact source in/out times. Build from actual episode lines: immediate tension, understandable context, useful insight, emotional change and a specific unresolved question. Do not manufacture question/answer pairs, reactions or certainty by rearranging speech.
2. Design the **first 60–90 seconds** as a complete sequence when requested. A shorter coherent story beats a padded montage. Preserve explicit duration choices. The dialogue must work without graphics or music first.
3. Design from the footage: negative space, exact licensed font files, deliberate hierarchy, contrast and depth. Use your own channel's verified identity. No arbitrary palette, repeated black caption pills, generic fonts or corporate graphics.
4. Integrate hero text into the scene. Use foreground/background reveal or occlusion for a meaningful moment; inspect moving edges. Settle every hero word into a fully readable hold in clean space after its reveal. Keep supporting text in clean space. If true masking cannot be rendered reliably, use a designed spatial reveal and disclose the limitation. Never claim an absent effect.
5. Save a music cue sheet: named assets, emotional jobs, entrances, changes, dips, silence and release. A constant stock bed at 5% is insufficient. Mix dialogue first; review score alone, accents alone and combined. No listening claim when only meters/transcripts were available.
6. Identify each speaker once with matching brand treatments. Follow-up questions must not repeatedly reintroduce the host. Illustrate concepts with objects and visible relationships/state changes when useful; more text is not a substitute for a drawing.
7. Tighten the interview, then let it breathe where it earns it. Remove greetings, repeated ideas, restarts and long question run-ups; keep laughs, real thinking and emotion. Keep the picture alive with reframing, same-moment reaction cuts, split screen and proof footage.

## Pacing detectors

Run `python3 scripts/edit_metrics.py <render>` on the opening preview and on the final file, and report the numbers. It measures picture changes in the first 90 s and per minute, the share of runtime sitting on dark full-frame cards, and any stretch of 45 s or more with no picture change. These are detectors, not taste — open the flagged timestamps and watch them. Set your own pass/fail targets for your channel.

Reusable transitions and tools: [references/open-source-toolkit.md](references/open-source-toolkit.md).

## Execution integrity

Preserve originals/compositions and version outputs. Rebuild from clean source when removing baked graphics/music; do not stack new titles over old ones or call re-normalising an inseparable mix a new score. Test the hardest actual typography/mask shot before the full render. Use an appropriate compositor when simple text filters cannot implement the direction.

Verify names, roles, quotes and claim ownership. Label illustrations/reconstructions that could look like actual detector results, emails, news or client evidence. Never invent replacement speech or guest experience. Record source-to-output mappings for rearrangements/repairs.

Use licensed/included assets within your approved cost ceiling and save licence/attribution evidence. New metered generation needs a task-specific ceiling. No paid tools or AI generation without an agreed budget. Editing does not authorise publication or messages to the guest.

## Local ffmpeg finishing

Discover the current binaries and capabilities first; these are general lessons, not fixed settings.

- Some fast Homebrew ffmpeg builds lack `drawtext`. Use a build with `drawtext` for typography segments. Hardware encoders like `h264_videotoolbox` need real hardware access; respect current execution permissions.
- Encoded section changes can reinitialise filters and reset `zoompan` clocks, dropping frames. One correction: input `-reinit_filter 0`, a video prefix `setpts=N/(FPS*TB)` before `zoompan`, and output `-fps_mode cfr`. The fps is source-specific. Validate a boundary test and the full final frame count. Do not blindly suppress reinitialisation if the geometry genuinely changes.
- Rebuild continuous audio from mapped source pieces to avoid mono/stereo gain differences. Centre mono speech to unity stereo, use tiny (~3 ms) anti-click fades, and compensate limiter latency. Inspect boundary words, not just arithmetic.
- Two-pass loudness normalisation around −16 LUFS and ≤ −1.5 dBTP is a useful spoken-word starting target, not a universal requirement.
- A concat remux can shift the picture by a few ms through AAC priming, and can add SPS/PPS headers to keyframes without changing decoded pixels. Check sync at the start, middle and end of the delivered file; use exact decoded-frame hashes to test picture preservation, and compare the final coded stream separately.
- Sparse white titles on a dark background can trigger `blackdetect`; deliberate graphic holds can trigger `freezedetect`. Inspect every flag before repair. Do not weaken thresholds to hide failures.
- Keep headroom in intermediate audio: floating-point PCM or a safe pre-gain before filters avoids clipping a near-full-scale source before final normalisation.

## Deliver and verify

Create a rendered opening preview before a lengthy full render. A preview does not establish full-episode readiness. If direction is already authorised, continue without asking the same approval again.

Verify the **delivered file**: dimensions, frame count, duration, full decode, unexpected black/frozen spans, speech-preserving joins, loudness/peak headroom, sync across joins and near the ending. Inspect detector flags visually. Review typography in motion and at phone size, masks, names, cutaways and ending. Audio meters cannot establish taste/intelligibility or whole-episode listening.

Keep the paper edit, cue sheet, source map, credits and QA with the existing episode state. Distinguish technical checks, actual viewing/listening, missing verification and the owner's publishing review. Identify one current master. Failed/older renders are not deliverables. Map feedback to time ranges; retain reusable preferences without making episode-specific choices universal.
