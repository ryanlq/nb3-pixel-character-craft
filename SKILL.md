---
name: nb3-pixel-character-craft
description: >-
  Use this skill when creating, restyling, animating, or extracting true-pixel 2D game
  character sprite sheets (Isometric 8-direction, Top-Down 4-direction, or 2D Side-Scroller
  MapleStory-style Chibi idle/walk/run/jump cycles and universal everyday NPC actions) with
  Nano Banana 3 (NB3). V2 bundles 12 studio-grade Style Starter character templates (5 body
  archetypes: 32x32 Chibi, 48x48 Cozy RPG, 64x64 Studio Iso/RPG, 128x128 Heroic HD, and V2
  64x64 2D Side-Scroller Chibi) paired with 100% clean-room CC0 2-Bone IK greyscale mannequins,
  native-pitch lossless virtual-grid extraction, auto-mirroring sprite sheet assembly, and
  game-engine import parameters.
---

# Nano Banana 3 Pixel Character Craft V2 (`nb3-pixel-character-craft`)

**Pick a Studio Style Starter → Restyle it into your character in Nano Banana 3 → Stamp onto CC0 `iso8` / `topdown4` / `side2` 2-Bone IK Mannequins → Extract & Auto-Assemble a game-ready sprite sheet.**

- **What's New in V2 (`v2.0.1`)**:
  - **🆕 3rd Camera Perspective — `side2` (`side_chibi_64`, MapleStory-Style 2D Side-Scroller Chibi!)**: Decoupled `head_yaw = 24°` (cute 3/4 face showing both glossy eyes) + `body_yaw = 72°` (flat 2D platformer ground, `pitch = 0`), symmetric `1px` UP/DOWN bounce (`180ms/f`), protruding chubby hands on passing frames (`f0/f2`) so long hair & dark clothes never swallow hands, **4 full CC0 cycles (`idle`, `walk`, `run`, `jump`)**, and **ONLY 1 NB3 `1×4` call for complete Left + Right animation!**
  - **🆕 V2 Native-Pitch Auto-Extractor (`--auto-pitch`)**: Gradient-autocorrelation detects NB3's exact rendered virtual-pixel block size automatically + strict per-slot clamping (prevents wide curly hair neighbor bleed) + enclosed magenta-hole cleanup + outer black/warm outline JPEG despill (`0.00%` leak, `0.00px` X-jitter!).
  - **V5.3 Rock-Solid Head + `S / N` Symmetry + Single-Shot `2×4` (`iso8` / `topdown4`)**: 50% lower generation cost (`5 calls` for full 8-dir `iso8`, `3 calls` for full 4-dir `topdown4`), true `56–59px` `studio_64` scale parity, symmetric `1px` arm-torso & inner-thigh seams on `S / N` views, balanced `S / N` stride foreshortening, and **`0.00px` horizontal head/eye wobble** (natural vertical `1–2px` bob only) across all 1,152 isometric/top-down frames.
- **3 camera perspectives**: `iso8` (2:1 Isometric 8-dir) · `topdown4` (3/4 Top-Down 4-dir) · **`side2` (2D Side-Scroller 2-dir R/L)**.
- **5 iconic body archetypes**: `chibi_32` · `cozy_48` · `studio_64` *(Flagship)* · `heroic_128` · **`side_chibi_64` *(V2 2D Side-Scroller)***.
- **12 bundled Style Starters** (`4 archetypes × 3 styles`: Japanese Urban, Eastern Xianxia, Western Fantasy) + **2 bonus Xianxia `studio_64` starters** in [STARTER_CATALOG.json](./starters/STARTER_CATALOG.json).
- **14 universal everyday NPC action skeletons** (`studio_64`, `propScope: none | handheld`) in [ACTIONS_CATALOG.json](./mannequins/actions/ACTIONS_CATALOG.json).

---

## 0. Mandatory Agent Protocol (Read Before Generating Anything!)

