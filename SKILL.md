---
name: rpg-four-direction-walk
description: Produce and review four-direction non-pixel 2D RPG walking sprites from approved character art using a continuous motion reference, timestamped key poses, white-box anatomy, reusable lower-body layers, matched world stride and in-game foot-plant QA. Use for new or repaired front, back, left or right walking cycles, outfit variants, and motion asset delivery; not for general Live2D facial rigging.
---

# Four-direction RPG walk / 四向 RPG 行走动作

Use this repeatable method rather than inventing unrelated still frames. The goal is natural walking at actual game scale, preserving character identity and allowing safe reuse.

## 1. Intake and lock

Read applicable project rules and find the approved turnaround/base (face, hair, proportions, skin, outfit, angles and anchor). Record source version, dimensions, pivot, target perspective, game units and scale, and output format. If the base is unapproved, prepare only a disposable white-box. Work on one representative character/direction first; preview and request visual approval before extending. Never replace approved source art in place.

## 2. Reference → key poses → white-box

- Start from an authorized/licensed real continuous clip or original generated reference showing at least a full gait cycle, not the final output. Keep origin, permission, clip FPS and selected frame indices/timestamps. If no reference generation tool is available, use authorized footage or an original rig/white-box motion; accurately label it and do not claim it is live footage.
- Identify left support/contact, passing, right support/contact, passing, and return to the first pose. Additional liftoff/contact poses and in-betweens are encouraged for smoothness; do not blindly use equal timing if reference says otherwise. Mark hips, knees, ankles, shoulder, elbows, foot contact and support identity. Make a white-box in the camera projection. Check knee/hip flex, weight transfer over supporting foot, opposite arm swing and leg exchange. A seamless loop repeats the start pose; avoid a duplicated terminal frame in playback.
- Lock the gait timing before final artwork. Choose appropriate tool: video editor or local FFmpeg for key extraction, drawing or authorized image generation for original art, Krita/Photoshop/compatible layered file for editable source, Python/Pillow for deterministic exports/checks. Use an existing approved project toolchain when available. No specific generator is required.

## 3. Four directions and layered artwork

- Render the approved character in front (toward camera), left, right and back (away). Begin with one representative angle, then extend after sample approval; validate all four independently. Do not mechanically flip asymmetric hair, clothes or accessories.
- Retain same head/body identity, fixed canvas and consistent anchor (commonly ground point between feet); adapt measured proportions, not example pixel values. Use a single gait phase convention across directions, perspective-specific projected strides and independently correct occlusion.
- Separate rear limbs, torso, front limbs, clothing, head/hair, shoes, props where production requires it. Lower body/legs/shoes and motion timing can be reused for the same character and same lower-body outfit across upper-body gestures. Require independent checks when silhouettes, pants, skirts, perspective or collision shape change.
- Inspect seams, skin gaps, hidden limb art and interior linework, transparent edges, proper shoulder/elbow/hip/knee locations, sleeve deformation, silhouettes and contact points. Segment should not bend like a rubber tube. Export fully transparent RGBA PNG frames/atlas, timing and pivots, editable layers and clean composite. Test recomposition against the actual approved raster; if another compositor differs, report strict RGBA FAIL and visual approval separately.

## 4. Game-scale motion QA

Calculate movement from the gait: for each support interval, the projected world displacement + local planted foot displacement should hold the foot approximately fixed. Use a documented tolerance relative to target pixel/game scale. Test the actual engine/render path with real camera, sprite size, movement and direction changes. Do not use an arbitrary speed simply because the animation appears smooth in a standalone GIF. Compare normal-speed, slowed, full-size close-up and actual map-scale footage; inspect loop seam, sliding, duplicated frames, occlusion, feet at rest and turn/stop transitions. Test touch/device separately if required. Never call a mockup a live engine test.

## 5. Deliver and gate

Deliver reference provenance + selected timecodes, white-box board, original layered source, direction frames/atlas + timing/anchor manifest, normal-speed and game-scale previews, QA report and versions. Report each check PASS, FAIL, NOT_ASSESSED or N/A; technical/export PASS and human visual sign-off are distinct. Use only approved exact revisions; check affected rules again after changes. Record historical failures, preserve originals, and don't expand batches or publish without authorization.

For deterministic checks and the synthetic smoke test see [references/usage.md](references/usage.md). These helpers validate annotated foot contacts and compositing, not anatomy or artistic quality by themselves.
