#!/usr/bin/env python3
"""Generate professional 2D game assets as SVG → PNG using cairosvg."""

import os, cairosvg

ASSETS = os.path.expanduser('~/cc/deep-evolution/assets')

def svg_to_png(svg, path, w=128, h=128):
    """Render SVG to transparent PNG."""
    full = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="{w}" height="{h}">{svg}</svg>'
    cairosvg.svg2png(bytestring=full, write_to=path, output_width=w, output_height=h)
    print(f"  ✓ {path}")

def save_svg(svg, path, w=128, h=128):
    full = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="{w}" height="{h}">{svg}</svg>'
    with open(path.replace('.png', '.svg'), 'w') as f:
        f.write(full)
    svg_to_png(full, path, w, h)

sp = os.path.join(ASSETS, 'sprites')
de = os.path.join(ASSETS, 'decorations')
pr = os.path.join(ASSETS, 'prey')
ef = os.path.join(ASSETS, 'effects')
ui = os.path.join(ASSETS, 'ui')

# ═══════════════════════════════════════════
# FISH SPRITES (128×128, facing right)
# ═══════════════════════════════════════════

# 1. Clownfish - small cute fish
save_svg(f'''
  <defs>
    <linearGradient id="cf1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF7733"/>
      <stop offset="100%" stop-color="#E85520"/>
    </linearGradient>
    <radialGradient id="cf-eye" cx="50%" cy="40%" r="50%">
      <stop offset="0%" stop-color="#fff"/>
      <stop offset="100%" stop-color="#ddd"/>
    </radialGradient>
  </defs>
  <!-- Tail fin -->
  <path d="M18,64 L5,50 L5,78 Z" fill="#FF6622"/>
  <path d="M18,64 L5,50 L5,78 Z" fill="none" stroke="#CC4400" stroke-width="1.5"/>
  <!-- Dorsal fin -->
  <path d="M45,42 Q50,28 55,42" fill="#FF6622" stroke="#CC4400" stroke-width="1"/>
  <!-- Pectoral fin -->
  <ellipse cx="55" cy="75" rx="10" ry="5" fill="#FF8844" transform="rotate(20,55,75)"/>
  <!-- Body -->
  <ellipse cx="60" cy="64" rx="38" ry="24" fill="url(#cf1)"/>
  <!-- White stripes -->
  <path d="M40,42 Q38,64 40,86" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M62,42 Q60,64 62,86" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
  <!-- White face stripe -->
  <ellipse cx="82" cy="64" rx="8" ry="14" fill="#fff" opacity="0.85"/>
  <!-- Belly highlight -->
  <ellipse cx="58" cy="72" rx="25" ry="10" fill="#FFB090" opacity="0.5"/>
  <!-- Eye -->
  <circle cx="82" cy="58" r="7" fill="url(#cf-eye)" stroke="#333" stroke-width="1"/>
  <circle cx="83" cy="57" r="3.5" fill="#222"/>
  <circle cx="84.5" cy="55.5" r="1.5" fill="#fff"/>
  <!-- Mouth curve -->
  <path d="M92,67 Q89,70 85,68" stroke="#CC4400" stroke-width="1.5" fill="none"/>
''', f'{sp}/clownfish.png', 128, 128)

# 2. Great White Shark (128×128)
save_svg(f'''
  <defs>
    <linearGradient id="sw1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6B7B85"/>
      <stop offset="50%" stop-color="#8A9AA5"/>
      <stop offset="100%" stop-color="#D8E0E5"/>
    </linearGradient>
  </defs>
  <!-- Tail -->
  <path d="M22,62 L6,44 L14,62 L6,82" fill="#6B7B85" stroke="#555" stroke-width="1"/>
  <!-- Dorsal fin -->
  <path d="M48,40 Q44,18 52,38" fill="#6B7B85" stroke="#555" stroke-width="1"/>
  <!-- Body -->
  <path d="M22,62 Q30,35 55,32 Q80,30 102,48 Q112,56 110,62 Q108,70 100,75 Q80,85 55,86 Q30,88 22,62Z" fill="url(#sw1)"/>
  <!-- White belly -->
  <path d="M30,68 Q50,78 70,80 Q90,78 105,70 Q100,76 80,84 Q55,86 35,82 Q25,78 30,68Z" fill="#E8EEF0" opacity="0.7"/>
  <!-- Gill slits -->
  <line x1="75" y1="50" x2="75" y2="60" stroke="#555" stroke-width="1.5" opacity="0.5"/>
  <line x1="79" y1="51" x2="79" y2="61" stroke="#555" stroke-width="1.5" opacity="0.5"/>
  <line x1="83" y1="52" x2="83" y2="62" stroke="#555" stroke-width="1.5" opacity="0.5"/>
  <!-- Teeth -->
  <path d="M100,56 L98,62 L96,56 L94,62 L92,56 L90,62 L88,56" fill="none" stroke="#fff" stroke-width="1.2"/>
  <!-- Eye (menacing) -->
  <ellipse cx="92" cy="52" rx="6" ry="4" fill="#111"/>
  <ellipse cx="93" cy="51" rx="2" ry="1.5" fill="#333"/>
  <circle cx="94" cy="50" r="1" fill="#fff"/>
  <!-- Eyebrow (angry) -->
  <line x1="87" y1="47" x2="96" y2="49" stroke="#444" stroke-width="2"/>
  <!-- Pectoral fin -->
  <path d="M55,78 Q45,90 50,95 Q58,92 62,82" fill="#7B8B95" stroke="#555" stroke-width="0.5"/>
''', f'{sp}/greatWhiteShark.png', 128, 128)

