
You are doing a CCGS (Claude Code Game Studios) independent review of an existing game project.

Project location: /home/sudong/cc/deep-evolution

This is a "Deep Evolution v2" game - a 2D underwater survival game where you start as a clownfish, eat smaller fish to grow, evolve through stages, and become the apex predator.

## Your Task

Follow the CCGS workflow to do a COMPREHENSIVE independent review:

### Step 1: Run `/adopt`
Check whether existing artifacts (code, config, design docs) are in the right internal format. Audit what exists vs what's missing.

### Step 2: Run `/project-stage-detect`
Determine what phase the project is in and what's missing entirely.

### Step 3: Run `/review-all-gdds`
Do a cross-system consistency check on all design documentation.

### Step 4: Full Code Audit
Read EVERY source file in js/ and check for:
1. **Bug fixes** - What's broken? What works incorrectly?
2. **Missing implementations** - What was promised but not delivered?
3. **Code quality issues** - Dead code, duplication, anti-patterns
4. **Architecture drift** - Does the code match the ADR (docs/architecture/adr-001-game-architecture.md)?
5. **Control manifest violations** - Does the code violate rules in docs/architecture/control-manifest.md?
6. **Performance issues** - Anything that would break 60 FPS?
7. **Missing features** - Compare against TR registry (docs/architecture/tr-registry.yaml)

### Step 5: Generate Review Report
Write a comprehensive review to: production/review/independent-review-2026-05-31.md

Include:
- Executive Summary (what you found)
- Critical Issues (bugs that break gameplay)
- Medium Issues (features incomplete or incorrect)
- Low Issues (code quality, naming, organization)
- Architecture Compliance (does code match ADR?)
- TR Registry Coverage (which requirements are met vs missing)
- Recommendations (prioritized list of what to fix)

IMPORTANT: 
- Do NOT fix anything. Just audit and report.
- Be thorough - read every file.
- Be honest - if the code is good, say so. If it has problems, list them all.
- This is an independent review, not a continuation of previous work.
