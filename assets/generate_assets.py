#!/usr/bin/env python3
"""Generate all game assets using Pollinations.ai (free API)."""

import urllib.request, urllib.parse, time, io, os, sys
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))

ASSETS = [
    # Fish sprites (assets/sprites/)
    ("sprites/clownfish.png", "clownfish cartoon side view facing right, bright orange body with thick white vertical stripes, cute big eye, small fish, simple 2D game sprite style, solid green background", 512, 512, 20),
    ("sprites/greatWhiteShark.png", "great white shark cartoon side view facing right, torpedo grey body white belly, sharp teeth visible, medium large fish, simple 2D game sprite style, solid green background", 512, 512, 30),
    ("sprites/orca.png", "orca killer whale cartoon side view facing right, black body with white belly and white patch, tall dorsal fin, simple 2D game sprite style, solid green background", 512, 512, 40),
    ("sprites/mosasaurus.png", "mosasaurus prehistoric marine reptile cartoon side view facing right, long green body with flippers, elongated snout, simple 2D game sprite style, solid green background", 512, 512, 50),
    ("sprites/megalodon.png", "megalodon giant prehistoric shark cartoon side view facing right, massive bulky grey body, enormous jaws huge teeth, very large intimidating, simple 2D game sprite style, solid green background", 512, 512, 60),
    ("sprites/basilosaurus.png", "basilosaurus prehistoric whale cartoon side view facing right, extremely long snake-like dark blue body, small head, primitive whale, simple 2D game sprite style, solid green background", 512, 512, 70),
    ("sprites/tylosaurus.png", "tylosaurus marine reptile cartoon side view facing right, bulky dark green body with armor plates on back, massive jaws, apex predator, simple 2D game sprite style, solid green background", 512, 512, 80),

    # Prey (assets/prey/)
    ("prey/prey_tiny.png", "tiny baby clownfish cartoon side view, very small bright orange fish, cute, simple 2D game sprite, solid green background", 256, 256, 100),
    ("prey/prey_small.png", "small yellow croaker fish cartoon side view, golden yellow body, simple 2D game sprite, solid green background", 256, 256, 110),
    ("prey/prey_medium.png", "sea bream fish cartoon side view, pinkish red body, simple 2D game sprite, solid green background", 256, 256, 120),
    ("prey/prey_big.png", "tuna fish cartoon side view, streamlined blue body, simple 2D game sprite, solid green background", 256, 256, 130),
    ("prey/prey_jellyfish.png", "jellyfish cartoon side view, translucent purple dome with tentacles, glowing effect, simple 2D game sprite, solid green background", 256, 256, 140),
    ("prey/prey_puffer.png", "pufferfish cartoon side view, inflated round spiky body green yellow, angry face, simple 2D game sprite, solid green background", 256, 256, 150),
    ("prey/prey_turtle.png", "sea turtle cartoon side view, green brown shell with pattern, flippers, friendly, simple 2D game sprite, solid green background", 256, 256, 160),
    ("prey/prey_manta.png", "manta ray cartoon top angled view, wide flat dark purple body, long thin tail, simple 2D game sprite, solid green background", 256, 256, 170),

    # Decorations (assets/decorations/)
    ("decorations/dec_seaweed.png", "seaweed plant 2D game asset, tall wavy green blades, underwater plant, simple flat cartoon style, solid green background", 256, 256, 200),
    ("decorations/dec_shell.png", "seashell scallop shell 2D game asset, beige tan color with ridges, simple flat cartoon style, solid green background", 256, 256, 210),
    ("decorations/dec_treasure.png", "treasure chest 2D game asset, wooden chest with metal bands slightly open gold coins spilling, under the sea, simple flat cartoon style, solid green background", 256, 256, 220),
    ("decorations/dec_coral.png", "red branching coral 2D game asset, underwater decoration, simple flat cartoon style, solid green background", 256, 256, 230),
    ("decorations/dec_rock.png", "underwater grey rock 2D game asset, rounded irregular stone, simple flat cartoon style, solid green background", 256, 256, 240),
]

def chroma_key(img, tolerance=60):
    """Remove green background from image."""
    img = img.convert("RGBA")
    datas = list(img.getdata())
    new_data = []
    for r, g, b, a in datas:
        green_score = g - max(r, b)
        if green_score > tolerance:
            new_data.append((r, g, b, 0))
        elif green_score > 20:
            alpha = max(0, 255 - int((green_score - 20) * 4))
            new_data.append((r, g, b, min(a, alpha)))
        else:
            new_data.append((r, g, b, a))
    img.putdata(new_data)
    return img

def generate_one(filename, prompt, width, height, seed):
    """Generate a single image via Pollinations.ai."""
    encoded = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded}?width={width}&height={height}&seed={seed}"
    path = os.path.join(BASE, filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)

    # Skip if already exists
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        print(f"  ⏩ {filename} exists, skipping")
        return True

    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            resp = urllib.request.urlopen(req, timeout=90)
            img = Image.open(io.BytesIO(resp.read()))
            img = chroma_key(img)
            img.save(path, "PNG")
            kb = os.path.getsize(path) // 1024
            print(f"  ✓ {filename} ({img.size[0]}x{img.size[1]}, {kb}KB)")
            return True
        except urllib.error.HTTPError as e:
            body = e.read().decode()
            if "Queue full" in body or "402" in body:
                wait = min(15 + attempt * 5, 40)
                print(f"  ⏳ rate limited, waiting {wait}s...", flush=True)
                time.sleep(wait)
            else:
                print(f"  ✗ {filename}: HTTP {e.code}")
                return False
        except Exception as e:
            print(f"  ✗ {filename}: {e}")
            if attempt < 4:
                time.sleep(10)
            else:
                return False
    return False

def main():
    total = len(ASSETS)
    success = 0

    print(f"Generating {total} assets via Pollinations.ai (free API)\n")

    for i, (fn, prompt, w, h, seed) in enumerate(ASSETS, 1):
        sys.stdout.write(f"[{i}/{total}] ")
        sys.stdout.flush()
        if generate_one(fn, prompt, w, h, seed):
            success += 1
        if i < total:
            wait = 3
            print(f"  ⏱  wait {wait}s...")
            time.sleep(wait)

    print(f"\n{'='*40}")
    print(f"Done: {success}/{total} assets")
    return 0 if success == total else 1

if __name__ == "__main__":
    sys.exit(main())
