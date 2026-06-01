---
title: "STORY-001: 专属能力系统完整实现"
id: STORY-001
status: Ready
layer: Core
type: Logic
system: abilities
TR-ID: TR-004
ADR Governing Implementation: adr-001-game-architecture.md
Manifest Version: 2026-05-31
Last Updated: 2026-05-31
Test Evidence: tests/unit/abilities/ability_system_test.js
Dependencies: None
Out of Scope: 通用能力（利齿/神速/硬鳞等）——已在 config.js 中实现
---

## Description
实现所有进化形态的专属能力（共 20+ 个），每个能力必须有：冷却系统、视觉效果、实际游戏影响。

## Acceptance Criteria

### 大白鲨专属（3个能力）
- [ ] 冲击波（shockwave）：E键激活，震晕周围猎物2秒，有圆形扩散视觉效果
- [ ] 嗜血（bloodlust）：HP≤30%自动狂暴，E键也可强制激活5秒，加速+伤害免疫，红色粒子效果
- [ ] 狂暴撕咬（frenzy）：被动，吃大鱼（>玩家size×0.6）时获得50%额外积分，屏幕闪红

### 虎鲸专属（3个能力）
- [ ] 团队狩猎（packHunt）：E键激活，召唤AI虎鲸盟友15秒，盟友自动跟随并吃猎物
- [ ] 回旋尾击（tailSlam）：E键激活，击退周围敌人并眩晕1秒
- [ ] 回声定位（echoLocate）：被动，高亮显示最近的3个猎物

### 沧龙专属（3个能力）
- [ ] 深海漩涡（vortex）：E键激活，在玩家位置制造漩涡，拉近周围猎物
- [ ] 拟态伪装（camouflage）：E键激活，静止后隐身，移动时第一次攻击必中
- [ ] 远古之力（ancientPower）：E键激活，吞噬效果翻倍8秒

### 巨齿鲨专属（3个能力）
- [ ] 深渊巨口（abyssMaw）：E键激活，可吞略大的鱼（ratio 1.2），持续5秒
- [ ] 海啸冲锋（tsunamiCharge）：E键激活，直线冲刺，路径猎物秒杀
- [ ] 远古甲胄（ancientArmor）：E键激活，免疫伤害5秒

### 龙王鲸专属（3个能力）
- [ ] 深渊之歌（abyssSong）：E键激活，全屏小猎物混乱3秒（随机游动+减速）
- [ ] 涡流牵引（vortexPull）：E键激活，大范围（300px）吸拉猎物5秒
- [ ] 气泡护盾（bubbleShield）：被动，抵挡并反弹一次伤害

### 海底霸王龙专属（3个能力）
- [ ] 深海烈焰（deepFlame）：E键激活，喷射火焰灼烧路径上的猎物（持续伤害）
- [ ] 巨尾横扫（tailWhip）：E键激活，360°击飞周围所有单位
- [ ] 暴君威压（tyrantAura）：E键激活，全屏猎物减速50%持续5秒

### 共性要求
- [ ] 所有能力冷却时间必须在UI上显示
- [ ] 能力激活时必须有对应的粒子特效
- [ ] 能力激活时必须有对应的音效（通过 AudioManager）
