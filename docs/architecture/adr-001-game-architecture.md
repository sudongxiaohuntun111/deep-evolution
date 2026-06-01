# Architecture Decision Record: ADR-001

## Title
Game Architecture — Entity-Component-Loop Pattern

## Status
Accepted

## Context
The game is a 2D Canvas-based underwater survival game with evolution mechanics, ability systems, and particle effects. It needs to run at 60 FPS in browsers with no external dependencies.

## Decision
Use a class-based Entity-Component-Loop architecture:

- **Entities**: `Player`, `Prey`, `Decoration` classes with state and behavior
- **Systems**: Separate modules for rendering (`renderer.js`), collision (`collision.js`), input (`input.js`), particles (`particles.js`), audio (`audio.js`), UI (`ui.js`), evolution (`evolution.js`), collection (`collection.js`)
- **Game Loop**: Single `requestAnimationFrame` loop in `main.js` managing state machines

## Implementation Guidelines

### File Organization
```
js/
├── config.js       # Constants, prey types, evolution data, abilities
├── entities.js     # Player, Prey, Decoration classes
├── main.js         # Game loop, state machine, collision handling, spawning
├── collision.js    # Pure functions for overlap/eat/damage checks
├── renderer.js     # Canvas drawing for all entity types
├── input.js        # Keyboard + mouse + touch input handling
├── particles.js    # Particle system (bubbles, effects, trails)
├── audio.js        # Web Audio API sound generation
├── ui.js           # HUD, menus, evolution selection UI
├── evolution.js    # Evolution paths, thresholds, ability choices
└── collection.js   # Achievement tracking, form discovery
```

### Performance Rules
- No object creation in the game loop (pre-allocate pools where possible)
- Collision checks use squared distance (avoid sqrt)
- Particles capped at reasonable limits
- All rendering batched per frame

## Engine Compatibility
Vanilla JS / Canvas — no engine-specific APIs

## Dependencies
None

## Risks
- As the game grows, `main.js` may become too large. Consider splitting into state-specific modules if it exceeds 2000 lines.
- Canvas rendering at 60 FPS may struggle on low-end mobile devices.