1. **Interactive 4-Question Onboarding** — If the user gives a broad request (e.g., *"make a pixel game character"*), NEVER guess blindly or burn image credits immediately. Ask/confirm these 4 choices first:
   - **Perspective**:
     - `iso8` (Isometric 8-dir — **5 NB3 calls/cycle** via `2×4`),
     - `topdown4` (Top-Down 4-dir — **3 NB3 calls/cycle** via `2×4`), OR
     - **`side2`** (2D Side-Scroller Chibi / MapleStory style — **ONLY 1 NB3 call/cycle** via `1×4`, Left auto-mirrored!)?
   - **Body Archetype**: `chibi_32` (`32×32`), `cozy_48` (`48×48`), `studio_64` (`64×64`, Flagship Iso/Top-Down), `heroic_128` (`128×128`), or **`side_chibi_64`** (`64×64`, ~1.8-head 2D Side-Scroller)?
   - **Starting Point**: Restyle one of our bundled **Style Starters** (or a locked `side2` style master!) OR use the user's own character photo / sprite (`ref1`)?
   - **Animation Scope**: Single-direction **Pilot Test** (**2 calls**!), full **Walk** cycle, **Walk + Run + Idle (+ Jump for `side2`)**, or **Universal Everyday NPC Actions** (`studio_64`, 1–2 calls each)?
2. **Strict Workspace Isolation** — **NEVER write user character files into the installed Skill directory!** Create a clean output folder inside the user's current project workspace (e.g., `./pixel_chars/<char_id>/{raw,strips,out}`) and only **read** `starters/`, `mannequins/`, and `tools/` from `<SKILL_DIR>`.
3. **Mandatory Pilot Gate (Anti-Waste Brake)** — Always verify **Step 1 (`ref1` character design)** AND **1 canonical direction (`SE` for `iso8`, `S` for `topdown4`, `R` for `side2`)** with the user BEFORE batch-generating remaining directions or cycles!
4. **Dual-Channel NB3 Execution (Works Everywhere!)**:
   - **Mode A (Automatic — Agent has image generation tool / API)**: Agent invokes Nano Banana 3 directly (**`4:3`, `2K`** for single-shot `2×4` cards; **`16:9`, `2K`** for `side2` `1×4`, `heroic_128` `h0/h1`, or 4-frame actions; **`1:1`, `1K`** for `ref1`), then runs extraction & assembly automatically.
   - **Mode B (Zero-API Web Relay — Claude Code / Cursor / Gemini / Flow web)**: Agent outputs exact local file paths for **Image 1** and **Image 2** (`mannequins/.../ref2_*.png`) plus the ready-to-copy prompt, tells the user where to save each downloaded image inside `./pixel_chars/<char_id>/raw/`, and once saved runs `extract_nb3_strip.py` + `assemble_sheet.py` automatically!

---

## 1. Choose Archetype, Perspective & Budget

Inspect [STARTER_CATALOG.json](./starters/STARTER_CATALOG.json) and [MANNEQUIN_CATALOG.json](./mannequins/MANNEQUIN_CATALOG.json).

### 5 Iconic Game Body Archetypes

| Archetype | Perspective(s) | Cell | Char Height | Proportions | Iconic Benchmarks | Recommended NB3 Card |
|---|---|---|---|---|---|---|
| **`chibi_32`** | `iso8`, `topdown4` | `32×32` | `22–26px` | `~1.8` heads | Pokémon GBA/DS, Zelda: Minish Cap | **`4:3 2×4`** (`104×78`, `22.2×`) ⭐ |
| **`cozy_48`** | `iso8`, `topdown4` | `48×48` | `33–39px` | `~2.2` heads | Stardew Valley, Eastward, Moonlighter | **`4:3 2×4`** (`140×105`, `16.5×`) ⭐ |
| **`studio_64`** *(Flagship)* | `iso8`, `topdown4` | `64×64` | `54–59px` | `~2.7` heads | Witchbrook, Sea of Stars, Chrono Trigger | **`4:3 2×4`** (`180×135`, `12.8×`) ⭐ |
| **`heroic_128`** | `iso8`, `topdown4` | `128×128` | `85–91px` | `~3.7` heads | Fire Emblem, Octopath HD, Castlevania | **`16:9 1×4`** `h0+h1` (`256×144`, `10.6×`) ⭐ |
| **`side_chibi_64`** *(V2 NEW!)* | **`side2`** | `64×64` | `54–58px` | `~1.8` heads | MapleStory, 2D Side-Scroller MMO/Platformer | **`16:9 1×4`** (`192×108`, `13.3×`) ⭐ |

