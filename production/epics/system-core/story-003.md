---
title: "STORY-003: 碰撞检测系统修复与验证"
id: STORY-003
status: Ready
layer: Core
type: Logic
system: core
TR-ID: TR-005
ADR Governing Implementation: adr-001-game-architecture.md
Manifest Version: 2026-05-31
Last Updated: 2026-05-31
Test Evidence: tests/unit/core/collision_test.js
Dependencies: None
Out of Scope: 猎物生成逻辑、猎物AI行为
---

## Description
修复并验证碰撞检测系统，确保 eat/damage 碰撞判定正确。

## Acceptance Criteria
- [ ] `checkEatCollision`: prey.size <= player.size × player.getMaxEatRatio() 时可吃
- [ ] `checkEatCollision`: 距离判定使用 player.getEatRange()（含能力加成）
- [ ] `checkDamageCollision`: 不可食用且有害的生物接触时造成伤害
- [ ] `checkDamageCollision`: 不可食用但 size > player.size 的敌人接触时造成伤害
- [ ] 深渊巨口激活时 maxEatRatio 从 0.8 提升到 1.2
- [ ] 远古之力激活时 eatRange 翻倍
- [ ] 拟态伪装攻击状态（striking）时 eatRange ×3
- [ ] 海啸冲锋时所有猎物秒杀（跳过 size 检查）
