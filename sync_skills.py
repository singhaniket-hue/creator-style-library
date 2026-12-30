"""
Sync the 3D ScrollCraft Creator Style Library (index.html, engine/, css/, js/, catalog_public.json)
into the portable skill-pack/ AND the user's installed Antigravity skill directory (if present).
Zero hardcoded user paths.
"""
import shutil
from pathlib import Path

BASE = Path(__file__).resolve().parent
TARGETS = [
    BASE / "skill-pack" / "skills" / "creator-style-motion",
]
home_skill = Path.home() / ".gemini" / "config" / "skills" / "creator-style-motion"
if home_skill.exists():
    TARGETS.append(home_skill)

for skill_root in TARGETS:
    lib_dst = skill_root / "library"
    res_dst = skill_root / "resources"
    lib_dst.mkdir(parents=True, exist_ok=True)
    res_dst.mkdir(parents=True, exist_ok=True)

    shutil.copy2(BASE / "index.html", lib_dst / "index.html")
    shutil.copy2(BASE / "catalog_public.json", lib_dst / "catalog_public.json")
    shutil.copy2(BASE / "catalog_public.json", res_dst / "catalog_public.json")

    for sub in ("engine", "css", "js"):
        dst_sub = lib_dst / sub
        if dst_sub.exists():
            shutil.rmtree(dst_sub)
        shutil.copytree(BASE / sub, dst_sub)

    print(f"SYNCED 3D ScrollCraft library + v3 catalog -> {skill_root}")