### Generation Cost / NB3 Call Budget

| Deliverable | Canonical Dirs Generated | Auto-Mirrored Dirs | Total NB3 Calls (V2 ⭐) | Legacy `h0+h1` |
|---|---|---|---|---|
| **Full `side2` Walk / Run / Jump / Idle** (L + R × 4 frames) | `R` (1 dir, `1×4` card) | `L ← R` | **1 call** *(+1 `ref1`)* | — |
| **Pilot Validation** (`ref1` + 1 dir 8-frame `iso8`/`topdown4` walk) | `1` dir (`2×4` card) | — | **2 calls** | 3 calls |
| **Full `topdown4` Walk / Run / Idle** (4 dirs × 8 frames) | `S, E, N` (3 dirs) | `W ← E` | **3 calls** | 6 calls |
| **Full `iso8` Walk / Run / Idle** (8 dirs × 8 frames) | `S, SE, E, NE, N` (5 dirs) | `NW←NE`, `W←E`, `SW←SE` | **5 calls** | 10 calls |
| **1 Universal Everyday Action** (`studio_64`, 4 frames) | `SE` (2-dir) / `SE, NE` (4-dir) | `SW←SE`, `NW←NE` | **1–2 calls** | 1–2 calls |

---

## 2. The 5 Iron Laws of Nano Banana 3 Pixel Sprites

1. **Virtual-Pixel Block Law (`>= 10×` real px per virtual block at 2K)**: Always stamp onto our bundled `#FF00FF` `ref2` cards (`ref2_<cycle>_<DIR>_2x4.png` at `4:3 2K` for `iso8`/`topdown4`, `ref2_<cycle>_R_1x4.png` at `16:9 2K` for `side2`, or `_h0/_h1` for `heroic_128`). Never generate small sprites directly at 1×/2×.
2. **Resolution-Aware Pixel Face Budget**:
   - `chibi_32` & `cozy_48`: clean `1×2` dark vertical eyes (+ optional `1px` blush). **NO white sclera, NO eyebrows, NO mouth.**
   - `studio_64`: **56–59px lush studio craft** — expressive **jewel `2×3` colored anime eyes with a crisp `1px` white specular catchlight** framed by cheek side-locks, soft colored closed outlines, silky layered hair highlights. **ZERO cartoon mouth line, ZERO heavy eyebrows.**
   - `heroic_128`: full HD anime pixel eyes, delicate eyebrows, and subtle expression.
   - **`side_chibi_64` (`side2` MapleStory Style)**: bright porcelain skin with soft rosy cheek blush, big glossy anime eyes with white catchlights, **tiny cute `1–2px` neutral closed dot mouth (NO wide white-teeth grin!)**, glossy horizontal hair highlight band, and **crisp `1px` PURE SOLID BLACK (`#000000`) outer pixel outline all around hair, head, hands, body, and shoes**!
3. **`side2` Protruding Hands & Symmetric `1px` Bounce Law (V2)**:
   - Always keep `f0` & `f2` (passing frames) **`1px` HIGHER (UP)** and `f1` & `f3` (stride frames) **`1px` LOWER (DOWN)** — never `0px` stiff-frozen and never `3px` asymmetric limp!
   - Explicitly command **BOTH bright chubby hands clearly protruding outside hair/clothes on F1 & F3** (prevents long wavy hair or dark hoodies from burying the front hand and causing a single-frame flash on F4!).
   - For multi-character rosters in `side2`, pass your best verified `side2` sprite as **Image 1 (Art Style Master)** so all characters share identical pure-black hair outlines, porcelain skin, and zero hair shimmer!
