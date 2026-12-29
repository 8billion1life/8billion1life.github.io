#!/usr/bin/env python3
"""Yükleme kontrolü: dosya adı hataları, çift uzantı, bilinmeyen olay kimliği, JS sözdizimi."""
import os, re, subprocess, sys, tempfile
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
err = []; warn = []
html = open(os.path.join(root, "index.html"), encoding="utf-8").read()
ids = set(re.findall(r'["\']([a-z0-9_]+)["\']', html))
for d in ("choices", "scenes"):
    p = os.path.join(root, "assets", d)
    for n in sorted(os.listdir(p)):
        if n == ".gitkeep" or n.endswith((".txt", ".md")): continue
        if n.endswith(".webp.webp") or ".webp." in n: err.append(f"{d}/{n}: çift uzantı")
        elif not re.fullmatch(r"[a-z0-9_]+\.webp", n): err.append(f"{d}/{n}: geçersiz ad (küçük harf, rakam, _ ve .webp olmalı)")
        elif d == "choices":
            m = re.fullmatch(r"(.+)_[a-d]\.webp", n)
            if not m: err.append(f"choices/{n}: seçenek adı _a/_b/_c/_d ile bitmeli (sahne resmi mi?)")
            elif m.group(1) not in ids and not m.group(1).startswith('world_'): warn.append(f"choices/{n}: '{m.group(1)}' diye bir olay yok")
        else:
            m = re.fullmatch(r"(.+?)(?:_[mf])?\.webp", n)
            if re.search(r"_[abcd]\.webp$", n): warn.append(f"scenes/{n}: sahne adı _a/_b/_c/_d ile bitiyor (seçenek resmi mi?)")
# JS sözdizimi
scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", html, re.S)
for i, s in enumerate(scripts):
    if "tailwind.config" in s and len(s) < 400: continue
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f: f.write(s); fn = f.name
    r = subprocess.run(["node", "--check", fn], capture_output=True, text=True)
    if r.returncode: err.append(f"index.html script #{i}: {r.stderr.strip().splitlines()[0] if r.stderr else 'sözdizimi hatası'}")
    os.unlink(fn)
if warn:
    print("UYARI: %d olası sorun (hata değil)" % len(warn)); [print(" ?", w) for w in warn[:40]]
if err:
    print("HATA: %d sorun" % len(err)); [print(" -", e) for e in err[:80]]; sys.exit(1)
print("Her şey yolunda: %d olay kimliği, görsel adları temiz." % len(ids))