# 3. Orca
save_svg(f'''
  <defs>
    <linearGradient id="oc1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1a1a2e"/>
      <stop offset="100%" stop-color="#2a2a3e"/>
    </linearGradient>
  </defs>
  <!-- Tail flukes -->
  <path d="M20,62 L4,48 L12,62 L4,78" fill="#1a1a2e" stroke="#0a0a1e" stroke-width="1"/>
  <!-- Tall dorsal fin -->
  <path d="M50,38 Q42,8 52,35" fill="#1a1a2e" stroke="#0a0a1e" stroke-width="1"/>
  <!-- Body -->
  <path d="M20,62 Q28,32 55,30 Q80,28 105,48 Q115,56 112,62 Q108,70 100,78 Q80,90 55,90 Q30,92 20,62Z" fill="url(#oc1)"/>
  <!-- White belly -->
  <path d="M32,68 Q50,80 70,82 Q90,80 108,70 Q102,78 80,88 Q55,90 35,84 Q26,78 32,68Z" fill="#fff" opacity="0.85"/>
  <!-- White eye patch -->
  <ellipse cx="90" cy="52" rx="8" ry="6" fill="#fff" transform="rotate(-15,90,52)"/>
  <!-- Eye -->
  <circle cx="91" cy="52" r="2.5" fill="#111"/>
  <!-- Blowhole -->
  <ellipse cx="72" cy="38" rx="3" ry="2" fill="#222"/>
  <!-- White saddle patch behind dorsal -->
  <ellipse cx="58" cy="42" rx="6" ry="4" fill="#ddd" opacity="0.6"/>
  <!-- Pectoral fin -->
  <path d="M60,80 Q50,95 56,100 Q64,96 68,85" fill="#2a2a3e" stroke="#1a1a2e" stroke-width="0.5"/>
''', f'{sp}/orca.png', 128, 128)

# 4. Mosasaurus
save_svg(f'''
  <defs>
    <linearGradient id="mo1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2d6a4f"/>
      <stop offset="100%" stop-color="#95d5b2"/>
    </linearGradient>
  </defs>
  <!-- Tail fin -->
  <path d="M14,62 L2,52 L8,62 L2,74" fill="#2d6a4f" stroke="#1a4a30" stroke-width="1"/>
  <!-- Flippers -->
  <ellipse cx="48" cy="82" rx="8" ry="4" fill="#2d6a4f" transform="rotate(15,48,82)"/>
  <ellipse cx="75" cy="80" rx="7" ry="3" fill="#2d6a4f" transform="rotate(10,75,80)"/>
  <!-- Long body -->
  <path d="M14,62 Q20,40 40,36 Q60,32 80,36 Q95,40 105,50 Q110,56 108,62 Q106,70 100,75 Q80,84 60,84 Q40,85 25,80 Q16,75 14,62Z" fill="url(#mo1)"/>
  <!-- Belly -->
  <path d="M25,66 Q40,78 60,80 Q80,78 102,68 Q96,74 80,82 Q60,84 40,82 Q28,78 25,66Z" fill="#b8e6cc" opacity="0.5"/>
  <!-- Scales pattern on back -->
  <circle cx="50" cy="42" r="3" fill="#245a40" opacity="0.5"/>
  <circle cx="58" cy="40" r="3" fill="#245a40" opacity="0.5"/>
  <circle cx="66" cy="38" r="3" fill="#245a40" opacity="0.5"/>
  <circle cx="74" cy="40" r="3" fill="#245a40" opacity="0.5"/>
  <!-- Head/jaw -->
  <path d="M100,44 Q112,48 114,54 Q112,60 108,64 Q104,62 100,58Z" fill="#2d6a4f"/>
  <!-- Teeth -->
  <path d="M108,52 L107,56 L106,52 L105,56 L104,52 L103,56 L102,52 L101,56 L100,52" fill="none" stroke="#fff" stroke-width="0.8"/>
  <!-- Eye -->
  <circle cx="102" cy="50" r="5" fill="#ffdd44"/>
  <circle cx="103" cy="50" r="3" fill="#111"/>
  <circle cx="104" cy="49" r="1" fill="#fff"/>
''', f'{sp}/mosasaurus.png', 128, 128)

