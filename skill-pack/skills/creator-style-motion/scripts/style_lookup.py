#!/usr/bin/env python3
"""
creator-style-motion CLI helper (100% portable, zero private paths)
- list    : list all 32 creator styles (filter by --format long|short or --niche)
- show    : print full color tokens, typography, visual grammar, and 6 samples for a creator
- mix     : compose a strict Single-Video Style Lock from up to 3 creators (--colors, --fonts, --visuals)
- emit-ts : emit a ready-to-import Remotion TypeScript theme locked to ONE cohesive system
"""
import argparse
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CATALOG_CANDIDATES = [
    SKILL_ROOT / "resources" / "catalog_public.json",
    SKILL_ROOT / "library" / "catalog_public.json",
]


def load_catalog():
    for path in CATALOG_CANDIDATES:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    print("Could not locate catalog_public.json inside skill resources/ or library/.", file=sys.stderr)
    sys.exit(1)


def find_entry(cat, query, fmt=None):
    q = (query or "").lower().strip()
    creators = cat["creators"]
    if fmt in ("long", "long-form"):
        creators = [c for c in creators if c["format"] == "long-form"]
    elif fmt in ("short", "short-form"):
        creators = [c for c in creators if c["format"] == "short-form"]

    for c in creators:
        if q in (c["id"].lower(), c["slug"].lower(), c["creator"].lower()):
            return c
    for c in creators:
        if q in c["id"].lower() or q in c["slug"].lower() or q in c["creator"].lower():
            return c
    return None


def cmd_list(args):
    cat = load_catalog()
    q = (args.niche or "").lower().strip()
    groups = [("LONG-FORM (16:9)", "long-form"), ("SHORT-FORM (9:16)", "short-form")]
    if args.format == "long":
        groups = [groups[0]]
    elif args.format == "short":
        groups = [groups[1]]

    for title, fmt in groups:
        print(f"\n=== {title} ===")
        for c in cat["creators"]:
            if c["format"] != fmt:
                continue
            blob = f"{c['creator']} {c['niche']} {c['color_family']} {c['default_engine']} {c['typography']['label']}".lower()
            if q and q not in blob:
                continue
            hexes = ", ".join(c["hex_palette"][:5])
            print(f"  {c['id']:24s} | {c['default_engine']:19s} | {c['niche'][:30]:30s} | {hexes}")


def cmd_show(args):
    cat = load_catalog()
    entry = find_entry(cat, args.slug, args.format)
    if not entry:
        print(f"Creator '{args.slug}' not found.", file=sys.stderr)
        sys.exit(1)
    print(json.dumps(entry, indent=2, ensure_ascii=False))


def build_lock(cat, color_slug, font_slug, visual_slug, engine=None, aspect=None, fmt=None):
    c_col = find_entry(cat, color_slug, fmt)
    c_fnt = find_entry(cat, font_slug or color_slug, fmt)
    c_vis = find_entry(cat, visual_slug or color_slug, fmt)
    if not c_col or not c_fnt or not c_vis:
        missing = [s for s, obj in [(color_slug, c_col), (font_slug, c_fnt), (visual_slug, c_vis)] if not obj]
        print(f"Creator(s) not found: {', '.join(missing)}", file=sys.stderr)
        sys.exit(1)

    return {
        "schema": "creator-style-lock/v2",
        "single_video_lock": True,
        "engine": engine or c_vis["default_engine"],
        "aspect": aspect or c_vis["aspect"],
        "polarity": c_col["polarity"],
        "sources": {
            "colors": {"id": c_col["id"], "creator": c_col["creator"]},
            "fonts": {"id": c_fnt["id"], "creator": c_fnt["creator"]},
            "visuals": {"id": c_vis["id"], "creator": c_vis["creator"]},
        },
        "tokens": c_col["tokens"],
        "typography": c_fnt["typography"],
        "visuals": c_vis["visuals"],
    }


def cmd_mix(args):
    cat = load_catalog()
    lock = build_lock(cat, args.colors, args.fonts, args.visuals, args.engine, args.aspect, args.format)
    print(json.dumps(lock, indent=2, ensure_ascii=False))


def cmd_emit_ts(args):
    cat = load_catalog()
    lock = build_lock(cat, args.colors, args.fonts, args.visuals, args.engine, args.aspect, args.format)
    tok = lock["tokens"]
    typ = lock["typography"]
    vis = lock["visuals"]
    ts = f"""// Auto-generated Single-Video Creator Style Lock
// Engine : {lock['engine']} ({lock['aspect']})
// Colors : {lock['sources']['colors']['creator']} ({lock['polarity']})
// Fonts  : {lock['sources']['fonts']['creator']}
// Visuals: {lock['sources']['visuals']['creator']}

export const LOCKED_STYLE = {{
  engine: {json.dumps(lock['engine'])},
  aspect: {json.dumps(lock['aspect'])},
  polarity: {json.dumps(lock['polarity'])},
  colors: {{
    canvas: {json.dumps(tok['canvas'])},
    surface: {json.dumps(tok['surface'])},
    ink: {json.dumps(tok['ink'])},
    muted: {json.dumps(tok['muted'])},
    primary: {json.dumps(tok['accent_primary'])},
    alert: {json.dumps(tok['accent_alert'])},
    secondary: {json.dumps(tok['accent_secondary'])},
    highlighter: {json.dumps(tok['highlighter'])},
  }},
  fonts: {{
    display: {json.dumps(typ['display_css'])},
    body: {json.dumps(typ['body_css'])},
    weight: {typ['weight']},
    tracking: {json.dumps(typ['tracking'])},
  }},
  visuals: {{
    archetype: {json.dumps(vis['archetype'])},
    bgMotif: {json.dumps(vis['bg_motif'])},
    cardRadius: {vis['card_radius']},
    borderStyle: {json.dumps(vis['border_style'])},
  }},
}} as const;
"""
    if args.out:
        out = Path(args.out).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ts, encoding="utf-8")
        print(f"WROTE {out}")
    else:
        print(ts)


def main():
    p = argparse.ArgumentParser(description="Creator Style Library CLI (Single-Video System Lock)")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List all 32 creator styles")
    p_list.add_argument("--format", choices=["all", "long", "short"], default="all")
    p_list.add_argument("--niche", default="")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="Show JSON specification for a creator")
    p_show.add_argument("slug", help="Creator slug, id, or display name")
    p_show.add_argument("--format", choices=["long", "short"], default=None)
    p_show.set_defaults(func=cmd_show)

    for name, fn, help_txt in [
        ("mix", cmd_mix, "Output JSON Single-Video Style Lock from 1-3 creators"),
        ("emit-ts", cmd_emit_ts, "Emit Remotion TypeScript theme locked to 1-3 creators"),
    ]:
        sp = sub.add_parser(name, help=help_txt)
        sp.add_argument("--colors", required=True, help="Creator slug/id for 60-30-10 color palette")
        sp.add_argument("--fonts", default=None, help="Creator slug/id for typography (defaults to --colors)")
        sp.add_argument("--visuals", default=None, help="Creator slug/id for visual archetype (defaults to --colors)")
        sp.add_argument("--engine", choices=["video-shotcraft", "Vintage Dossier PRO"], default=None)
        sp.add_argument("--aspect", choices=["16:9", "9:16"], default=None)
        sp.add_argument("--format", choices=["long", "short"], default=None)
        if name == "emit-ts":
            sp.add_argument("--out", default=None, help="Optional output .ts path")
        sp.set_defaults(func=fn)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
