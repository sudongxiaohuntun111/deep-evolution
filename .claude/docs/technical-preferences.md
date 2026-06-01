# Technical Preferences

## Engine
Vanilla JS / Canvas (no framework)

## Language
JavaScript (ES6+)

## Build
No build step — static files served via HTTP

## Project Root
`/home/sudong/cc/deep-evolution`

## Source Directory
`js/` — all game logic

## Test Directory
`tests/unit/`

## Naming Conventions
- Classes: PascalCase (`Player`, `Prey`, `Game`)
- Files: camelCase (`main.js`, `config.js`, `collision.js`)
- Functions: camelCase (`checkEatCollision`, `spawnPrey`)
- Constants: UPPER_SNAKE_CASE (`CONFIG`, `PREY_TYPES`)

## Performance Budgets
- Frame budget: 16.67ms (60 FPS target)
- Max entities on screen: 50 prey + 1 player
- No external assets — all rendering is procedural Canvas

## Engine Specialists
Since this is Vanilla JS / Canvas (no engine), no engine specialist is needed. The `gameplay-programmer` agent handles all implementation.

## Forbidden Patterns
- No external library dependencies (no Phaser, no Three.js)
- No async/await in game loop (must be synchronous)
- No DOM manipulation during gameplay (Canvas only)
- No global state outside CONFIG/constants