# 5. Megalodon
save_svg(f'''
  <defs>
    <linearGradient id="mg1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4a5559"/>
      <stop offset="40%" stop-color="#5a6570"/>
      <stop offset="100%" stop-color="#9aabb5"/>
    </linearGradient>
  </defs>
  <!-- Tail -->
  <path d="M18,60 L2,40 L10,60 L2,82" fill="#4a5559" stroke="#3a4550" stroke-width="1.5"/>
  <!-- Massive dorsal fin -->
  <path d="M42,36 Q34,10 48,34" fill="#4a5559" stroke="#3a4550" stroke-width="1.5"/>
  <!-- Bulky body -->
  <path d="M18,60 Q25,28 50,26 Q75,24 100,42 Q112,52 110,60 Q108,68 100,76 Q75,90 50,90 Q25,92 18,60Z" fill="url(#mg1)"/>
  <!-- White belly (smaller, more menacing) -->
  <path d="M28,66 Q45,80 65,82 Q85,80 105,68 Q98,76 80,86 Q55,88 35,82 Q24,76 28,66Z" fill="#b0c0c8" opacity="0.6"/>
  <!-- Massive teeth -->
  <path d="M104,50 L101,58 L98,50 L95,58 L92,50 L89,58 L86,50 L83,58 L80,50" fill="none" stroke="#ffffee" stroke-width="1.5"/>
  <path d="M104,70 L101,62 L98,70 L95,62 L92,70 L89,62 L86,70 L83,62 L80,70" fill="none" stroke="#ffffee" stroke-width="1.5"/>
  <!-- Eye (menacing small) -->
  <ellipse cx="96" cy="48" rx="5" ry="3.5" fill="#111"/>
  <circle cx="97" cy="47" r="1.2" fill="#fff"/>
  <!-- Angry brow -->
  <line x1="90" y1="43" x2="100" y2="45" stroke="#333" stroke-width="2.5"/>
  <!-- Scar on body -->
  <line x1="55" y1="50" x2="62" y2="55" stroke="#888" stroke-width="1" opacity="0.6"/>
  <line x1="57" y1="52" x2="64" y2="53" stroke="#888" stroke-width="1" opacity="0.6"/>
  <!-- Pectoral fin -->
  <path d="M52,82 Q42,98 48,104 Q56,100 60,88" fill="#5a6570" stroke="#3a4550" stroke-width="0.5"/>
''', f'{sp}/megalodon.png', 128, 128)

# 6. Basilosaurus
save_svg(f'''
  <defs>
    <linearGradient id="bs1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2c3e50"/>
      <stop offset="100%" stop-color="#6a8a9a"/>
    </linearGradient>
  </defs>
  <!-- Tail flukes -->
  <path d="M10,62 L2,54 L6,62 L2,72" fill="#2c3e50" stroke="#1c2e40" stroke-width="1"/>
  <!-- Tiny hind flipper (evolutionary remnant) -->
  <ellipse cx="80" cy="78" rx="4" ry="2" fill="#3c4e60" transform="rotate(20,80,78)"/>
  <!-- Very long snake-like body -->
  <path d="M10,62 Q18,44 35,40 Q50,36 65,38 Q80,40 95,46 Q108,52 112,58 Q114,62 112,66 Q108,72 100,76 Q80,84 65,84 Q50,84 35,82 Q20,78 10,62Z" fill="url(#bs1)"/>
  <!-- Belly -->
  <path d="M22,64 Q35,76 55,78 Q75,76 95,68 Q90,74 75,80 Q55,82 35,80 Q24,76 22,64Z" fill="#7a9aaa" opacity="0.5"/>
  <!-- Small head -->
  <ellipse cx="110" cy="60" rx="8" ry="6" fill="#2c3e50"/>
  <!-- Jaw -->
  <path d="M112,56 Q118,60 114,66 Q110,64 108,60Z" fill="#3c4e60"/>
  <!-- Teeth -->
  <path d="M114,58 L113,61 L112,58 L111,61 L110,58 L109,61 L108,58" fill="none" stroke="#ddd" stroke-width="0.8"/>
  <!-- Eye -->
  <circle cx="111" cy="57" r="3" fill="#111"/>
  <circle cx="111.5" cy="56" r="1" fill="#fff"/>
  <!-- Blowhole -->
  <ellipse cx="104" cy="44" rx="2.5" ry="1.5" fill="#1c2e40"/>
  <!-- Pectoral flipper -->
  <path d="M55,76 Q48,88 52,92 Q58,88 60,80" fill="#3c4e60"/>
''', f'{sp}/basilosaurus.png', 128, 128)

# 7. Tylosaurus (海底霸王龙)
save_svg(f'''
  <defs>
    <linearGradient id="tl1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1a4a20"/>
      <stop offset="50%" stop-color="#3a7a40"/>
      <stop offset="100%" stop-color="#7aba80"/>
    </linearGradient>
  </defs>
  <!-- Tail fin -->
  <path d="M14,60 L2,48 L8,60 L2,74" fill="#1a4a20" stroke="#0a3a10" stroke-width="1.5"/>
  <!-- Armor plates on back -->
  <rect x="35" y="38" width="10" height="6" rx="3" fill="#2a5a30" opacity="0.7"/>
  <rect x="48" y="36" width="10" height="6" rx="3" fill="#2a5a30" opacity="0.7"/>
  <rect x="61" y="38" width="10" height="6" rx="3" fill="#2a5a30" opacity="0.7"/>
  <rect x="74" y="40" width="10" height="5" rx="3" fill="#2a5a30" opacity="0.7"/>
  <!-- Bulk body with armored look -->
  <path d="M14,60 Q22,34 45,30 Q65,26 85,34 Q100,42 108,52 Q114,60 112,66 Q108,74 100,80 Q80,92 60,90 Q40,88 28,80 Q16,72 14,60Z" fill="url(#tl1)"/>
  <!-- Belly -->
  <path d="M26,64 Q40,80 60,82 Q80,80 102,68 Q96,76 80,86 Q60,88 40,84 Q28,78 26,64Z" fill="#8aba90" opacity="0.5"/>
  <!-- Battle scars -->
  <line x1="50" y1="48" x2="58" y2="52" stroke="#555" stroke-width="1.2" opacity="0.5"/>
  <line x1="52" y1="50" x2="60" y2="49" stroke="#555" stroke-width="1.2" opacity="0.5"/>
  <line x1="70" y1="44" x2="78" y2="48" stroke="#555" stroke-width="1" opacity="0.4"/>
  <!-- Massive jaws -->
  <path d="M104,48 Q116,52 118,58 Q116,66 110,70 Q106,68 104,62Z" fill="#2a5a30"/>
  <!-- Teeth (big) -->
  <path d="M112,52 L110,58 L108,52 L106,58 L104,52 L102,58 L100,52 L98,58 L96,52 L94,58 L92,52" fill="none" stroke="#ffffee" stroke-width="1.2"/>
  <!-- Eye (battle-hardened) -->
  <circle cx="104" cy="52" r="5" fill="#ddaa22"/>
  <circle cx="105" cy="52" r="3" fill="#111"/>
  <circle cx="106" cy="50.5" r="1.2" fill="#fff"/>
  <!-- Angry brow ridge -->
  <path d="M99,47 Q103,45 109,48" stroke="#1a3a20" stroke-width="2.5" fill="none"/>
  <!-- Pectoral flipper -->
  <path d="M55,82 Q46,96 52,102 Q60,96 62,86" fill="#2a5a30" stroke="#1a4a20" stroke-width="0.5"/>
''', f'{sp}/tylosaurus.png', 128, 128)

