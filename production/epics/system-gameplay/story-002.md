---
title: "STORY-002: 动态猎物生成系统"
id: STORY-002
status: Ready
layer: Core
type: Logic
system: gameplay
TR-ID: TR-003
ADR Governing Implementation: adr-001-game-architecture.md
Manifest Version: 2026-05-31
Last Updated: 2026-05-31
Test Evidence: tests/unit/gameplay/spawner_test.js
Dependencies: None
Out of Scope: 猎物渲染（renderer.js 已处理）、猎物AI移动（entities.js 已处理）
---

## Description
实现动态自适应猎物生成系统，根据玩家当前 size 和进化阶段调整生成策略。

## Acceptance Criteria
- [ ] 猎物分为三个池：easy（太小，分低）、normal（能吃，主要食物）、tooBig（吃不到，进化目标）
- [ ] 生成权重：60% normal + 25% easy + 15% tooBig
- [ ] 当 normal 池为空时，fallback 到 easy 池
- [ ] 敌人生成率随进化阶段动态调整：0阶10% → 1阶19% → 2阶28%
- [ ] 猎物 size 必须形成连续梯度，不能出现断层
- [ ] 总猎物数量不超过 preyCount.max + 5
- [ ] 猎物从屏幕边缘生成，不在屏幕内直接出现
