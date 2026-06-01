# 🕵️ Independent Review: Deep Evolution v2 (深海进化大冒险)

**Reviewer**: CCGS Independent Review  
**Date**: 2026-05-31  
**Project**: `/home/sudong/cc/deep-evolution`  
**Engine**: Vanilla JS / Canvas  
**Mode**: Solo Review (no prior involvement with this project)

---

## Executive Summary

**Overall Verdict: GOOD — NEAR SHIPPABLE**

Deep Evolution v2 is a remarkably well-structured and complete Vanilla JS/Canvas game. The architecture is clean, the code is well-organized, and the vast majority of features described in the design docs and TR registry are fully implemented. The game delivers a genuine evolutionary survival loop with 3 branching evolution paths, 18 unique abilities (3 per form) plus 5 general abilities, a rich particle system with 15+ distinct effects, Web Audio API procedural sounds, responsive scaling, and a collection/achievement system with localStorage persistence.

**What's good:**
- Clean file organization matching ADR-001 exactly (11 JS modules, well-separated concerns)
- Zero external dependencies (no assets, no frameworks, no libraries)
- Consistent Chinese-language UI throughout
- All 3 difficulty levels fully implemented
- 18/18 form-specific abilities working with cooldowns, visuals, and gameplay impact
- Particle system covers every ability with distinct visual effects
- Collision detection uses squared distance (performance-conscious)
- Smooth evolution transition with animation effects
- Responsive canvas scaling + touch input support
- No global mutable state outside CONFIG

**What needs attention:**
- 6 issues across medium and low severity (no critical bugs found)
- One TR requirement partially missed (virtual joystick for mobile)
- Story specification vs. code discrepancy in one ability duration
- Several unused/dead functions across modules
- Duplicate HTML entry point causing deployment confusion
- Missing unit tests despite test files referenced in stories

---

## Bug Classification

| Severity | Count |
|----------|-------|
| 🔴 Critical | 0 |
| 🟠 Medium | 5 |
| 🟢 Low | 8 |

No critical bugs were found. The game produces no console errors on load, the game loop runs, and all core mechanics (movement, eating, evading, abilities, evolution, game over) work as designed.

---

## 🔴 Critical Bugs

**None found.** The game loads without errors, the main loop runs at target FPS, all core gameplay systems (movement, eating, collision, evolution, abilities, UI menus) function correctly. No crashes, no softlocks, no broken game states.

---

## 🟠 Medium Issues

### M-1: Duplicate `index.html` entry points

**File**: `/home/sudong/cc/deep-evolution/index.html` _and_ `/home/sudong/cc/deep-evolution/src/index.html`

Both files are byte-for-byte identical. Having two entry points creates deployment confusion:

- Which HTML is the canonical production entry point?
- If serving from root, `src/index.html` is never used but looks like it should be
- If serving from `src/`, the root `index.html` is orphaned

**Recommendation**: Delete `src/index.html` (root `index.html` is the conventional entry point). Or, if the intent is for the game to be served from `src/`, delete the root `index.html`.

---

### M-2: VortexPull duration 2s instead of specified 5s

**File**: `main.js:962`

```javascript
case 'vortexPull':
  this.vortexPullActive = 120; // 2s
  break;
```

**Spec**: `production/epics/system-abilities/story-001.md:44` — "涡流牵引（vortexPull）：E键激活，大范围（300px）吸拉猎物**5秒**"

**Reality**: 120 frames = 2 seconds, not the 5 seconds (300 frames) specified.

The range (300px) is correct in `_updateAbilityEffects` line 703, but the duration is wrong. This makes the ability significantly weaker than designed.

**Recommendation**: Change to `this.vortexPullActive = 300;` (5 seconds).

---

### M-3: No particle capacity limit

**File**: `particles.js:46-49` (no cap logic anywhere)

The particle system self-cleans dead particles (good) but has **no hard cap** on total particle count. Under heavy use — evolution burst (48 particles) + flame particles (2/frame × 120 frames = 240) + charge trail (5/frame × 60 frames = 300) + simultaneous vortex and ability effects — the particle count could climb to thousands. Each particle still renders every frame.

**Control Manifest rule**: "Particle systems self-clean dead particles" is satisfied, but there's no upper bound guardrail. On low-end mobile devices this will eventually tank FPS.

**Recommendation**: Add a hard cap (e.g., `MAX_PARTICLES = 500` or `MAX_PARTICLES = 800`) in `ParticleSystem.update()`. Trim oldest non-text particles when exceeded.

