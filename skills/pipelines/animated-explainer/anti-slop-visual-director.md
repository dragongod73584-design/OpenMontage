# skills/pipelines/animated-explainer/anti-slop-visual-director.md

# Anti-Slop Visual Director — animated-explainer / corporate-falls

**Пurpose:** enforce the anti-„AI-slop“ visual style (`docs/architecture/anti-slop-style-guide.md`) in every render of the `animated-explainer` pipeline and the `corporate-falls` niche. Read this stage skill BEFORE the `scene_plan`, `assets`, `edit`, and `compose` stages. It is additive to the corresponding explainer director skills and does not replace them.

**Source of truth:** `docs/architecture/anti-slop-style-guide.md` (gates G1–G8, tells S1–S12, sources). Every rule below cites that guide.

---

## When to Use

Apply at these stages:

| Stage | Anti-slop responsibility |
|-------|--------------------------|
| `scene_plan` | Visual diversity quota (G1–G4), background/color diversity, no repeating template, footage share target |
| `assets` | Footage selection by theme, no generic filler, no AI-generated text in frame |
| `edit` | Natural editing rhythm, pace changes, cut-to-voice, subtitle burn decision |
| `compose` | No burned-in subtitles by default, no debug overlays, final manual slop review |

---

## Mandatory Rules (verifiable, from anti-slop-style-guide.md)

### R1 — Footage share ≥ 60%, target ≈ 79% (v2)
Real footage (archival / stock / captured video, `kind: footage` in `asset_manifest`) must be ≥ 60% of duration; target ≈ 79% as measured in v2. Diagrams + text cards together ≤ 40%. **(S4, G1)**

### R2 — At least 4 presentation types on video > 90 s; no single type > 40%
`scene_plan.metadata.visual_types` must classify every scene; ≥ 4 unique types; max share ≤ 40%. **(G2, G3)**

### R3 — No dominant background color
No single background color may cover > 40% of duration. Sample frames + color analysis; confirm no repeating „AI-blue/purple gradient“. **(S1, G4)**

### R4 — No repeating frame template
No more than 2 consecutive scenes with the same layout; no more than 2 identical transitions in a row. **(S5, S6, G6, G7)**

### R5 — Kinetic typography capped, accent-only
Kinetic typography total ≤ 25% of duration; used only as a 1.5–3 s accent on a key fact, never as the only motion in a scene. **(S3, G5)**

### R6 — Every frame matches narration
Each visual beat must illustrate exactly what the voice says at that second. Generic filler (golden-hour skylines, empty rooms) is forbidden. **(S9)**

### R7 — Text rendered by editor, not generated in-image
On-screen text only via Remotion `text_card` / atelier composition; never AI-generated as part of an image. On-screen text must not duplicate narration word-for-word. **(S10)**

### R8 — Natural editing rhythm (cut to the voice)
Scene length driven by narration beats, not fixed clip length. At least 3 pace changes in the first minute. Hold a shot when the line needs it; move on when the line does. **(S8, S11)**

### R9 — No motion for motion’s sake
Camera movement justified by scene meaning; ≤ 1 zoom/push per 10 s; static shots where information matters. **(S7)**

### R10 — No duplicate footage
No repeated clip; near-duplicates flagged by `scripts/visual_diversity_check.py`. **(S12)**

### R11 — Distinctness review
Before accepting any scene: „could this be mistaken for another episode of this channel?“ If yes, rework the scene. Reuse only engine knowledge, never creative components (atelier). **(PROJECT_CONTEXT.md Composition Authoring Mode; NICHE_corporate-falls.md)**

### R12 — No burned-in subtitles by default
Subtitles are NOT burned into the final render (YouTube generates automatic captions). `edit_decisions.subtitles.enabled = false` and `options.subtitle_burn = false`. Subtitle assets may still be produced as a sidecar file but are not muxed/burned. **(anti-slop-style-guide §8; corporate-falls language switch)**

### R13 — No debug overlays in final render
No timeline scrubber, scene counter, safe-area guides, or fps HUD. **(compose-director.md)**

---

## Stage-Specific Checks

### scene_plan
- [ ] `metadata.visual_types` classifies every scene; ≥ 4 types; max ≤ 40% (R2)
- [ ] Footage share target ≈ 79% recorded in `metadata.footage_share_target` (R1)
- [ ] No 3+ consecutive same-type scenes; transitions vary (R4)
- [ ] Every scene names its primary visual object, different from neighbors (R11)
- [ ] `scripts/visual_diversity_check.py` passes before checkpoint (gate)

### assets
- [ ] Footage selected BY TOPIC of the episode, not generic filler (R6)
- [ ] No recognizable person close-up; no foreign logo prominent; no political symbols (NICHE_corporate-falls.md)
- [ ] On-screen text planned as `text_card`, never generated image (R7)
- [ ] Each footage asset has `provider`, `license`, `original_url` in manifest

### edit
- [ ] Cut points align with narration turns (R8)
- [ ] ≥ 3 pace changes in first minute (R8)
- [ ] `subtitles.enabled = false`; `options.subtitle_burn = false` (R12)
- [ ] Music ducking configured; music not overpowering narration
- [ ] No sub-1 s flashes unless in `dramatic_flashes`; holds 2.5–6.0 s for b-roll/archive

### compose
- [ ] `options.subtitle_burn = false` passed to `video_compose` (R12)
- [ ] No debug overlays (R13)
- [ ] `qa_check.py` passes (ffprobe, duration, audio, non-black frames)
- [ ] `scripts/visual_diversity_check.py` passes (blocking gate)
- [ ] Manual slop review: watch the render end-to-end; confirm no repeating blue background/template, natural rhythm, every frame matches narration

---

## Gate Reminder (Binding)

The `compose` stage for corporate-falls is gated: `qa_check.py` AND `visual_diversity_check.py` must both pass before compose is marked complete (`pipeline_defs/corporate-falls.yaml`). `human_approval_default` for `publish` remains `true`; publish stays `awaiting_human` / `dry-run`.