# ═══════════════════════════════════════════
# PREY (猎物/敌人)
# ═══════════════════════════════════════════

# 1. Clownfish fry (tiny)
save_svg(f'''
  <ellipse cx="64" cy="64" rx="14" ry="9" fill="#FFAA66"/>
  <ellipse cx="64" cy="64" rx="14" ry="9" fill="none" stroke="#DD8844" stroke-width="0.8"/>
  <path d="M52,64 L42,56 L42,72 Z" fill="#FF8844"/>
  <path d="M58,56 Q60,52 62,56" fill="#FF8844"/>
  <path d="M56,62 Q54,64 56,66" stroke="#fff" stroke-width="2" fill="none"/>
  <circle cx="72" cy="61" r="3" fill="#fff"/>
  <circle cx="72.5" cy="61" r="1.5" fill="#222"/>
''', f'{pr}/fry.png', 64, 64)

# 2. Yellow croaker
save_svg(f'''
  <ellipse cx="64" cy="64" rx="22" ry="14" fill="#FFCC33"/>
  <ellipse cx="64" cy="64" rx="22" ry="14" fill="none" stroke="#DDAA11" stroke-width="1"/>
  <path d="M44,64 L30,52 L30,76 Z" fill="#FFBB22"/>
  <path d="M54,52 Q56,44 60,50" fill="#FFBB22"/>
  <path d="M55,62 Q53,64 55,66" stroke="#FFDD66" stroke-width="1.5" fill="none"/>
  <circle cx="78" cy="60" r="4" fill="#fff"/>
  <circle cx="78.5" cy="60" r="2" fill="#222"/>
  <ellipse cx="64" cy="70" rx="14" ry="6" fill="#FFEE88" opacity="0.5"/>
''', f'{pr}/yellow_croaker.png', 128, 128)

# 3. Sea bream
save_svg(f'''
  <ellipse cx="64" cy="64" rx="24" ry="16" fill="#E87777"/>
  <ellipse cx="64" cy="64" rx="24" ry="16" fill="none" stroke="#CC5555" stroke-width="1"/>
  <path d="M42,64 L26,48 L26,80 Z" fill="#DD6666"/>
  <path d="M52,50 Q55,40 60,48" fill="#DD6666"/>
  <circle cx="80" cy="58" r="4" fill="#fff" stroke="#CC5555" stroke-width="0.5"/>
  <circle cx="81" cy="58" r="2" fill="#222"/>
  <path d="M64,52 Q66,64 64,76" stroke="#DD8888" stroke-width="1.5" fill="none" opacity="0.6"/>
  <ellipse cx="64" cy="70" rx="15" ry="7" fill="#FFAAAA" opacity="0.4"/>
''', f'{pr}/sea_bream.png', 128, 128)

# 4. Tuna
save_svg(f'''
  <ellipse cx="64" cy="64" rx="28" ry="13" fill="#3388CC"/>
  <ellipse cx="64" cy="64" rx="28" ry="13" fill="none" stroke="#2266AA" stroke-width="1"/>
  <path d="M38,64 L20,52 L20,76 Z" fill="#2266AA"/>
  <path d="M48,52 Q50,42 56,50" fill="#2266AA"/>
  <path d="M52,62 Q50,64 52,66" stroke="#66AAEE" stroke-width="1.5" fill="none"/>
  <circle cx="84" cy="60" r="4" fill="#fff" stroke="#2266AA" stroke-width="0.5"/>
  <circle cx="85" cy="60" r="2" fill="#111"/>
  <!-- Speed stripes -->
  <line x1="48" y1="62" x2="78" y2="62" stroke="#55AAEE" stroke-width="0.8" opacity="0.4"/>
  <line x1="46" y1="66" x2="80" y2="66" stroke="#55AAEE" stroke-width="0.8" opacity="0.3"/>
  <ellipse cx="64" cy="68" rx="18" ry="7" fill="#88BBEE" opacity="0.3"/>
''', f'{pr}/tuna.png', 128, 128)

