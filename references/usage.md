# Usage and evidence schema

Optional reference extraction (requires FFmpeg): use original or authorized footage, record exact source/frame timestamps, and choose support/pass/exchange events by inspection.

```sh
ffmpeg -ss 00:00:01.250 -i authorized-reference.mp4 -frames:v 1 key-contact.png
```

For actual production, save five or more timecoded reference keys and a drawn white-box contact board, then set up the manifest consumed by `scripts/check_walk.py`:

- `canvas`: [width,height] in sprite pixels. `anchor`: [x,y] within canvas. `period_ms`: loop duration. `tolerance_px`: documented permitted planted foot error in target sprite pixel equivalent. `reference`: source, rights, fps, keyframes with time_s and event (demo uses original schematic reference, not real footage).
- `directions`: a dict with `front,left,right,back`. Each direction has ordered `frames`: at least four (time_ms, image PNG, layers bottom-to-top PNG, world [x,y], feet dict left/right coordinates, support left/right). World = intended projected movement in sprite-pixel coordinates, not the discrete sprite texture pivot. Feet coordinates are physical ground contact, measured relative to the same sprite canvas. If the game uses map units or scaling, project its positions first. Use same units for tolerance.
- `terminal`: a copy of the first image and feet, time_ms=period_ms, with world moved forward by one cycle. The terminal proves loop closure; it is not an extra playback frame. File paths are relative to manifest.
- `world` is an unwrapped, continuous trace: don't reset position to zero at the terminal frame. The checker tests each successive sample pair when the annotated support is unchanged, including the terminal boundary if applicable. More sampled frames give better coverage. It checks only annotated intervals, so validate visually and capture runtime measurements independently.
- Every layer must match canvas and be RGBA. The checker composites using Pillow in listed order, compares all four channels including transparent RGB, and reports strict pixel differences; compare a cross-app exported raster separately by pointing image to that export. A pass here does not prove cross-app equivalence elsewhere. No per-pixel tolerance silently converts a strict mismatch to PASS.
- Choose a tolerance using runtime scale (example 1 px at sprite resolution in a tiny synthetic scene); export measured world displacement from the real renderer, not an idealized calculation, for production checks.

Minimum evidence matrix: source rights & timecodes; white-box support/contact; base identity; front/left/right/back pose/occlusion; frame and layer integrity; loop; foot plant; actual runtime footage and turn/stop; true device if relevant; human sign-off. Report not assessed where evidence is unavailable. For modifications, rerun affected checks.

## Sample staged prompt

“Use this approved character image and my licensed continuous gait clip. First identify timestamped support/weight-transfer events, draw a white-box under the target game projection and make one left-direction sample. Keep the original character identity and fixed pivot. Show normal-speed/map-scale walking and support-foot measurements. Only after I approve that sample, produce other directions and reusable leg/shoe layers. Preserve editable source, exact output and separate technical/visual QA.”

## Negative test

After generating demo, change the world position of a same-support intermediate frame by 5 px in a copy of the manifest (e.g. front frame index 1). The checker should exit 1 with a foot-plant failure. A changed layer or reference raster should independently cause strict RGBA failure. These tests do not substitute for real art review.