4. **Natural Living Spine, Foot Planting & Long-Robe Readability (`iso8`/`topdown4`)**:
   - **NO "Chicken-Head" Freezing on `studio_64` / `heroic_128`**: Keep `--lock-head` OFF on `studio_64`/`heroic_128`. Reserve `--lock-head` for oversized hats on `chibi_32`/`cozy_48` OR optional rigid-head locking on `side_chibi_64` (where `--head-ratio 0.50` eliminates any 1px hair-highlight shimmer cleanly with `<1%` head boil!).
   - **Foot Planting (`Δy1 >= 0` on heel strikes)**: Keep `--sym-bob` OFF (default) and verify `floatingFootAlert == false`.
   - **Back-View Zero-Eyes (`iso8`/`topdown4`)**: For `N`, `NE`, `NW`, strictly command: `BACK VIEW ONLY — back of hair & clothing, ZERO eyes or face`.
5. **Native-Pitch Lossless Extraction & Honest Gait Physics QC**:
   - Extract every raw NB3 sheet with [extract_nb3_strip.py](./tools/extract_nb3_strip.py) (`--layout auto` automatically detects `4:3 2×4` vs `16:9 1×4`; `--archetype side_chibi_64` automatically invokes V2 `--auto-pitch` gradient autocorrelation, strict slot clamping, enclosed hole keying, and outer outline despill!).
   - Assemble & auto-mirror with [assemble_sheet.py](./tools/assemble_sheet.py) — supports `iso8`, `topdown4`, **`side2`**, `action2`, and `action4` with honest QC reporting.

---

## 3. End-to-End Workflows

### Path A — `iso8` / `topdown4` (4 Steps)
1. **Restyle a Style Starter (`ref1`)**: Pass `<SKILL_DIR>/starters/<arch>/<style>_nb3_card.png` as Image 1 (`1:1`, `1K`, **Template A1** in [prompt-templates.md](./references/prompt-templates.md)). Verify `ref1` with the user.
2. **Pilot Gate (1 Canonical Direction)**: Stamp `SE` (`iso8`) or `S` (`topdown4`) using `ref2_<cycle>_<DIR>_2x4.png` (`4:3`, `2K`, **Template B0**; use `_h0/_h1` for `heroic_128`). Extract:
```bash
uv run --with pillow --with numpy python <SKILL_DIR>/tools/extract_nb3_strip.py \
  --input pixel_chars/<char>/raw/<char>_<DIR>_2x4.jpg \
  --archetype <arch> \
  --output pixel_chars/<char>/strips/<char>_<DIR>_2x4.png
```
3. **Batch Remaining Canonical Directions**: `S, E, NE, N` (`iso8`, 4 calls) or `E, N` (`topdown4`, 2 calls). Remember Back-View Zero-Eyes for `N`/`NE`!
4. **Assemble & Auto-Mirror**:
```bash
uv run --with pillow --with numpy python <SKILL_DIR>/tools/assemble_sheet.py \
  --perspective <topdown4|iso8> \
  --archetype <arch> \
  --input-dir pixel_chars/<char>/strips \
  --prefix <char> \
  --output pixel_chars/<char>/out/<char>_walk.png \
  --emit-meta
```

