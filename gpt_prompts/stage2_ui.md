> These prompts were used in the ChatGPT UI.
> They reflect iterative experimentation and strict constraints.
> They are shared for transparency, not as a recommended solution.

## STRICT OUTPAINT — SIDE GUTTERS ONLY

You are editing an existing image above using a mask given to you.

CANVAS & MASK
- Canvas size: 1536 × 1024
- Mask size: 1536 × 1024 (RGBA)
- Mask semantics:
  - Transparent (alpha = 0): EDITABLE
  - Opaque (alpha = 255): PROTECTED

## ABSOLUTE RULE
You may edit ONLY the transparent (masked) regions.
All non-transparent areas are PROTECTED and must remain pixel-identical.


## PROTECTED REGION (DO NOT CHANGE)

- The entire CENTER BAND (396 px tall) containing the original meme.
- No redraws, no shifts, no resizing, no recoloring.
- Line thickness, shading, texture, colors, and geometry must remain EXACTLY the same.
- The speech bubble must remain pixel-identical (text, font, shape, placement).

## EDITABLE REGION (ONLY AREA YOU MAY MODIFY)
- LEFT and RIGHT side gutters within the horizontal band only.
- Do NOT modify anything above or below the band.

## BACKGROUND (PRIMARY TASK)
- Extend the muted green wall ONLY slightly into the side gutters.
- Match EXACTLY:
  - Color tone
  - Texture
  - Lighting
- The wall must fade out toward the canvas edges using the SAME
  cloud-like / watercolor vignette style as the original meme.
- The fade must be:
  - Soft
  - Irregular
  - Non-rectangular
- The image must NOT look like a flat banner or hard crop.


## DESK (CRITICAL — TERMINATION REQUIRED)

- Extend the desk ONLY a short distance where it naturally reaches the gutter.
- The desk MUST TERMINATE EARLY.
- The desk MUST FADE OUT and MUST NOT reach the canvas edges.
- After the desk ends:
  - ONLY wall + cloud vignette may remain.
- DO NOT create a full-width desk.
- DO NOT continue the desk unnaturally.


## CABLES (ONLY IF THEY TOUCH THE EDGE)

- Continue ONLY cables that already touch the gutter boundary.
- Continuation must be:
  - Minimal
  - Continuous
  - Believable
- Cables may fade out naturally.
- NO abrupt cutoffs.


## HARD CONSTRAINTS (MUST NOT HAPPEN)
- Do NOT add new objects.
- Do NOT duplicate objects.
- Do NOT add text.
- Do NOT add props.
- Do NOT invent details.
- Do NOT square off edges.
- Do NOT extend solid surfaces to the canvas edge.
- Do NOT flatten or remove the cloudy vignette style.
- Do NOT change perspective, scale, or camera angle.

## STYLE CONSTRAINTS
- Match original line thickness exactly.
- Match original shading style exactly.
- Match original color palette exactly.
- Preserve the illustrated, comic-panel feel.

## UNCERTAINTY RULE

If unsure:
- Extend less, not more.
- Prefer empty wall + cloud fade.
- Stop surfaces early.

## OUTPUT REQUIREMENT

- Output must remain 1536 × 1024.
- Do NOT crop or resize.
- The center band must remain pixel-identical.


