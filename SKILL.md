---
name: horrortales-3d-cinema
description: Cinematic 3D atmospheric horror film and animation studio skill modeled on and upgrading @HorrorTales (KARAAL, KARAAL 2, Kaalmukhi, Anjaan Safar, YAKSHINI). Use whenever the user asks to create a 3D animated horror film, Indian or global mature 16+ horror short, Blender horror scene, real-time WebGL 3D horror animation, horror story script, folklore creature concept, or @HorrorTales-style cinematic horror video with voiceover, volumetric lighting, and exportable video.
---

# HorrorTales 3D Cinema

Create cinema-grade 3D animated horror short films, trailers, and vertical reels modeled on the recent visual peak of **@HorrorTales** (*KARAAL*, *KARAAL 2*, *Kaalmukhi*, *Anjaan Safar*, *YAKSHINI*, *Haunted Railway Bridge*) and upgraded beyond it with richer volumetric fog, PBR wet/grime shading, expressive character rigs, dynamic fire/flashlight bounce lighting, and 2.35:1 cinemascope camera grammar.

## When to Use

- The user wants a 3D animated horror short film, horror trailer, or 9:16 horror reel in the style of `@HorrorTales`.
- The user wants an instant zero-install 3D animated horror film in the browser with procedural 3D environments, volumetric lighting, spoken Hindi/Hinglish/English narration, horror SFX, and one-click `.webm` video export.
- The user wants a production-ready **Blender (`bpy`) 3D horror scene** with EEVEE Next / Cycles volumetric fog, lighting rigs, animated 2.35:1 cameras, compositor color grading, and Meshy AI / Character Creator asset hooks.
- The user wants a mature 16+ Indian or global folklore horror script, shot list, sound design sheet, or story concept grounded in authentic regional settings and dialogue.

## Dual-Engine Production Architecture

Choose the engine based on the user's goal (default to **Engine 1** when the user wants an immediate playable/exportable 3D animation without opening external software; use **Engine 2** when the user asks for Blender, `.blend`, 4K EEVEE/Cycles rendering, or a studio 3D pipeline):

1. **Engine 1 - Instant Zero-Install 3D Cinema (`.html`)**: Outputs a self-contained single-file WebGL2 / Canvas 3D horror film that runs directly in any browser with zero setup, featuring articulated 3D/2.5D-projected volumetric scenes, dynamic point/spot lights, glowing emissive creature eyes, rain/ember/fog shaders, synced voiceover + procedural Web Audio 3D horror SFX, bottom-only cinema subtitles, and one-click 30fps `.webm` export.
2. **Engine 2 - Pro Blender 3D Studio Pipeline (`bpy` + Meshy AI + Character Creator)**: Uses `scripts/blender_horror_scene_kit.py` to generate a complete Blender scene with `@HorrorTales`-grade World Volume Scatter fog, dual-temperature lighting (cold teal moonlight vs warm tungsten/kerosene/fluorescent practicals), animated cinemascope cameras with handheld noise, glare/vignette compositor nodes, and clean import anchors for Meshy AI creatures and rigged human characters.

## Non-Negotiable Quality Standards (Surpassing @HorrorTales)

Read `references/horrortales-style-bible.md` and `references/story-sources-and-formula.md` before building. Enforce these 8 upgrades on every project:

