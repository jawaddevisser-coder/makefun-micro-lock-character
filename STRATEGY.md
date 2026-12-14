# Strategy — Lock the Character, Lock the Look

Competition: `u-jackxyz72-lock-the-character-lock-the-look-5384e976` ($2, winner-takes-all, blind rounds, gate 1–1000 chars, opened 2026-12-14T00:00Z).

## Competitor read
Blind rounds: no live field or interim leaderboard is visible, so the entry is built against the published judge brief instead of named rivals. Typical micro entries in this format either (a) give generic advice ("use a reference image, keep the same seed") without numbers, (b) spend the whole budget on visuals and drop sound/finish, or (c) describe a character but no reusable template. The brief explicitly penalizes dropping character, sound, or finish, and rewards numbered steps, defaults, and checkable rules over general advice.

## Why this formula
All five judge criteria are covered inside 998 characters, in brief order:
1. On-subject end to end: ref sheet → anchor → shot template → continuity → sound → finish → fixes.
2. Character consistency: front/side/back + 6-expression sheet, hero frame as character-reference (weight .8–.9) or LoRA (15–25 images, trigger), verbatim identity anchor with a filled original character (face, hair, chipped tooth, hex palette, outfit, prop, 3.5-head proportions), seed = base+shot#, image-to-video chaining from the previous last frame, wardrobe/props/background fixed per scene, eyeline/180° rule, match cuts, and a hard reject rule (drift in >1 anchor trait = regenerate).
3. Sound: one locked voice ID recorded in one session, dialogue density cap (≤12 words/5s, .3s pauses), lip-sync after picture lock with phoneme mouth shapes and close-up checks, room tone per place, music ducked -18dB, SFX only on visible action.
4. Visual quality: ordered finish chain (denoise → deflicker → interpolate pans only → upscale last) plus concrete export settings (1080×1920 H.264 CRF16, -14 LUFS).
5. Reusability/clarity: slot template `[ANCHOR]+[action+face+pose]+[size,lens,move]+[place,time,light]+[style]` with negative prompt, 3–5s shot default, and a 4-item troubleshooting checklist mapping symptom → fix.

Density choices: abbreviations and symbols (→, ≤, ↑/↓) buy room for numeric defaults, which the brief rewards; the example character is original and specific enough to copy the pattern from.
