# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/xingj1987/ai-video-formula-animation/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/xingj1987/ai-video-formula-animation/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)


make.fun bounty: https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
Prize: $2 across 3 places ($0.91 / $0.64 / $0.45). Deadline: 2026-12-07T16:30:00Z (2026-12-08 00:30 CST).
Gate: UTF-8 plain text, 1-1000 characters. Judge weighs, in order: a full formula (prompt template, workflow, tool chain, settings, per-scene prompts); character lock (sheet, fixed seed, reference image every scene); sound lock (one voice per character, named sound design, music plan); visual quality lock (resolution, one style, smooth motion); clarity and repeatability scene by scene.

## Entry

`main.py` writes the chosen formula to `/output/entry.txt` (996 characters):

> Character Lock: sheet(front/side)+ref+anchor verbatim/prompt; fixed seed; vary action. Negative: no face/outfit/species change.
> Sound Design: one voice ID/character, never re-voiced; bed rain -18dB+piano 72bpm; SFX rain/chime/meow; voice -12LUFS, duck -6dB.
> Visual Quality: 9:16 1080x1920 24fps Pixar-style 3D warm light; smooth slow push/pan only; one LUT all scenes.
> Prompt Formula: [ANCHOR name+traits+outfit+seed+ref]+[action]+[camera]+[style]+[voice+bed+SFX]+[negative]. Flow: sheet>still>image-to-video>voice/SFX>edit. Tools: image+video models, TTS, editor.
> Example Application: Milo, small orange tabby, big green eyes, blue knitted scarf, seed4217, milo_ref.png. S1 alone, gentle rain, unlit lantern, push-in. S2 lantern warm gold, rain sparkles, pan. S3 shares light with friends under one big umbrella, wide. Audio: rain+piano+milo_v1.
> Limitations & Quality Control: QC vs ref; reject limb/outfit/voice drift; redo failed scene, same seed/ref. One action/clip; paws/crowds drift first.

## Drafts considered

1. (1681 chars) Full prose draft with every lock spelled out in sentences — rejected, over the 1000-character gate.
2. (1269 chars) Telegraphic draft keeping audio specs and per-scene prompts — still over gate.
3. (1150 chars) Trimmed draft dropping repeated style wording — still over gate.
4. (996 chars) Final: same locks, specs and scene prompts compressed into six labelled sections. <- chosen

## Why this one

It is one reusable prompt formula, not generic advice: a fixed ANCHOR block (name, traits, outfit, seed, reference) is pasted verbatim into every scene prompt, and only the action slot changes. Character lock names the sheet, the reference image and the fixed seed, with an explicit negative lock against face, outfit and species drift. Sound lock gives one reusable voice ID per character plus concrete mix numbers (rain bed -18dB, piano 72bpm, voice -12LUFS, music ducked -6dB), so the sound is rerunnable rather than described. Visual quality fixes resolution, frame rate, one style, camera grammar and one LUT. The example applies the formula scene by scene to the bounty story — Milo the orange cat, the unlit lantern, the warm-gold sparkle turn, and the shared umbrella — with the same anchor, seed and audio in S1-S3. It closes with failure modes a creator can actually check: compare against the reference, reject drift, regenerate only the failed scene with the same seed and reference.
