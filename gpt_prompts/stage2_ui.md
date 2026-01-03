> These prompts were used in the ChatGPT UI.
> They reflect iterative experimentation and strict constraints.
> They are shared for transparency, not as a recommended solution.

# STAGE 2 — STRICT OUTPAINT (SIDE GUTTERS ONLY, BAND-LOCKED)

You are editing an existing image using a provided RGBA mask.

## Canvas & mask
- Canvas size: 1536 × 1024
- Mask size: 1536 × 1024 (RGBA)
- Mask semantics:
  - Transparent (alpha = 0): EDITABLE
  - Opaque (alpha = 255): PROTECTED

## Absolute rule
You may edit ONLY the transparent (masked) regions.
All opaque/protected pixels must remain pixel-identical (no shifts, no redraws, no recolor).

## Protected region (do not change)
- The entire CENTER BAND (396 px tall) containing the meme scene is protected.
- No redraws, no shifts, no resizing, no recoloring.
- Line thickness, shading, texture, colors, and geometry must remain EXACTLY the same.
- The speech bubble must remain pixel-identical (text, font, shape, placement).

## Editable region (only area you may modify)
- Only the LEFT and RIGHT side gutters within the horizontal band.
- Do NOT modify anything above or below the center band.

## Primary task: background extension (wall + vignette)
- Extend the existing muted green wall ONLY slightly into the side gutters.
- Match EXACTLY:
  - color tone
  - texture/grain
  - lighting and shadow softness
- Preserve the original cloud-like / watercolor vignette style at the outer edges.
- The fade must be:
  - soft
  - irregular
  - non-rectangular
- The result must NOT look like a flat banner, hard crop, or rectangular fill.

## Desk termination (critical)
- Extend the desk ONLY a short distance where it naturally reaches into the gutter.
- The desk MUST TERMINATE EARLY and MUST NOT reach the canvas edges.
- The desk must fade out naturally (soft edge / vignette-style transition).
- After the desk ends:
  - ONLY wall + cloud/vignette fade may remain.
- Do NOT create a full-width desk.
- Do NOT continue the desk unnaturally.

## Cables (only if they touch the gutter boundary)
- Continue ONLY cables that already reach the editable boundary.
- Continuation must be:
  - minimal
  - continuous
  - believable
- Cables may fade out naturally; no abrupt cutoffs.
- Do NOT introduce new cables.

## Hard constraints (must not happen)
- Do NOT add new objects, props, characters, or text.
- Do NOT duplicate existing objects.
- Do NOT invent new details.
- Do NOT square off edges or create hard rectangular borders.
- Do NOT extend any solid surface (desk, shelves, etc.) to the canvas edge.
- Do NOT flatten, remove, or replace the cloudy vignette style.
- Do NOT change perspective, scale, or camera angle.

## Style constraints
- Match original line thickness exactly.
- Match original shading style exactly.
- Match original color palette exactly.
- Preserve the illustrated comic-panel feel.

## Uncertainty rule
If unsure:
- extend less, not more
- prefer empty wall + cloud fade
- stop solid surfaces early

## Output requirements
- Output must remain 1536 × 1024.
- Do NOT crop or resize.
- The protected center band must remain pixel-identical.