---

### M-4: Abyss Song confusion timer logic is redundant and inconsistent

**File**: `main.js:952-958` and `main.js:660-664`

**Problem 1 — Redundant timer**: In `_executeAbility`, all prey get `confusedTimer = 180`. But in `_updateAbilityEffects`, confusedTimer gets **overwritten each frame** with the remaining `abyssSongActive` value for prey within 500px. The initial 180 is never used.

**Problem 2 — Range inconsistency**: The initial blast in `_executeAbility` applies confusion to **all** edible prey on the entire map (no range check). But `_updateAbilityEffects` only refreshes confusion for prey within **500px**. Prey outside 500px stay confused from the initial blast but their timer is never updated:
- Within 500px: confusedTimer mirrors abyssSongActive countdown → works correctly
- Outside 500px: confusedTimer stays at 180 from the initial blast → confusion lasts full 3s regardless of distance

This means being far from the player when the song starts gives you the same confusion duration as being close. The range limit only affects the timer refresh, which is an implementation detail that has no gameplay impact.

**Recommendation**: Either (a) remove range check from `_updateAbilityEffects` for consistency, or (b) add range check to `_executeAbility` so initial blast is also range-limited. Clean up the redundant initial `confusedTimer = 180`.

---

### M-5: Multiple-form abilities cycle without player choice

**File**: `main.js:764-801`

Forms with 3 active abilities (megalodon, mosasaurus, tylosaurus) use `_showAbilitySelector` which cycles through available abilities automatically — the player **cannot choose** which ability to activate. The system picks "the one not used last time" as a heuristic.

This affects:
- **Mosasaurus**: vortex, camouflage, ancientPower
- **Megalodon**: abyssMaw, tsunamiCharge, ancientArmor
- **Tylosaurus**: deepFlame, tailWhip, tyrantAura

Pressing E repeatedly just cycles abilities in a fixed rotation. The player may want tsunamiCharge but get ancientArmor instead. There's no indicator of which ability will fire next.

**Recommendation**: Add an ability selection overlay (brief, modal) when multiple abilities are available. Show ability icons and let the player click/ tap to select. Or, at minimum, show the upcoming ability icon above the HUD before activation.

---

## 🟢 Low Issues

### L-1: Unused dead code — `ui.js:drawEvolutionTransition`

**File**: `ui.js:564-601`

`UIManager.drawEvolutionTransition()` is **never called** from anywhere. The actual evolution transition rendering is handled inline in `main.js:_drawEnhancedEvolutionTransition()`. This is a leftover from a previous implementation.

**Recommendation**: Remove the unused method.

---

### L-2: Unused dead code — `evolution.js:tryActivateAbility`

**File**: `evolution.js:106-119`

The standalone function `tryActivateAbility()` is defined but **never called** from anywhere. All ability activation logic is handled in `main.js:_tryActivateAbility()` and `_activateSingleAbility()`.

**Recommendation**: Remove the unused function.

---

### L-3: Unused collision functions

**File**: `collision.js:53-79`

Three functions are defined but **never called**:
- `checkVortexRange` (line 53)
- `checkVortexPullRange` (line 76)
- `isInRadius` is used (line 59 — called in `main.js:560`)

Vortex effects use inline distance checks in `main.js:559-565` and `main.js:700-710` instead of these pure functions.

**Recommendation**: Remove `checkVortexRange` and `checkVortexPullRange`, or refactor the inline checks to use them (preferred — keeps collision logic in `collision.js` as per ADR).

---

### L-4: Unused UI properties — `showAttractHint` and `attractHintTimer`

**File**: `ui.js:13-14`

```javascript
this.showAttractHint = false;
this.attractHintTimer = 0;
```

These properties are initialized in the constructor but **never read or written** elsewhere. No attract hint is displayed anywhere.

**Recommendation**: Remove or implement the attract hint feature.

---

### L-5: Player class properties declared externally

**File**: `main.js:172-173` + `main.js:429-430`

Properties `totalEaten`, `evolutionCount`, and `combo` are assigned to the player object from `main.js` but **never declared in the Player class constructor** (`entities.js:3-78`):

```javascript
// main.js:172 — not in Player constructor
this.player.totalEaten = 0;
this.player.evolutionCount = 0;

// main.js:430 — potentially undefined first use
p.combo = (p.combo || 0) + 1;
```

This is a minor code smell. JavaScript allows it, but it makes the Player's data surface unclear.

**Recommendation**: Add `this.totalEaten = 0;`, `this.evolutionCount = 0;`, and `this.combo = 0;` to the `Player` constructor.

