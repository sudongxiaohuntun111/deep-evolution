# Control Manifest

## Version
2026-05-31

## General Rules

### Required Patterns
- All constants defined in `config.js`
- Entity classes have `update()` and render via `renderer.js`
- Collision functions are pure (no side effects)
- Game state is managed by `Game` class in `main.js`

### Forbidden Patterns
- No global mutable state outside `CONFIG` and type definitions
- No DOM manipulation during gameplay
- No external asset loading
- No async operations in the game loop

### Performance Guardrails
- Frame budget: 16.67ms at 60 FPS
- Max prey on screen: `preyCount.max + 5`
- Particle systems self-clean dead particles
- No `Math.sqrt` in hot paths (use squared distance)

## Layer Rules

### Foundation (config, entities)
- `config.js` must define all constants before classes use them
- Entity constructors must initialize all properties

### Core (main loop, collision, input)
- Collision functions must be in `collision.js` (not in `main.js`)
- Input handling must support both keyboard and touch

### Feature (abilities, evolution, audio)
- Each ability must have: cooldown, visual effect, gameplay impact
- Evolution must preserve player position and reset score for next stage

### UI (menus, HUD, game over)
- UI rendering in `ui.js` only
- All UI text in Chinese (game target audience)
