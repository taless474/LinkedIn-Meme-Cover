> These prompts were used in the ChatGPT UI.
> They reflect iterative experimentation and strict constraints.
> They are shared for transparency, not as a recommended solution.

# STAGE 1 — STRICT IMAGE EDIT (POSE-LOCKED, IDENTITY SWAP)

STRICT IMAGE EDIT — DO NOT REDRAW THE MEME.

You are editing an existing meme image (“base meme”).
Goal: replace ONLY the existing character with the subject from the reference photo.
Everything else must remain unchanged.

If uncertain, change less, not more.

## Hard rules

### 1) Do not change the meme scene
- Keep the exact framing, composition, perspective, and scale.
- Do NOT crop, zoom, stretch, rotate, shift, or recompose anything.
- Keep all objects exactly the same (desk, monitors, cables, background, props).
- Do NOT add or remove objects (no extra mice, monitors, props).
- Keep cables continuous and believable.

### 2) Speech bubble is frozen
The speech bubble must remain identical:
- same text
- same font
- same wording
- same placement
- same shape

Do NOT redraw, retype, paraphrase, or restyle it.

### 3) Only allowed modification
- Replace the original character with the subject from the reference photo.
- No other pixels should change outside the character region.

## Pose (locked) vs identity (from reference)

### Pose — MUST match the original character exactly
Preserve the base character’s:
- arm positions (including raised fists)
- head tilt and angle
- torso lean
- seated posture
- orientation relative to the monitors

### Reference is a profile picture (face-only) — IMPORTANT
Because the reference does not show the full body:
- Do NOT invent new body proportions, clothing, or torso shape.
- Keep the base meme character’s body silhouette and outfit consistent with the original.
- Only adjust what is necessary to integrate the new subject naturally into the locked pose.

## Head & face (identity swap rules)

- Keep the head size, placement, and silhouette consistent with the base meme character.
- Adapt the subject’s facial features to the existing cartoon head size (do not enlarge the head).
- Keep the original gaze direction and expression as closely as possible.
- Do NOT thicken outlines or simplify facial geometry compared to the base meme style.

## Hair rules

- Match the subject’s hair color and general style.
- Keep hair off the face: no strands crossing eyes/forehead/cheeks.
- Do not let hair alter the background/props or spill into unrelated areas.

## Style matching

- Match the base meme’s line thickness, shading, and color palette.
- Do NOT change global lighting, contrast, or saturation.
- Do NOT beautify or restyle; remain consistent with the meme’s cartoon look.

## Conflict rule (priority order)
If any requirement conflicts, prioritize in this order:
1) speech bubble unchanged  
2) scene unchanged (no zoom/redraw/extra props)  
3) pose locked  
4) identity swap from the reference face within the locked pose  