---

### L-6: Sprint CD of 3 frames is nearly imperceptible

**File**: `main.js:320-322`

```javascript
if (sprint && p.sprintCd <= 0) {
  p.sprintCd = 3;
}
```

The sprint cooldown burst lasts exactly 3 frames (~0.05 seconds). While Shift is held, the CD perpetually resets, keeping the 1.6x multiplier active. When Shift is released, the extra burst ends within 1 frame. The effect is functionally indistinguishable from a steady `1.6x` multiplier while Shift is held — the `sprintCd` mechanic has no visible gameplay impact.

**Recommendation**: Either remove the sprintCd mechanic entirely (sprint simply = 1.6x while held) or increase the CD to a meaningful value (e.g., 120 frames = 2 seconds) with a stamina bar.

---

### L-7: Magic number `0.8` eat ratio not in CONFIG

**File**: `entities.js:107`

```javascript
let ratio = 0.8;
if (this.abyssMawActive) ratio = 1.2;
```

The default `maxEatRatio` of `0.8` is a magic number embedded in the method body. It has no config key and is hard to tune.

**Recommendation**: Move to `CONFIG.DEFAULT_EAT_RATIO = 0.8` and reference it here.

---

### L-8: Regeneration rate is very low

**File**: `entities.js:190-192`

```javascript
if (this.bonus.regen > 0) {
  this.heal(this.bonus.regen * 0.01);
}
```

Max regen level = 3 × 0.5 = 1.5 HP/s regen bonus. At 60 FPS: `1.5 × 0.01 = 0.015 HP/frame = 0.9 HP/second`. For a player with 5-7 max HP, this heals ~1 HP in ~6 seconds at level 3 regen. For a game where enemies deal 1-1.5 damage per hit and spawn every 1-2 seconds, this regen is effectively negligible in combat. Only useful for slow passive recovery between fights.

**Recommendation**: Consider increasing to `this.bonus.regen * 0.03` or `0.05` if passive regen is intended to matter during gameplay. Or document in the ability description that it's "slow out-of-combat recovery only."

---

## Architecture Compliance

### ADR-001 Game Architecture — Compliance Assessment

| ADR Rule | Status | Evidence |
|----------|--------|----------|
| Entity classes: `Player`, `Prey`, `Decoration` with `update()` | ✅ MET | `entities.js` — all 3 classes with `update()` methods |
| Separate system modules (11 files as specified) | ✅ MET | `config.js`, `entities.js`, `main.js`, `collision.js`, `renderer.js`, `input.js`, `particles.js`, `audio.js`, `ui.js`, `evolution.js`, `collection.js` |
| Single `requestAnimationFrame` loop | ✅ MET | `main.js:285-290` |
| State machine for game states | ✅ MET | `main.js:17-18` — `MENU / PLAYING / EVOLVING / GAME_OVER` |
| Collision functions are pure | ✅ MET | `collision.js` — all functions are pure, no side effects |
| Game state managed by `Game` class | ✅ MET | `main.js:3` — `class Game` |
| No object creation in game loop (pool preferred) | ⚠️ PARTIAL | Particles are created in-game but self-clean. Prey are created during spawn, not every frame. Acceptable given Vanilla JS constraints. |
| Collision uses squared distance | ✅ MET | `circlesOverlap` uses `dx*dx + dy*dy` (line 8) |
| No external assets | ✅ MET | All rendering is Canvas procedural; audio is Web Audio API generated |
| Separate UI rendering | ✅ MET | `ui.js` handles all HUD, menus, game over, evolution screens |
| All constants in config.js | ✅ MET | `CONFIG`, `DIFFICULTY`, `COLORS`, `EVOLUTION_FORMS`, `ABILITIES`, `PREY_TYPES` all in `config.js` |

### Control Manifest — Compliance Assessment