# 5. Jellyfish (有害)
save_svg(f'''
  <defs>
    <radialGradient id="jb1" cx="50%" cy="30%" r="60%">
      <stop offset="0%" stop-color="#EE88FF" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#AA44DD" stop-opacity="0.3"/>
    </radialGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="2" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <!-- Dome -->
  <path d="M44,55 Q44,25 64,22 Q84,25 84,55" fill="url(#jb1)" stroke="#CC66EE" stroke-width="1.5" filter="url(#glow)"/>
  <!-- Tentacles -->
  <path d="M52,55 Q50,70 54,80 Q52,90 55,100" stroke="#DD88FF" stroke-width="1.5" fill="none" opacity="0.7"/>
  <path d="M58,55 Q56,72 60,82 Q58,92 62,102" stroke="#DD88FF" stroke-width="1.5" fill="none" opacity="0.7"/>
  <path d="M64,55 Q66,74 62,84 Q66,94 64,104" stroke="#DD88FF" stroke-width="1.5" fill="none" opacity="0.7"/>
  <path d="M70,55 Q72,72 68,82 Q72,92 70,102" stroke="#DD88FF" stroke-width="1.5" fill="none" opacity="0.7"/>
  <path d="M76,55 Q78,70 74,80 Q78,90 75,100" stroke="#DD88FF" stroke-width="1.5" fill="none" opacity="0.7"/>
  <!-- Danger markers -->
  <circle cx="54" cy="50" r="1.5" fill="#FF44AA" opacity="0.6"/>
  <circle cx="64" cy="48" r="1.5" fill="#FF44AA" opacity="0.6"/>
  <circle cx="74" cy="50" r="1.5" fill="#FF44AA" opacity="0.6"/>
''', f'{pr}/jellyfish.png', 128, 128)

# 6. Pufferfish (有害)
save_svg(f'''
  <defs>
    <radialGradient id="pf1" cx="50%" cy="45%" r="55%">
      <stop offset="0%" stop-color="#EECC66"/>
      <stop offset="100%" stop-color="#CC9933"/>
    </radialGradient>
  </defs>
  <!-- Round inflated body -->
  <circle cx="64" cy="64" r="28" fill="url(#pf1)" stroke="#AA8822" stroke-width="1.5"/>
  <!-- Spikes -->
  {''.join(f'<line x1="{64+28*__import__("math").cos(a)}" y1="{64+28*__import__("math").sin(a)}" x2="{64+36*__import__("math").cos(a)}" y2="{64+36*__import__("math").sin(a)}" stroke="#AA8822" stroke-width="2" stroke-linecap="round"/>' for a in [i*0.5 for i in range(13)])}
  <!-- Belly (lighter) -->
  <ellipse cx="64" cy="72" rx="18" ry="12" fill="#F0DDAA" opacity="0.5"/>
  <!-- Angry eyes -->
  <circle cx="54" cy="56" r="5" fill="#fff"/>
  <circle cx="54.5" cy="56" r="2.5" fill="#222"/>
  <circle cx="74" cy="56" r="5" fill="#fff"/>
  <circle cx="74.5" cy="56" r="2.5" fill="#222"/>
  <!-- Angry eyebrows -->
  <line x1="49" y1="50" x2="57" y2="52" stroke="#222" stroke-width="1.5"/>
  <line x1="79" y1="50" x2="71" y2="52" stroke="#222" stroke-width="1.5"/>
  <!-- Pursed mouth -->
  <path d="M58,72 Q64,69 70,72" stroke="#AA8822" stroke-width="1.5" fill="none"/>
  <!-- Tail -->
  <path d="M92,64 L100,58 L100,70 Z" fill="#CC9933"/>
''', f'{pr}/pufferfish.png', 128, 128)

# 7. Sea turtle
save_svg(f'''
  <defs>
    <linearGradient id="st1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4A7A3A"/>
      <stop offset="100%" stop-color="#88BB66"/>
    </linearGradient>
  </defs>
  <!-- Shell -->
  <ellipse cx="64" cy="64" rx="28" ry="20" fill="url(#st1)" stroke="#3A6A2A" stroke-width="2"/>
  <!-- Shell pattern -->
  <path d="M52,54 L52,74" stroke="#3A6A2A" stroke-width="1.5" opacity="0.5"/>
  <path d="M64,48 L64,80" stroke="#3A6A2A" stroke-width="1.5" opacity="0.5"/>
  <path d="M76,54 L76,74" stroke="#3A6A2A" stroke-width="1.5" opacity="0.5"/>
  <path d="M44,64 L84,64" stroke="#3A6A2A" stroke-width="1.5" opacity="0.5"/>
  <!-- Head -->
  <ellipse cx="96" cy="62" rx="10" ry="8" fill="#6A9A4A" stroke="#3A6A2A" stroke-width="1"/>
  <circle cx="99" cy="58" r="3" fill="#fff"/>
  <circle cx="99.5" cy="58" r="1.5" fill="#222"/>
  <path d="M102,64 Q100,66 98,64" stroke="#3A6A2A" stroke-width="1" fill="none"/>
  <!-- Front flippers -->
  <path d="M52,48 Q38,36 34,44 Q40,48 48,52" fill="#6A9A4A" stroke="#3A6A2A" stroke-width="0.8"/>
  <path d="M76,48 Q90,36 94,44 Q88,48 80,52" fill="#6A9A4A" stroke="#3A6A2A" stroke-width="0.8"/>
  <!-- Back flippers -->
  <path d="M42,76 Q34,84 38,88 Q44,84 46,80" fill="#6A9A4A" stroke="#3A6A2A" stroke-width="0.8"/>
  <path d="M86,76 Q94,84 90,88 Q84,84 82,80" fill="#6A9A4A" stroke="#3A6A2A" stroke-width="0.8"/>
''', f'{pr}/sea_turtle.png', 128, 128)