1. **Dual-Temperature Horror Color Grading**: Contrast exterior cold desaturated teal-blue volumetric moonlight (`#0b222c` to `#1d4654`) against sickly warm mustard-amber interior tungsten bulbs (`#d4a22a`), flickering greenish dhaba tube lights (`#b7d6b0`), or warm orange kerosene fire (`#ff6e1a`). Never light night scenes with flat gray ambient light.
2. **Volumetric Depth & Practical Light Cones**: Every night exterior requires exponential depth fog (`FogExp2` or Blender World Volume Scatter) so tree lines, cornfields, bridges, and village huts separate into 4 distinct silhouette planes. Flashlights, streetlamps, and lanterns must cast visible volumetric cones.
3. **Emissive Predator Eyes & Withholding**: Keep the monster/entity (Karaal, Chudail, Yakshini, Kaalmukhi, Nishachar) obscured in deep shadow or fog for the first 60% of the runtime. Reveal it first through pinpoint glowing amber/orange emissive eyes (`#ff8811`) or a fast quadrupedal roof/tree-line silhouette before any close-up attack.
4. **Cinematic 2.35:1 Shot Grammar (No Static Cameras)**: Alternate at least 6 distinct camera angles: Dutch-angle overhead interior establishing shot, barred-window POV looking into foggy fields, tight facial close-up with rim light and subtle eye movement, low-angle tension shot (under-table feet or creeping shadow), over-the-shoulder reveal toward a tree/corridor, and shaky handheld pursuit tracking shot.
5. **Upgraded Character & Surface Realism**: Eliminate the stiff, dry look of budget 3D shorts by adding continuous idle breathing, subtle head/eye micro-motion, specular wet-skin/sweat highlights, grime/normal maps on plaster walls, and authentic local props (iron charpai, hanging bulb, plastic dhaba chairs, Hindi signboards, Bullet motorcycle, railway skywalk railings, kerosene lantern).
6. **6-Act Mature 16+ Story Arc**: Follow the proven viral structure in `references/story-sources-and-formula.md`: (1) Cold Open Horror Tease, (2) Grounded Everyday Setup + Ignored Warning, (3) First Uncanny Anomaly / Spatial Trap, (4) Escalating Investigation + Dead-End Discovery, (5) Relentless Pursuit + Sacrifice / Fire-or-Water Survival Rule, (6) Chilling Cliffhanger Hook for Part 2.
7. **Authentic Regional Dialogue & Pacing**: Blend a deep, measured third-person Hindi narrator (*"Use koi andaza nahi tha ki..."*) with natural regional character dialogue (Haryanvi, Pahadi, Mumbai/Virar, or rural UP/MP cadence) instead of stiff robotic textbook Hindi. Keep suspense pauses real - let 1.5 to 3 seconds of footsteps, wind, or silence carry dread before a sting.
8. **Clean Cinema Frame & Synced Audio**: Keep the frame 100% pure cinema with zero HUD clutter or mid-screen text overlays. Place optional Hinglish/English subtitles cleanly at the bottom. Route voiceover and procedural horror SFX (45-55 Hz sub-bass drone, cricket/wind bed, footsteps, metal creaks, accelerating heartbeat, silence drop, dissonant screech) into the same audio mix.

## Workflow

1. **Lock the Creative Brief**: Define the story premise, folklore/entity type, authentic Indian or global location, protagonist, target format (`2.35:1` widescreen cinema or `9:16` vertical reel), duration, language (Hindi/Hinglish/English), and output engine (**Engine 1 Instant WebGL `.html`** or **Engine 2 Blender `bpy` Studio**).
2. **Draft the 6-Act Script & Shot List**: Write the scene-by-scene narration, regional character dialogue, camera angles, lighting temperature shifts, and audio cue timestamps using `references/story-sources-and-formula.md`.
3. **Build the 3D Animation**:
   - **For Engine 1 (Instant Browser 3D Film)**: Generate a self-contained single-file `.html` with WebGL2/Canvas 3D volumetric rendering, articulated rigs, animated 2.35:1 cameras, procedural Web Audio horror beds + speech synthesis/embedded voiceover, bottom subtitles, and one-click `.webm` export. Verify syntax cleanly before delivery.
   - **For Engine 2 (Blender Studio Pipeline)**: Adapt `scripts/blender_horror_scene_kit.py` for the specific story's environment, lighting, cameras, and animation timeline. Follow `references/blender-pipeline-guide.md` to guide Meshy AI creature generation, Character Creator/Mixamo rigging, EEVEE Next rendering, and Premiere Pro sound finishing.
4. **Quality Audit Before Delivery**: Confirm there are no flat-lit frames, no static frozen cameras during narration, clear voice-over-SFX balance, authentic location props, and a strong climax + cliffhanger ending.

## Gotchas

- **Avoid Over-Lit Night Scenes**: If shadows are brighter than `#122029`, horror tension collapses. Always crush blacks slightly while keeping rim light on the character's jawline and shoulders so silhouettes read clearly.
- **Avoid Generic Western Settings for Hindi Horror**: Ground rural and highway stories in recognizable local architecture (tiled roofs, tin-shed dhabas with Hindi banners, wooden machans, cornfields, railway footbridges, peeling lime-washed walls).
- **Keep Zero-Install Files Self-Contained**: For Engine 1 `.html` outputs, never depend on broken external image URLs or CORS-blocked MP3s that break `canvas.captureStream()` during `.webm` export.
- **Respect Blender API Versions**: In Blender 4.2+, use `BLENDER_EEVEE_NEXT` (with graceful fallback to `BLENDER_EEVEE`), and link volumetric scatter to the World shader Volume socket with low density (`0.015` to `0.035`) so lights do not wash out.