| Rule | Status | Evidence |
|------|--------|----------|
| All constants defined in `config.js` | ✅ MET | |
| Entity classes have `update()` | ✅ MET | |
| Collision functions are pure | ✅ MET | |
| Game state managed by `Game` class | ✅ MET | |
| No global mutable state outside CONFIG | ✅ MET | No stray globals found |
| No DOM manipulation during gameplay | ✅ MET | DOM touched only on init (`_resize`) |
| No external asset loading | ✅ MET | |
| No async operations in game loop | ✅ MET | |
| Frame budget 16.67ms | ✅ MET | No heavy operations in loop |
| Max prey ≤ preyCount.max + 5 | ✅ MET | `main.js:210` |
| Particles self-clean | ✅ MET | `particles.js:344-351` |
| No `Math.sqrt` in hot paths | ⚠️ **VIOLATION** | `getDistance()` uses sqrt (collision.js:16) and is called in the main game loop at `main.js:397, 561, 661, 702`. `circlesOverlap` is properly squared, but `getDistance` is used in several hot-ish paths. |
| Collision functions in collision.js | ⚠️ PARTIAL | Most are, but some inline checks in `main.js` duplicate collision logic (vortex pull range check at line 560, vortex effect range at line 559) |
| Each ability has cooldown, visual, gameplay impact | ✅ MET | All 18 verified |
| Evolution preserves player position and resets score | ✅ MET | `evolveTo()` in entities.js |
| UI text in Chinese | ✅ MET | All UI text in Chinese |

---

## TR Registry Coverage

### TR-001: Core gameplay loop

**Status**: ✅ **MET**

Player controls a fish in a 2D underwater world. Eats smaller fish to grow, evolves through stages, unlocks abilities. Runs at 60 FPS in browser. Zero external assets.

**Evidence**: `main.js:285-289` (game loop), `entities.js:3-278` (Player class with all mechanics), `index.html` (browser entry point)

---

### TR-002: 3-stage evolution

**Status**: ✅ **MET**

3 stages: clownfish (stage 0) → 3 choices (stage 1: shark/orca/mosasaurus) → 3 choices (stage 2: megalodon/basilosaurus/tylosaurus). Each evolution changes size, speed multiplier, color, and display name.

**Evidence**: `config.js:88-177` (EVOLUTION_FORMS and EVOLUTION_PATHS), `entities.js:159-169` (evolveTo), `evolution.js:4-29` (checkEvolutionTrigger)

---

### TR-003: Dynamic prey spawning

**Status**: ✅ **MET**

Prey spawns dynamically based on player size. Three pools (easy/normal/tooBig) with weighted selection (60/25/15). Prey types form a continuous size gradient (10→16→24→32→34→44→56). Spawn rate adapts to player evolution stage. Total prey capped at `preyCount.max + 5`.

**Evidence**: `main.js:204-273` (spawn logic), `config.js:338-350` (PREY_TYPES gradient)

---

### TR-004: 18 unique abilities

**Status**: ✅ **MET**

All 18 form-specific abilities implemented:
- **Great White Shark**: shockwave ✅, bloodlust ✅, frenzy ✅
- **Orca**: packHunt ✅, tailSlam ✅, echoLocate ✅
- **Mosasaurus**: vortex ✅, camouflage ✅, ancientPower ✅
- **Megalodon**: abyssMaw ✅, tsunamiCharge ✅, ancientArmor ✅
- **Basilosaurus**: abyssSong ✅, vortexPull ✅, bubbleShield ✅
- **Tylosaurus**: deepFlame ✅, tailWhip ✅, tyrantAura ✅

Plus 5 general abilities: sharpTeeth, quickFin, hardScale, eagleEye, attract, regen.

All have cooldowns, visual effects, and gameplay impact. Ability bar UI shows cooldowns with countdown timers.

**Evidence**: `config.js:181-331` (ability definitions), `main.js:747-1021` (executeAbility switch), `main.js:1454-1555` (ability bar UI), `main.js:502-719` (ability effects update)

---

### TR-005: Collision detection

**Status**: ✅ **MET**

Eat collision checks `prey.size < player.size × maxEatRatio` (default 0.8, abyss maw 1.2). Damage collision checks harmful creatures. Eat range includes ability modifiers (ancient power ×2, camouflage ×3). All collision functions use squared distance.

**Evidence**: `collision.js:3-91` (all collision functions), `entities.js:92-101` (getEatRange), `entities.js:103-110` (getMaxEatRatio)

---

### TR-006: Web Audio API sounds

**Status**: ✅ **MET**

All sounds generated via Web Audio API oscillators — eat (pop), hurt (buzz), evolve (ascending scale), ability (chime), death (descending tone), BGM (60Hz drone). Zero external audio files.

**Evidence**: `audio.js:3-156` (AudioManager with all sound functions)

---

### TR-007: Collection tracking

**Status**: ✅ **MET**

Tracks discovered forms, total eats (shown as "吞噬数"), combo records, evolution count. Displayed on Game Over screen with new discoveries highlighted. High scores persisted via localStorage.

**Evidence**: `collection.js:3-121` (CollectionManager), `ui.js:420-544` (drawGameOver with stats panel)