# 8. Manta ray
save_svg(f'''
  <defs>
    <linearGradient id="mr1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5533AA"/>
      <stop offset="100%" stop-color="#7755CC"/>
    </linearGradient>
  </defs>
  <!-- Wide flat body (top-down angled view) -->
  <path d="M64,35 Q95,45 105,60 Q100,75 80,82 Q70,85 64,88 Q58,85 48,82 Q28,75 23,60 Q33,45 64,35Z" fill="url(#mr1)" stroke="#4422AA" stroke-width="1.5"/>
  <!-- Cephalic fins (horns) -->
  <path d="M56,35 Q52,28 56,24" stroke="#5533AA" stroke-width="3" stroke-linecap="round" fill="none"/>
  <path d="M72,35 Q76,28 72,24" stroke="#5533AA" stroke-width="3" stroke-linecap="round" fill="none"/>
  <!-- Belly (lighter) -->
  <path d="M64,55 Q80,60 85,68 Q80,75 64,78 Q48,75 43,68 Q48,60 64,55Z" fill="#AA88DD" opacity="0.5"/>
  <!-- Eyes -->
  <circle cx="54" cy="48" r="2.5" fill="#fff"/>
  <circle cx="54.5" cy="48" r="1.2" fill="#222"/>
  <circle cx="74" cy="48" r="2.5" fill="#fff"/>
  <circle cx="74.5" cy="48" r="1.2" fill="#222"/>
  <!-- Mouth -->
  <ellipse cx="64" cy="54" rx="4" ry="2" fill="#331188"/>
  <!-- Long tail -->
  <path d="M64,88 Q66,100 68,110 Q70,115 72,112" stroke="#5533AA" stroke-width="1.5" fill="none" stroke-linecap="round"/>
''', f'{pr}/manta_ray.png', 128, 128)

# ═══════════════════════════════════════════
# DECORATIONS
# ═══════════════════════════════════════════

# 1a. Seaweed (short)
save_svg(f'''
  <path d="M30,120 Q28,100 32,80 Q28,65 34,50" stroke="#1a6b30" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q32,105 28,90 Q32,78 26,65" stroke="#2d8a4e" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q26,108 30,95 Q26,82 32,70" stroke="#3daa5e" stroke-width="3" fill="none" stroke-linecap="round"/>
''', f'{de}/seaweed_small.png', 64, 128)

# 1b. Seaweed (medium)
save_svg(f'''
  <path d="M30,120 Q26,95 34,70 Q28,48 36,30" stroke="#1a6b30" stroke-width="7" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q34,100 26,80 Q34,60 28,42" stroke="#2d8a4e" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q24,105 32,85 Q24,68 36,52" stroke="#3daa5e" stroke-width="4" fill="none" stroke-linecap="round"/>
''', f'{de}/seaweed_medium.png', 64, 128)

# 1c. Seaweed (tall)
save_svg(f'''
  <path d="M30,120 Q24,90 36,60 Q28,35 38,10" stroke="#1a6b30" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q36,95 24,68 Q36,42 28,18" stroke="#2d8a4e" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M30,120 Q22,100 34,72 Q22,48 36,26" stroke="#3daa5e" stroke-width="4" fill="none" stroke-linecap="round"/>
''', f'{de}/seaweed_tall.png', 64, 128)

# 2. Seashell
save_svg(f'''
  <ellipse cx="64" cy="72" rx="28" ry="18" fill="#F0D0A0" stroke="#A08060" stroke-width="2"/>
  {''.join(f'<line x1="64" y1="58" x2="{64+__import__("math").cos(a)*25}" y2="{62+__import__("math").sin(a)*14}" stroke="#A08060" stroke-width="1.2" opacity="0.4"/>' for a in [i*0.4-0.6 for i in range(4)])}
  <ellipse cx="64" cy="70" rx="22" ry="12" fill="#E8C8A8" opacity="0.3"/>
''', f'{de}/seashell.png', 128, 128)

# 3. Treasure chest
save_svg(f'''
  <rect x="36" y="56" width="56" height="32" rx="4" fill="#8A6A30" stroke="#6A4A20" stroke-width="2"/>
  <rect x="36" y="48" width="56" height="12" rx="4" fill="#A08040" stroke="#6A4A20" stroke-width="2" transform="rotate(-8,64,54)"/>
  <!-- Metal bands -->
  <line x1="50" y1="56" x2="50" y2="88" stroke="#6A4A20" stroke-width="2"/>
  <line x1="78" y1="56" x2="78" y2="88" stroke="#6A4A20" stroke-width="2"/>
  <line x1="36" y1="70" x2="92" y2="70" stroke="#6A4A20" stroke-width="2"/>
  <!-- Lock -->
  <rect x="60" y="66" width="8" height="10" rx="1" fill="#CCAA44" stroke="#AA8822" stroke-width="1"/>
  <!-- Gold coins spilling -->
  <circle cx="58" cy="50" r="4" fill="#FFCC33" stroke="#DDAA11" stroke-width="0.8"/>
  <circle cx="66" cy="48" r="4" fill="#FFCC33" stroke="#DDAA11" stroke-width="0.8"/>
  <circle cx="72" cy="52" r="3.5" fill="#FFCC33" stroke="#DDAA11" stroke-width="0.8"/>
  <circle cx="52" cy="54" r="3" fill="#FFCC33" stroke="#DDAA11" stroke-width="0.8"/>
''', f'{de}/treasure.png', 128, 128)

