# Pro Blender 3D Horror Pipeline (Matching & Surpassing @HorrorTales)

Based on `@HorrorTales`'s verified production stack (**Blender + Meshy AI + Character Creator + ZBrush + Premiere Pro**), upgraded for faster solo/small-team execution on macOS or Windows.

## 1. End-to-End Tool Stack

| Stage | Tool Used by @HorrorTales | Upgraded Solo/Indie Workflow |
| :--- | :--- | :--- |
| Script & Storyboard | Writer (Neha Singh) | 6-Act Formula + Shot-by-Shot Camera & Audio Cue Sheet |
| Creature / Monster 3D Mesh | **Meshy AI (Meshy 7)** + ZBrush | Generate base monster in Meshy AI (Text/Image to 3D with PBR textures), import `.glb`/`.fbx` into Blender, add glowing emissive eye spheres |
| Human Characters | **Character Creator (CC4)** | CC4, Ready Player Me, or MakeHuman + Mixamo auto-rigging + Blender Shape Keys for fear/blink/lip-sync |
| Environments & Props | **Blender** (custom + asset kits) | Blender + procedural foliage/cornfields, Poly Haven PBR textures (wet plaster, mud, rusty iron), Indian Hindi signboard textures |
| Lighting, Fog & Animation | **Blender EEVEE / Cycles** | Run `scripts/blender_horror_scene_kit.py` for instant World Volume Scatter, dual-temp lighting, 2.35:1 cameras, and compositor bloom/vignette |
| Voiceover & Sound Design | Manual Hindi Dubbing + **Premiere Pro** | Record regional Hindi voices (or ElevenLabs v3 Hindi with suspense tags) + layer sub-bass drones, crickets, footsteps, and silence drops in Premiere Pro or DaVinci Resolve |

## 2. Fast Meshy AI -> Blender Creature Setup

1. Prompt Meshy AI for a clean A-pose or T-pose creature mesh:
   > *"Gaunt quadrupedal Indian folklore horror monster, pale ash-gray wrinkled skin, hollow dark eye sockets, elongated skeletal fingers, tattered matted black hair, game-ready PBR textures, terrifying realistic style, T-pose."*
2. Export as **GLB/FBX** and import into Blender (`File -> Import -> glTF 2.0`).
3. Auto-rig in **Mixamo** or Blender **Rigify** (`Human Meta-Rig`), then add two small UV Spheres inside the eye sockets assigned to the `HT_Emissive_Predator_Eyes` material (`#FF7A00`, Emission Strength `12.0`).
4. Animate crawling/stalking loops in Blender's NLA Editor so you can reuse the monster across multiple shots and episodes (just like *KARAAL* and *KARAAL 2*).

## 3. Blender EEVEE Next Render Settings for Fast Cinema Quality

- **Resolution**: `1920x816` (true 2.35:1 Cinemascope) or `1920x1080` (16:9) or `1080x1920` (9:16 Reels) at **24 fps** (cinematic horror feel) or **30 fps**.
- **Color Management**: `AgX` View Transform, `Medium High Contrast` or `High Contrast` Look, Exposure `-0.35`.
- **Volumetrics**: World Volume Scatter with density `0.018` to `0.032`, Anisotropy `0.62`, and Clamped volumetric end distance (`120m`) for crisp light cones without noise.
- **Compositor**: Subtle `Glare` (Fog Glow, threshold `1.2`) to make glowing creature eyes and lanterns halo naturally in the mist, plus a soft edge vignette and light 35mm film grain.