### Path B — V2 `side2` 2D Side-Scroller Chibi (Only 2 NB3 Calls Total!)
1. **Create `ref1` (`1:1`, `1K`)**: Pass `<SKILL_DIR>/mannequins/side_chibi_64/side2/cards/ref_pose_idle_R.png` (+ optional Style Master or user photo) using **Template S1** in [prompt-templates.md](./references/prompt-templates.md). Lock `ref1` with the user.
2. **Generate Complete 4-Frame Walk / Run / Jump / Idle (`16:9`, `2K` · 1 Call!)**: Pass `Image 1 = ref1` and `Image 2 = <SKILL_DIR>/mannequins/side_chibi_64/side2/cards/ref2_<cycle>_R_1x4.png` using **Template S2**.
3. **Native-Pitch Extract & Auto-Mirror Left + Right (`256×128`)**:
```bash
uv run --with pillow --with numpy python <SKILL_DIR>/tools/extract_nb3_strip.py \
  --input pixel_chars/<char>/raw/<char>_walk_R_1x4.jpg \
  --archetype side_chibi_64 \
  --output pixel_chars/<char>/strips/<char>_R.png

uv run --with pillow --with numpy python <SKILL_DIR>/tools/assemble_sheet.py \
  --perspective side2 \
  --archetype side_chibi_64 \
  --input-dir pixel_chars/<char>/strips \
  --prefix <char> \
  --output pixel_chars/<char>/out/<char>_walk_side2.png \
  --emit-meta
# (Optional: add --lock-head if NB3 introduced subtle 1px hair-highlight shimmer; automatically uses head_ratio=0.50!)
```
- **Recommended `side2` walk playback**: **`180ms/frame` (`5.55 FPS`)** in-place or scrolling — check [engine-import-guide.md](./references/engine-import-guide.md) for Godot 4 / Unity / Phaser 3 import settings!

---

## 4. Universal Everyday NPC Actions (`studio_64` · 14 Templates)

Use `<SKILL_DIR>/mannequins/actions/cards/ref2_uni_*.png` (4-frame loops, see [ACTIONS_CATALOG.json](./mannequins/actions/ACTIONS_CATALOG.json)) with **Template D**:
- **`propScope: none`**: **STRICTLY ZERO furniture/chairs/tables/props** so sprites blend seamlessly with your scene's Y-sorted furniture.
- **`propScope: handheld`**: draw **ONLY the tiny handheld cup/bowl/skewer**; strictly zero tables or stools.
- Assemble 2-dir (`SE → SE, SW`) or 4-dir (`SE, NE → SE, SW, NE, NW`) with `--perspective action2` or `--perspective action4`.

---

## 5. Interactive Local Viewer & Custom Mannequins

- Preview all 12 Style Starters, all CC0 `iso8` / `topdown4` / **`side2`** mannequins, and the playable WASD sandbox:
```bash
cd <SKILL_DIR> && python -m http.server 8899
# Open http://127.0.0.1:8899/viewer/
```
- Regenerate or customize mannequins procedurally via `<SKILL_DIR>/tools/build_mannequin_library.py` (`iso8`/`topdown4`) and `<SKILL_DIR>/tools/build_side2_mannequins.py` (`side2`).

---

## 6. Cross-Platform Notes (Windows / Linux / macOS)

- **Interpreter**: the commands above use `uv run ... python` — `uv` picks the interpreter, so one line works on every OS. With a plain Python use `python` on Windows, `python3` on Linux/macOS.
- **Shell syntax**: the `\` line continuations are POSIX/bash. In Windows PowerShell write the command on one line or use `cmd.exe`.
- **Read-only skill installs**: the generators write into the repo by default. Use `build_mannequin_library.py --output-dir <DIR>` and `build_side2_mannequins.py --output-dir <DIR> --samples-dir <DIR>` to keep `<SKILL_DIR>` untouched (recommended when the skill lives in a read-only plugin folder).
- **Determinism**: mannequin generation is pixel-identical on Windows, Linux and macOS. PNG *bytes* may differ because Pillow versions emit different zlib streams — compare pixels, not bytes.
- **Fonts**: only the two QC comparison boards need a font. The tools auto-detect a CJK-capable TTF per platform and fall back to Pillow's built-in font; `--no-qc` skips the boards entirely.
- **Output paths**: an `--output` with no directory part writes into the current working directory; missing parent folders are created automatically.
- **Exit codes**: `assemble_sheet.py` exits `2` when the QC gate reports a warning (the sheet is still written). Read `qc.hint` / `qc.perRow` in the JSON report. Other tools exit `0` on success, `1` on error.