# 4a. Coral (small)
save_svg(f'''
  <path d="M64,110 Q50,90 40,70 Q35,60 42,55" stroke="#E06050" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M64,110 Q72,92 80,74 Q86,64 82,58" stroke="#D07060" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M64,110 Q62,85 64,65 Q66,50 60,42" stroke="#C05060" stroke-width="5" fill="none" stroke-linecap="round"/>
  <circle cx="42" cy="55" r="4" fill="#E06050"/>
  <circle cx="82" cy="58" r="4" fill="#D07060"/>
  <circle cx="60" cy="42" r="5" fill="#C05060"/>
''', f'{de}/coral_small.png', 128, 128)

# 4b. Coral (large)
save_svg(f'''
  <path d="M64,120 Q38,100 22,72 Q16,55 28,42" stroke="#E06050" stroke-width="5" fill="none" stroke-linecap="round"/>
  <path d="M64,120 Q48,96 36,70 Q30,52 38,38" stroke="#D07060" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M64,120 Q62,92 64,68 Q68,42 62,28" stroke="#C05060" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M64,120 Q80,96 92,70 Q98,52 90,38" stroke="#D07060" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M64,120 Q90,100 106,72 Q112,55 100,42" stroke="#E06050" stroke-width="5" fill="none" stroke-linecap="round"/>
  <circle cx="28" cy="42" r="5" fill="#E06050"/>
  <circle cx="38" cy="38" r="4" fill="#D07060"/>
  <circle cx="62" cy="28" r="6" fill="#C05060"/>
  <circle cx="90" cy="38" r="4" fill="#D07060"/>
  <circle cx="100" cy="42" r="5" fill="#E06050"/>
''', f'{de}/coral_large.png', 128, 128)

# 5. Rock
save_svg(f'''
  <path d="M30,80 Q25,65 35,52 Q48,40 64,38 Q80,36 92,48 Q102,58 98,75 Q94,86 80,88 Q50,90 30,80Z" fill="#6a6a5a" stroke="#4a4a3a" stroke-width="1.5"/>
  <path d="M42,78 Q40,68 48,58 Q58,50 68,48 Q78,46 86,54 Q92,62 88,74" fill="#7a7a6a" opacity="0.3"/>
  <!-- Highlight -->
  <ellipse cx="60" cy="50" rx="15" ry="8" fill="#8a8a7a" opacity="0.3"/>
''', f'{de}/rock.png', 128, 128)

# ═══════════════════════════════════════════
# EFFECTS
# ═══════════════════════════════════════════

# 1. Bubble
save_svg(f'''
  <circle cx="64" cy="64" r="14" fill="none" stroke="rgba(180,220,255,0.6)" stroke-width="1.5"/>
  <circle cx="64" cy="64" r="14" fill="rgba(180,220,255,0.08)"/>
  <circle cx="59" cy="57" r="4" fill="rgba(255,255,255,0.4)"/>
  <circle cx="68" cy="69" r="2" fill="rgba(255,255,255,0.15)"/>
''', f'{ef}/bubble.png', 64, 64)

# 2. Eating burst
save_svg(f'''
  <circle cx="64" cy="64" r="8" fill="#FFAA22"/>
  <circle cx="64" cy="64" r="14" fill="#FF8800" opacity="0.5"/>
  <circle cx="64" cy="64" r="22" fill="#FF6600" opacity="0.2"/>
  {''.join(f'<circle cx="{64+24*__import__("math").cos(a)}" cy="{64+24*__import__("math").sin(a)}" r="3" fill="#FFDD44" opacity="0.7"/>' for a in [i*0.8 for i in range(8)])}
  {''.join(f'<circle cx="{64+18*__import__("math").cos(a)}" cy="{64+18*__import__("math").sin(a)}" r="2" fill="#FFAA22" opacity="0.5"/>' for a in [i*0.8+0.4 for i in range(8)])}
''', f'{ef}/eat_burst.png', 128, 128)

# 3. Evolution burst
save_svg(f'''
  <defs>
    <radialGradient id="eb1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="30%" stop-color="#FFE888"/>
      <stop offset="100%" stop-color="#FFAA00" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <circle cx="64" cy="64" r="50" fill="url(#eb1)"/>
  <circle cx="64" cy="64" r="30" fill="none" stroke="#FFE888" stroke-width="2" opacity="0.8"/>
  <circle cx="64" cy="64" r="42" fill="none" stroke="#FFDD66" stroke-width="1.5" opacity="0.5"/>
  <circle cx="64" cy="64" r="55" fill="none" stroke="#FFCC44" stroke-width="1" opacity="0.3"/>
  <!-- Sparkles -->
  {''.join(f'<circle cx="{64+40*__import__("math").cos(a)}" cy="{64+40*__import__("math").sin(a)}" r="2.5" fill="#FFE888"/>' for a in [i*0.6 for i in range(11)])}
  {''.join(f'<circle cx="{64+50*__import__("math").cos(a)}" cy="{64+50*__import__("math").sin(a)}" r="1.5" fill="#FFDD66" opacity="0.6"/>' for a in [i*0.6+0.3 for i in range(11)])}
''', f'{ef}/evolution_burst.png', 128, 128)