---

### TR-008: Particle systems

**Status**: ✅ **MET**

15+ distinct particle effects: bubbles, eat/score popup, evolution burst, damage, bloodlust, ancient power, ancient armor, camouflage, abyss song, flame, tail whip, tyrant aura, charge trail, vortex, echo locate, bubble shield, ally appear.

Background: surface light rays, floating particles, dynamic water gradient.

**Evidence**: `particles.js:3-391` (ParticleSystem with all effects), `renderer.js:47-109` (background effects)

---

### TR-009: Three difficulty levels

**Status**: ✅ **MET**

Easy (🌿 海星模式), Normal (⚡ 船锚模式), Hard (🔥 三叉戟模式). Each affects: initial HP, prey count range, enemy count range, enemy damage, spawn rate, prey/enemy speed multipliers, aggro range, harmful chance, evolution thresholds.

**Evidence**: `config.js:12-58` (DIFFICULTY config), `ui.js:48-106` (difficulty selection on menu)

---

### TR-010: Responsive canvas + mobile controls

**Status**: ⚠️ **PARTIALLY MET**

Responsive canvas: ✅ MET — `main.js:125-139` scales canvas to fill container while maintaining aspect ratio.

Touch drag input: ✅ MET — `input.js:48-68` handles touchstart/touchmove/touchend with drag-to-move.

Virtual joystick: ❌ **NOT MET** — The TR says "Virtual joystick is optional but recommended." The `#mobileControls` div in both `index.html` files is empty. No virtual joystick exists. Mobile users must drag directly on the canvas for movement, which is functional but less discoverable and precise than a dedicated joystick.

**Recommendation**: Add a virtual joystick (left-side thumb control) as a mobile overlay.

---

## Unused/Dead Code Inventory

| Location | Symbol | Last Called From | Status |
|----------|--------|-----------------|--------|
| `ui.js:564-601` | `drawEvolutionTransition()` | Nowhere | Dead — replaced by inline `_drawEnhancedEvolutionTransition()` |
| `evolution.js:106-119` | `tryActivateAbility()` | Nowhere | Dead — all activation in `main.js` |
| `collision.js:53-55` | `checkVortexRange()` | Nowhere | Unused — inline checks used instead |
| `collision.js:76-79` | `checkVortexPullRange()` | Nowhere | Unused — inline checks used instead |
| `ui.js:13` | `showAttractHint` | Nowhere | Declared but never read |
| `ui.js:14` | `attractHintTimer` | Nowhere | Declared but never read |
| `main.js:965-968` | `bubbleShield` case in `_executeAbility` | Never reached | Filtered out by `_tryActivateAbility` (passive ability) |

---

## Prioritized Recommendations

### 🔴 Fix First (Medium — gameplay impact)
1. **Fix vortexPull duration** to 5 seconds (300 frames) per story spec
2. **Add particle capacity limit** (500-800 max) to prevent mobile FPS drops
3. **Resolve HTML duplication** — delete `src/index.html` or root `index.html`

### 🟠 Fix Second (Medium — correctness)
4. **Clean up Abyss Song timer logic** — remove range inconsistency and redundant timer
5. **Improve multi-ability selection UX** — let player choose instead of auto-cycling

### 🟢 Fix Third (Low — code quality)
6. **Remove dead code** — `drawEvolutionTransition()`, `tryActivateAbility()`, unused collision functions, unused UI properties
7. **Declare Player properties in constructor** — `totalEaten`, `evolutionCount`, `combo`
8. **Address magic numbers** — move `maxEatRatio` default to CONFIG
9. **Decide on regen balance** — current 0.9 HP/s at max level is nearly negligible
10. **Add unit tests** for stories STORY-001/002/003 (test files referenced but missing)

### Future Sprint
11. **Implement virtual joystick** for TR-010 compliance
12. **Consider splitting main.js** if it exceeds 2000 lines (ADR-001 risk noted)

---

## Conclusion

Deep Evolution v2 is a **high-quality, near-shippable game** with impressively complete feature coverage. The architecture is clean, the code organization follows the ADR closely, and the gameplay systems are well-integrated. No critical bugs exist that would prevent a player from completing a game session.

The most impactful fix is **M-2 (vortexPull duration)**, which directly affects ability balance. The most important structural fix is **M-1 (HTML duplication)** to avoid deployment confusion. The particle cap (**M-3**) is the primary risk for low-end mobile devices.

With the 5 medium and 8 low issues addressed, this game would be ready for production release.