# ═══════════════════════════════════════════
# UI ELEMENTS
# ═══════════════════════════════════════════

# 1. Evolution card frame
save_svg(f'''
  <defs>
    <linearGradient id="cf2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1a3a5a"/>
      <stop offset="50%" stop-color="#2a5a8a"/>
      <stop offset="100%" stop-color="#1a3a5a"/>
    </linearGradient>
    <filter id="glow2">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <!-- Card background -->
  <rect x="4" y="4" width="120" height="120" rx="8" fill="url(#cf2)" stroke="#4488CC" stroke-width="2" filter="url(#glow2)"/>
  <!-- Inner border -->
  <rect x="8" y="8" width="112" height="112" rx="6" fill="none" stroke="#66AADD" stroke-width="1" opacity="0.5"/>
  <!-- Corner ornaments -->
  <path d="M4,16 L4,4 L16,4" fill="none" stroke="#88CCFF" stroke-width="2"/>
  <path d="M124,16 L124,4 L112,4" fill="none" stroke="#88CCFF" stroke-width="2"/>
  <path d="M4,112 L4,124 L16,124" fill="none" stroke="#88CCFF" stroke-width="2"/>
  <path d="M124,112 L124,124 L112,124" fill="none" stroke="#88CCFF" stroke-width="2"/>
  <!-- Center placeholder circle -->
  <circle cx="64" cy="56" r="28" fill="rgba(100,180,255,0.1)" stroke="#4488CC" stroke-width="1.5"/>
  <!-- Bottom text area -->
  <rect x="16" y="92" width="96" height="20" rx="3" fill="rgba(100,180,255,0.15)"/>
''', f'{ui}/evolution_card.png', 128, 128)

# 2. Ability icons (combined 256×128 sheet)
# We'll create individual icons
icons = [
    ('tooth', f'''
      <path d="M64,20 Q52,35 50,50 Q48,65 52,75 Q56,85 64,85 Q72,85 76,75 Q80,65 78,50 Q76,35 64,20Z" fill="#E85544" stroke="#CC3322" stroke-width="1.5"/>
      <path d="M58,40 Q64,50 70,40" stroke="#FF8877" stroke-width="1.5" fill="none" opacity="0.6"/>
      <circle cx="64" cy="55" r="4" fill="#FF8877" opacity="0.4"/>
    '''),
    ('speed', f'''
      <path d="M68,20 L48,60 L60,60 L54,100 L82,56 L70,56 Z" fill="#FFCC33" stroke="#DDAA11" stroke-width="1.5"/>
      <path d="M64,30 L52,55 L60,55 L56,85" fill="#FFDD66" opacity="0.3"/>
    '''),
    ('shield', f'''
      <path d="M64,18 L88,28 L88,56 Q88,78 64,92 Q40,78 40,56 L40,28 Z" fill="#4488CC" stroke="#3366AA" stroke-width="2"/>
      <path d="M64,24 L82,32 L82,54 Q82,72 64,84 Q46,72 46,54 L46,32 Z" fill="none" stroke="#66AADD" stroke-width="1"/>
      <path d="M58,52 L62,60 L72,44" stroke="#fff" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    '''),
    ('eye', f'''
      <ellipse cx="64" cy="64" rx="36" ry="22" fill="none" stroke="#4488CC" stroke-width="2"/>
      <circle cx="64" cy="64" r="16" fill="#4488CC" stroke="#3366AA" stroke-width="1.5"/>
      <circle cx="64" cy="64" r="8" fill="#111"/>
      <circle cx="67" cy="61" r="3" fill="#fff"/>
      <!-- Range arcs -->
      <path d="M64,28 A36,36 0 0,1 100,64" stroke="#66AADD" stroke-width="1" fill="none" stroke-dasharray="4,4" opacity="0.5"/>
      <path d="M64,100 A36,36 0 0,1 28,64" stroke="#66AADD" stroke-width="1" fill="none" stroke-dasharray="4,4" opacity="0.5"/>
    '''),
    ('magnet', f'''
      <path d="M44,30 L44,56 Q44,82 64,82 Q84,82 84,56 L84,30" stroke="#E85544" stroke-width="6" fill="none" stroke-linecap="round"/>
      <rect x="40" y="22" width="10" height="14" fill="#E85544"/>
      <rect x="78" y="22" width="10" height="14" fill="#4488CC"/>
      <text x="45" y="33" font-family="Arial" font-size="8" fill="#fff" font-weight="bold">N</text>
      <text x="82" y="33" font-family="Arial" font-size="8" fill="#fff" font-weight="bold">S</text>
    '''),
    ('health', f'''
      <path d="M64,28 Q64,22 58,22 Q46,22 46,38 Q46,54 64,70 Q82,54 82,38 Q82,22 70,22 Q64,22 64,28Z" fill="#E85544" stroke="#CC3322" stroke-width="1.5"/>
      <line x1="54" y1="42" x2="74" y2="42" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
      <line x1="64" y1="32" x2="64" y2="52" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
    '''),
]

for name, svg_content in icons:
    full_svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="64" height="64">{svg_content}</svg>'
    path = f'{ui}/icon_{name}.png'
    cairosvg.svg2png(bytestring=full_svg, write_to=path, output_width=64, output_height=64)
    print(f"  ✓ {path}")

print("\n" + "=" * 40)
print("ALL ASSETS GENERATED SUCCESSFULLY")
print("=" * 40)
