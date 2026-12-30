"""
Build the 100% portable, zero-private-path 32-Creator Public Catalog JSON
(18 Long-Form 16:9 + 14 Short-Form 9:16) with authentic Google Font mappings,
visual grammar traits, engine compatibility, and 6 domain-authentic visual sample
scenarios per creator (192 visual samples x 2 engines = 384 live renderable previews!).
"""
import os
import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
SRC = Path(os.environ.get("CREATOR_STYLES_SRC", str(Path.home() / ".gemini" / "config" / "skills" / "creator-style-motion" / "resources" / "styles_catalog.json")))
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Authentic single-system visual & typography metadata per creator slug
CREATOR_PROFILES = {
    "3blue1brown": {
        "polarity": "dark",
        "font_display": "'Libre Baskerville', Georgia, serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Libre Baskerville (Latin Modern) + Inter",
        "font_weight": 700,
        "tracking": "0.01em",
        "caps_rule": "Sentence / mathematical case (no ALL-CAPS shouting)",
        "visual_archetype": "Manim Blackboard Vector Geometry",
        "bg_motif": "coord_grid",
        "card_radius": 8,
        "border_style": "thin_glow",
        "motion_feel": "Silky continuous Manim SVG morphs (0.8–1.4s cubic smooth)",
        "texture": "Pure matte blackboard with faint subtle coordinate axes",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Linear Algebra", "title": "Why eigenvectors never rotate", "sub": "Seeing matrix transformations as space warping", "tag": "Intuition"},
            {"kicker": "02 · Core Identity", "metric": "det(A) = 0", "unit": "Space collapses to a flat plane", "ctx_label": "Rank", "ctx_val": "2 → 1"},
            {"kicker": "03 · Spectral Split", "headline": "Variance captured per principal axis", "a_label": "Basis Vector e₁", "a_val": 84, "a_tag": "PRIMARY", "b_label": "Noise Component", "b_val": 16, "b_tag": "RESIDUAL"},
            {"kicker": "04 · Theorem Proof", "doc_title": "Spectral Decomposition Lemma", "body": "Every real symmetric matrix admits an", "hl": "orthonormal eigenbasis", "tail": "across ℝⁿ without shear.", "stamp": "PROVEN"},
            {"kicker": "05 · Tensor Flow", "nodes": ["Input Vector x", "Linear Map A·x", "Eigen Scaling λx"], "hub": "INVARIANT", "region": "Phase Space"},
            {"kicker": "06 · Host Lesson", "l3_top": "Essence of Linear Algebra", "l3_main": "Pause and picture the grid before solving.", "l3_pill": "ZERO CAPTIONS"}
        ]
    },
    "alex-hormozi": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat Black + Inter",
        "font_weight": 900,
        "tracking": "-0.02em",
        "caps_rule": "ALL CAPS on 1–3 word profit hooks; clean Title Case in teaching breakdowns",
        "visual_archetype": "High-Contrast Unit Economics Whiteboard",
        "bg_motif": "dots",
        "card_radius": 12,
        "border_style": "bold_accent",
        "motion_feel": "Snappy 120ms slam-ins + instant 100→115% emphasis punches",
        "texture": "Matte black studio slate with subtle grain (zero fluff)",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Grand Slam Offer", "title": "Charge 10× more by removing risk", "sub": "The exact value equation behind $100M offers", "tag": "OFFER"},
            {"kicker": "02 · Unit Economics", "metric": "14.2×", "unit": "LTV to CAC leverage ratio", "ctx_label": "Payback", "ctx_val": "21 Days"},
            {"kicker": "03 · Margin Breakdown", "headline": "Commodity Service vs Grand Slam Offer", "a_label": "Commodity Retainer", "a_val": 24, "a_tag": "LOW MARGIN", "b_label": "Value-Priced Offer", "b_val": 88, "b_tag": "82% GROSS"},
            {"kicker": "04 · Legal Pad Playbook", "doc_title": "Value Equation Formula", "body": "Increase dream outcome and certainty while driving", "hl": "time delay & effort to zero.", "tail": "Price follows perceived likelihood.", "stamp": "PROFIT"},
            {"kicker": "05 · Acquisition Funnel", "nodes": ["Warm Lead Magnet", "Core Offer Stack", "Upsell Continuity"], "hub": "100M LEADS", "region": "Scale Map"},
            {"kicker": "06 · Masterclass Host", "l3_top": "Acquisition Playbook", "l3_main": "Make an offer people feel stupid saying no to.", "l3_pill": "VALUE EQUATION"}
        ]
    },
    "ali-abdaal": {
        "polarity": "light",
        "font_display": "'Plus Jakarta Sans', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Plus Jakarta Sans ExtraBold + Inter",
        "font_weight": 800,
        "tracking": "-0.02em",
        "caps_rule": "Warm friendly Title/Sentence Case; soft rounded pills only",
        "visual_archetype": "Warm Scandinavian Cream & Notion Cards",
        "bg_motif": "paper_dots",
        "card_radius": 18,
        "border_style": "soft_card",
        "motion_feel": "Gentle spring bounce (Fast-Out / Slow-In, 280ms calm settle)",
        "texture": "Warm cream stationery (#FDFBF7) with subtle tactile paper grain",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Feel-Good Productivity", "title": "Why discipline beats motivation slowly", "sub": "Three evidence-based levers from 140 studies", "tag": "SYSTEMS"},
            {"kicker": "02 · Study Benchmark", "metric": "3.4×", "unit": "Higher recall via active testing", "ctx_label": "Method", "ctx_val": "Spaced Recall"},
            {"kicker": "03 · Evidence Comparison", "headline": "Re-reading notes vs Active Recall", "a_label": "Passive Highlighting", "a_val": 28, "a_tag": "LOW RETENTION", "b_label": "Active Practice Tests", "b_val": 86, "b_tag": "PROVEN"},
            {"kicker": "04 · Book Highlight", "doc_title": "Kindle Note · Chapter 4", "body": "Positive emotion broadens cognitive capacity —", "hl": "make hard work feel lighter", "tail": "before optimizing your calendar.", "stamp": "KEY IDEA"},
            {"kicker": "05 · Habit Loop", "nodes": ["Tiny 2-Min Cue", "Playful Action", "Instant Reflection"], "hub": "FLOW STATE", "region": "Weekly Map"},
            {"kicker": "06 · Desk Conversation", "l3_top": "Evidence-Based Study", "l3_main": "Focus on enjoyment first, consistency follows.", "l3_pill": "SYSTEM 01"}
        ]
    },
    "cleo-abram": {
        "polarity": "dark",
        "font_display": "'Space Grotesk', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Space Grotesk Bold + Inter",
        "font_weight": 700,
        "tracking": "-0.025em",
        "caps_rule": "Clean modern sentence case with electric cyan metric badges",
        "visual_archetype": "Techno-Optimist Frontier Science HUD",
        "bg_motif": "tech_grid",
        "card_radius": 14,
        "border_style": "glass_cyan",
        "motion_feel": "Bright energetic 60fps sweeps with crisp inertial landing",
        "texture": "Deep space navy (#0D1117) with faint glowing orbital grid",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Huge If True", "title": "How quantum chips cool past deep space", "sub": "Inside the dilution refrigerator running at 15 mK", "tag": "FRONTIER"},
            {"kicker": "02 · Cryogenic Target", "metric": "15 mK", "unit": "Colder than interstellar vacuum", "ctx_label": "TRL Stage", "ctx_val": "Level 6"},
            {"kicker": "03 · Scaling Curve", "headline": "Error rate drop per logical qubit", "a_label": "2021 Physical Qubit", "a_val": 78, "a_tag": "NOISY", "b_label": "2026 Error-Corrected", "b_val": 19, "b_tag": "BREAKTHROUGH"},
            {"kicker": "04 · Lab Note", "doc_title": "Nature Physics · Peer Review", "body": "Surface-code entanglement crossed the", "hl": "fault-tolerance threshold", "tail": "for the first time at room-scale cryogenics.", "stamp": "VERIFIED"},
            {"kicker": "05 · Engineering Roadmap", "nodes": ["Superconducting Loop", "Microwave Pulse", "Logical Qubit"], "hub": "FAULT TOLERANT", "region": "Lab Network"},
            {"kicker": "06 · Science Host", "l3_top": "Huge If True · Episode 42", "l3_main": "We are finally crossing the error threshold.", "l3_pill": "15 MILLIKELVIN"}
        ]
    },
    "dhruv-rathee": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat ExtraBold + Inter",
        "font_weight": 800,
        "tracking": "-0.015em",
        "caps_rule": "ALL CAPS strictly on 1–3 word verdict pills; Title Case headlines",
        "visual_archetype": "Investigative Broadcast Navy & Gold-Bar Journalism",
        "bg_motif": "coord_grid",
        "card_radius": 12,
        "border_style": "gold_bar",
        "motion_feel": "Fast-Out / Slow-In broadcast glides with clean staggered proof cards",
        "texture": "Deep slate navy (#0F172A) with subtle dithered noise & warm gold bar accents",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Electoral Roll Audit", "title": "Decided by software alone.", "sub": "How automated checks flagged millions without hearings", "tag": "SUSPECT"},
            {"kicker": "02 · Scale of Deletions", "metric": "91,00,000", "unit": "Voters removed from state roll", "ctx_label": "Total Roll", "ctx_val": "7.6 Crore"},
            {"kicker": "03 · Field Data Contrast", "headline": "Who was actually affected most?", "a_label": "Baseline Constituencies", "a_val": 22, "a_tag": "LOWEST SHARE", "b_label": "Displaced Communities", "b_val": 88, "b_tag": "MOST AFFECTED"},
            {"kicker": "04 · Official Record", "doc_title": "Case File · Electoral Audit", "body": "Legacy spelling variation failed strict OCR check —", "hl": "no human review granted", "tail": "before status suspension.", "stamp": "SUSPECT"},
            {"kicker": "05 · National Pattern", "nodes": ["Policy Decay", "Media Noise", "Algorithmic Erasure"], "hub": "ONE SYSTEM", "region": "West Bengal · India"},
            {"kicker": "06 · Investigative Anchor", "l3_top": "West Bengal Audit", "l3_main": "The experiment is not over.", "l3_pill": "91 LAKH VOTERS"}
        ]
    },
    "gawx-art": {
        "polarity": "light",
        "font_display": "'Fraunces', Georgia, serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Fraunces Bold + Inter",
        "font_weight": 800,
        "tracking": "-0.02em",
        "caps_rule": "Playful editorial serif titles + chunky analog sticker bursts",
        "visual_archetype": "16mm Analog Film & Tactile Sketchbook Collage",
        "bg_motif": "paper_grain",
        "card_radius": 6,
        "border_style": "ink_offset",
        "motion_feel": "Tactile 12fps hand-drawn boil accents over smooth 30fps camera",
        "texture": "Kodak cream cardstock (#F4EDE2) with warm 16mm halation & grain",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Studio Diary", "title": "Drawing until my style broke.", "sub": "30 days of gouache, ink, and bad first drafts", "tag": "SKETCHBOOK"},
            {"kicker": "02 · Frame Count", "metric": "1,440", "unit": "Hand-painted frames on 300gsm paper", "ctx_label": "Cadence", "ctx_val": "12 FPS"},
            {"kicker": "03 · Creative Time", "headline": "Where a 10-minute film actually goes", "a_label": "Thumbnails & Failures", "a_val": 64, "a_tag": "EXPLORATION", "b_label": "Final Ink & Color", "b_val": 36, "b_tag": "EXECUTION"},
            {"kicker": "04 · Margin Note", "doc_title": "Sketchbook Page #19", "body": "Stop chasing spotless digital lines —", "hl": "texture hides perfectionism", "tail": "and gives every frame a pulse.", "stamp": "KEEP THIS"},
            {"kicker": "05 · Process Board", "nodes": ["Rough Thumbnail", "Color Script", "16mm Grain Pass"], "hub": "ANALOG SOUL", "region": "Studio Desk"},
            {"kicker": "06 · Studio Host", "l3_top": "Creative Process · Reel 04", "l3_main": "Make messy art before you judge it.", "l3_pill": "16MM LOOK"}
        ]
    },
    "iman-gadzhi": {
        "polarity": "dark",
        "font_display": "'Cormorant Garamond', Georgia, serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "font_label": "Cormorant Garamond + Plus Jakarta Sans",
        "font_weight": 700,
        "tracking": "0.02em",
        "caps_rule": "Editorial italic serif luxury titles; restrained champagne-gold tags",
        "visual_archetype": "Dark Luxury Obsidian & Frosted Champagne Glass",
        "bg_motif": "radial_noir",
        "card_radius": 10,
        "border_style": "champagne_hairline",
        "motion_feel": "Deliberate executive glide (360ms ease-out, zero bouncy clutter)",
        "texture": "Deep obsidian (#0B0C10) with whisper-fine film grain & hairline borders",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Wealth Architecture", "title": "Why asymmetric leverage wins quietly", "sub": "Building capital-light systems that compound", "tag": "PROTOCOL"},
            {"kicker": "02 · Margin Benchmark", "metric": "$1.8M", "unit": "Annualized lean operator revenue", "ctx_label": "Team Size", "ctx_val": "4 People"},
            {"kicker": "03 · Leverage Model", "headline": "Linear Hours vs Asymmetric Systems", "a_label": "Billable Time Model", "a_val": 26, "a_tag": "CAPPED", "b_label": "Productized Retainer", "b_val": 89, "b_tag": "COMPOUNDING"},
            {"kicker": "04 · Executive Memo", "doc_title": "Monk Mode Directive · Q4", "body": "Eliminate low-signal decisions and guard", "hl": "four deep-work hours daily", "tail": "before opening any inbox.", "stamp": "LOCKED"},
            {"kicker": "05 · Capital Flow", "nodes": ["Skill Acquisition", "High-Margin Cashflow", "Asset Compounding"], "hub": "SOVEREIGNTY", "region": "Global Ops"},
            {"kicker": "06 · Luxury Host", "l3_top": "Executive Briefing", "l3_main": "Focus is the rarest currency left.", "l3_pill": "MONK MODE"}
        ]
    },
    "johnny-harris": {
        "polarity": "light",
        "font_display": "'Oswald', sans-serif",
        "font_body": "'Playfair Display', Georgia, serif",
        "font_label": "Oswald Condensed + Playfair Display",
        "font_weight": 700,
        "tracking": "0.04em",
        "caps_rule": "Condensed uppercase map & chapter stamps; warm serif narrative copy",
        "visual_archetype": "Geopolitical Cartography & Archival Desk",
        "bg_motif": "map_grat",
        "card_radius": 4,
        "border_style": "editorial_ink",
        "motion_feel": "Continuous 3D camera glides over physical paper, maps & marker strokes",
        "texture": "Warm newsprint (#F4EFEA) with ocean navy maps (#1B263B) & chisel highlighter",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Border Geography", "title": "How one line redrew an entire region", "sub": "Tracing a century of treaties on physical maps", "tag": "ARCHIVE"},
            {"kicker": "02 · Maritime Chokepoint", "metric": "21%", "unit": "Global petroleum transit through one strait", "ctx_label": "Width", "ctx_val": "33 km"},
            {"kicker": "03 · Trade Corridor Shift", "headline": "Shipping volume before vs after treaty", "a_label": "Legacy Overland Route", "a_val": 31, "a_tag": "1954 BASELINE", "b_label": "Deep-Water Strait", "b_val": 87, "b_tag": "MODERN PEAK"},
            {"kicker": "04 · Declassified Cable", "doc_title": "Diplomatic Dispatch · 1971", "body": "Control of the narrow sea lane dictates", "hl": "regional energy leverage", "tail": "across three neighboring capitals.", "stamp": "DECLASSIFIED"},
            {"kicker": "05 · Cartography Route", "nodes": ["Treaty Boundary", "Port Chokepoint", "Global Supply Chain"], "hub": "STRATEGIC NECK", "region": "Bay of Bengal"},
            {"kicker": "06 · Desk Explainer", "l3_top": "Borders & Cartography", "l3_main": "Geography quietly writes modern headlines.", "l3_pill": "NATURAL EARTH"}
        ]
    },
    "kurzgesagt": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat ExtraBold + Inter",
        "font_weight": 800,
        "tracking": "0.00em",
        "caps_rule": "Clean bold geometric titles; strictly zero dialogue subtitles",
        "visual_archetype": "Flat-Vector Deep Space & Cosmic Scale Worlds",
        "bg_motif": "starfield",
        "card_radius": 20,
        "border_style": "vivid_pill",
        "motion_feel": "Playful rounded vector morphs & smooth planetary scale zooms",
        "texture": "Deep space indigo (#0B092B) with crisp soft-glow cosmic rings",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Cosmic Scale", "title": "What happens if we build a Dyson Swarm?", "sub": "Harvesting a star one solar mirror at a time", "tag": "ASTROPHYSICS"},
            {"kicker": "02 · Stellar Output", "metric": "3.8×10²⁶ W", "unit": "Energy radiated every single second", "ctx_label": "Type", "ctx_val": "Kardashev II"},
            {"kicker": "03 · Energy Scale", "headline": "Earth consumption vs 1% Solar Capture", "a_label": "Humanity Today", "a_val": 12, "a_tag": "TYPE 0.73", "b_label": "1% Dyson Swarm", "b_val": 94, "b_tag": "ABUNDANCE"},
            {"kicker": "04 · Physics Box", "doc_title": "Orbital Mirror Constraint", "body": "Solid shells tear under gravity — instead use", "hl": "millions of lightweight mirrors", "tail": "beaming power cleanly to collectors.", "stamp": "FEASIBLE"},
            {"kicker": "05 · Megastructure Loop", "nodes": ["Mine Mercury", "Launch Solar Sails", "Beam Energy"], "hub": "EXPONENTIAL", "region": "Inner Solar System"},
            {"kicker": "06 · Explainer Frame", "l3_top": "In a Nutshell · Deep Time", "l3_main": "We already know all the physics required.", "l3_pill": "ZERO SUBTITLES"}
        ]
    },
    "lemmino": {
        "polarity": "dark",
        "font_display": "'Cinzel', Georgia, serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Cinzel Wide-Tracked + Inter",
        "font_weight": 700,
        "tracking": "0.14em",
        "caps_rule": "Wide-tracked understated museum titles; strictly zero dialogue subtitles",
        "visual_archetype": "Museum Void Charcoal & Forensic Microfiche",
        "bg_motif": "wireframe",
        "card_radius": 3,
        "border_style": "silver_hairline",
        "motion_feel": "Clinical glacial 1.00→1.04× drifts with long 5–8s holds",
        "texture": "Museum void (#0A0A0C) with faint microfiche grain & archival silver lines",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Case File 1947", "title": "THE MISSING FLIGHT LOG", "sub": "Reconstructing forty minutes of radar silence", "tag": "UNSOLVED"},
            {"kicker": "02 · Radar Gap", "metric": "41 MIN", "unit": "Unexplained transponder blackout window", "ctx_label": "Altitude", "ctx_val": "28,400 FT"},
            {"kicker": "03 · Witness Audit", "headline": "Corroborated accounts vs Press reports", "a_label": "Primary Log Entries", "a_val": 79, "a_tag": "CONSISTENT", "b_label": "Newspaper Embellishments", "b_val": 21, "b_tag": "UNVERIFIED"},
            {"kicker": "04 · Microfiche Plate", "doc_title": "Exhibit 09 · Air Traffic Transcript", "body": "At 02:14 UTC the tower logged one final", "hl": "unidentified bearing shift", "tail": "before all telemetry ceased.", "stamp": "ARCHIVED"},
            {"kicker": "05 · Forensic Timeline", "nodes": ["01:33 Departure", "02:14 Bearing Drift", "02:55 Signal Lost"], "hub": "NO DEBRIS", "region": "North Atlantic"},
            {"kicker": "06 · Narrator Pause", "l3_top": "Forensic Reconstruction", "l3_main": "What remains is only what was written down.", "l3_pill": "CASE 1947"}
        ]
    },
    "magnatesmedia": {
        "polarity": "dark",
        "font_display": "'Bebas Neue', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Bebas Neue + Inter",
        "font_weight": 700,
        "tracking": "0.06em",
        "caps_rule": "Monumental gold/crimson condensed power headlines; zero dialogue captions",
        "visual_archetype": "Corporate Crime-Noir & Empire Gold Dossier",
        "bg_motif": "radial_noir",
        "card_radius": 6,
        "border_style": "gold_bar",
        "motion_feel": "Thriller punch-ins + 0.5s dead-stop silence drops before crash numbers",
        "texture": "Obsidian noir (#090A0F) with chiaroscuro gold spotlight & vignette",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Rise & Collapse", "title": "THE $32 BILLION ILLUSION", "sub": "How an empire hid insolvency behind polished PR", "tag": "FRAUD"},
            {"kicker": "02 · Peak Valuation", "metric": "$32.0B", "unit": "Wiped out in 96 hours", "ctx_label": "Deficit", "ctx_val": "-$8.9B"},
            {"kicker": "03 · Balance Sheet Reality", "headline": "Reported Liquidity vs Actual Reserves", "a_label": "Audited Cash on Hand", "a_val": 14, "a_tag": "LIQUID", "b_label": "Missing Customer Funds", "b_val": 86, "b_tag": "INSOLVENT"},
            {"kicker": "04 · Federal Indictment", "doc_title": "Southern District Filing · Count I", "body": "Internal ledgers revealed customer deposits were", "hl": "quietly diverted to cover losses", "tail": "for eighteen consecutive months.", "stamp": "SUBPOENA"},
            {"kicker": "05 · Shell Structure", "nodes": ["Retail Deposits", "Sister Trading Desk", "Illiquid Collateral"], "hub": "BANK RUN", "region": "Offshore Web"},
            {"kicker": "06 · Noir Narrative", "l3_top": "Corporate Crime Dossier", "l3_main": "Every bubble looks invincible until Friday.", "l3_pill": "CHAPTER 01"}
        ]
    },
    "matt-d-avella": {
        "polarity": "light",
        "font_display": "'Inter', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Inter Bold (Swiss Minimal)",
        "font_weight": 700,
        "tracking": "-0.03em",
        "caps_rule": "Restrained lowercase/sentence case with >=45% calm negative space",
        "visual_archetype": "Swiss Minimalist Alabaster & Terracotta Grids",
        "bg_motif": "clean_alabaster",
        "card_radius": 8,
        "border_style": "minimal_hairline",
        "motion_feel": "Unrushed 350ms linear-out settles; deliberate deadpan pauses",
        "texture": "Warm alabaster (#F7F5F0) with ultra-clean matte finish",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · 30-Day Experiment", "title": "What quitting caffeine actually felt like.", "sub": "Tracking sleep, focus, and mood for one month", "tag": "HABITS"},
            {"kicker": "02 · Sleep Gain", "metric": "+48 min", "unit": "Average deep sleep per night", "ctx_label": "Days", "ctx_val": "30 / 30"},
            {"kicker": "03 · Focus Curve", "headline": "Afternoon crash frequency", "a_label": "3 Cups Daily", "a_val": 76, "a_tag": "WEEK 1", "b_label": "Zero Caffeine", "b_val": 18, "b_tag": "WEEK 4"},
            {"kicker": "04 · Journal Entry", "doc_title": "Day 14 · Field Note", "body": "The hardest part wasn't fatigue — it was", "hl": "breaking the morning ritual", "tail": "I had run on autopilot for ten years.", "stamp": "DAY 14"},
            {"kicker": "05 · Minimal Loop", "nodes": ["Remove Friction", "Track One Metric", "Keep What Sticks"], "hub": "LESS NOISE", "region": "30-Day Arc"},
            {"kicker": "06 · Documentary Host", "l3_top": "Intentional Living", "l3_main": "Small experiments teach more than big rules.", "l3_pill": "DAY 30"}
        ]
    },
    "mrwhosetheboss": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat Black + Inter",
        "font_weight": 900,
        "tracking": "-0.025em",
        "caps_rule": "Punchy 1–3 word verdict pops; razor-sharp hardware spec tables",
        "visual_archetype": "Flagship Bento Tech Spec & Shootout Grid",
        "bg_motif": "tech_grid",
        "card_radius": 16,
        "border_style": "glass_blue",
        "motion_feel": "High-velocity spring snaps (180ms) with glossy Bento card flips",
        "texture": "Studio navy-black (#080A0F) with subtle blue/cyan rim lighting",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Camera Shootout", "title": "The blind test nobody predicted.", "sub": "Testing 5 flagship sensors across 40 real scenes", "tag": "BENCHMARK"},
            {"kicker": "02 · Battery Drain", "metric": "11h 42m", "unit": "Continuous screen-on endurance", "ctx_label": "Peak Nits", "ctx_val": "3,000"},
            {"kicker": "03 · Thermal Throttle", "headline": "Sustained GPU performance after 20 min", "a_label": "Competitor Flagship", "a_val": 61, "a_tag": "THROTTLED", "b_label": "Vapor-Chamber Winner", "b_val": 92, "b_tag": "SUSTAINED"},
            {"kicker": "04 · Lab Spec Card", "doc_title": "1-Inch Sensor Readout", "body": "Dual-gain HDR captures two stops more", "hl": "shadow detail in low light", "tail": "without over-sharpening skin tones.", "stamp": "WINNER"},
            {"kicker": "05 · Bento Architecture", "nodes": ["3nm SoC Core", "Vapor Cooling", "Si-Carbon Cell"], "hub": "FLAGSHIP", "region": "Spec Grid"},
            {"kicker": "06 · Studio Review", "l3_top": "Hardware Shootout · 2026", "l3_main": "Specs on paper never tell the whole story.", "l3_pill": "BLIND TEST"}
        ]
    },
    "nerdwriter1": {
        "polarity": "dark",
        "font_display": "'Playfair Display', Georgia, serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Playfair Display + Inter",
        "font_weight": 700,
        "tracking": "0.01em",
        "caps_rule": "Literary serif titles & quiet annotations; strictly zero subtitles",
        "visual_archetype": "Gallery Essay Cinema & Antique Gold Frames",
        "bg_motif": "radial_noir",
        "card_radius": 4,
        "border_style": "ochre_frame",
        "motion_feel": "Contemplative slow reveals with rhetorical caesuras (0.5–0.9s)",
        "texture": "Cinema matte black (#0A0A0A) with antique ivory gallery plates",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Visual Essay", "title": "How framing builds silent dread", "sub": "Why negative space speaks louder than dialogue", "tag": "CINEMA"},
            {"kicker": "02 · Shot Length", "metric": "14.8 s", "unit": "Average unbroken take in Act III", "ctx_label": "Lens", "ctx_val": "35mm"},
            {"kicker": "03 · Visual Rhythm", "headline": "Cut frequency: Dialogue vs Climax", "a_label": "Exposition Scenes", "a_val": 68, "a_tag": "BRISK CUTS", "b_label": "Final Revelation", "b_val": 22, "b_tag": "HELD GAZE"},
            {"kicker": "04 · Essay Excerpt", "doc_title": "On Composition · Frame Study", "body": "By placing the character off-center against", "hl": "an empty architectural doorway,", "tail": "the camera turns stillness into suspense.", "stamp": "STUDY 04"},
            {"kicker": "05 · Motif Structure", "nodes": ["Wide Isolation", "Locked Eyeline", "Unresolved Hold"], "hub": "SUBTEXT", "region": "Act Structure"},
            {"kicker": "06 · Essay Narrator", "l3_top": "Understanding Art & Film", "l3_main": "Notice what the camera refuses to show you.", "l3_pill": "ESSAY"}
        ]
    },
    "nitish-rajput": {
        "polarity": "dark",
        "font_display": "'Poppins', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Poppins ExtraBold + Inter",
        "font_weight": 800,
        "tracking": "-0.01em",
        "caps_rule": "Bold forensic headings; ALL CAPS strictly on 1–3 word verdict stamps",
        "visual_archetype": "Forensic Charcoal Desk & Court-Gazette Parchment",
        "bg_motif": "coord_grid",
        "card_radius": 8,
        "border_style": "forensic_red",
        "motion_feel": "Measured authoritative glides + red pen circles + under-ink yellow sweeps",
        "texture": "Forensic charcoal (#121316) hosting crisp aged court parchment (#EAE2D6)",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Statutory Audit", "title": "What the official gazette actually says.", "sub": "Cross-checking public claims against primary court records", "tag": "CASE FILE"},
            {"kicker": "02 · Verified Figure", "metric": "₹4,280 Cr", "unit": "Discrepancy flagged in CAG report", "ctx_label": "Audit Span", "ctx_val": "2019–25"},
            {"kicker": "03 · Record Audit", "headline": "Sanctioned budget vs Ground utilization", "a_label": "Released to Contractors", "a_val": 89, "a_tag": "DISBURSED", "b_label": "Verified Completion", "b_val": 31, "b_tag": "AUDIT GAP"},
            {"kicker": "04 · Court Filing", "doc_title": "High Court Order · Clause 14(b)", "body": "Statutory clearance was bypassed and", "hl": "mandatory public hearing skipped", "tail": "despite written departmental objections.", "stamp": "DISCREPANCY"},
            {"kicker": "05 · Evidence Chain", "nodes": ["RTI Reply #42", "CAG Audit Para", "Supreme Court Order"], "hub": "PRIMARY PROOF", "region": "State Audit Map"},
            {"kicker": "06 · Forensic Host", "l3_top": "Primary Document Investigation", "l3_main": "Read the primary order, never just the headline.", "l3_pill": "COURT RECORD"}
        ]
    },
    "think-school": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Poppins', sans-serif",
        "font_label": "Montserrat ExtraBold + Poppins",
        "font_weight": 800,
        "tracking": "-0.015em",
        "caps_rule": "Crisp Title Case strategy headers + Gold/Teal/Crimson keyword pills",
        "visual_archetype": "Macro Business Strategy Navy & Corridor Charts",
        "bg_motif": "coord_grid",
        "card_radius": 12,
        "border_style": "gold_bar",
        "motion_feel": "Crisp case-study reveals with clear numbered pillars & trade arrows",
        "texture": "Deep strategy navy (#0B192C) with clean slate cards & teal/gold signals",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Business Case Study", "title": "How India's freight policy shifted industry.", "sub": "Three macro levers behind regional manufacturing", "tag": "STRATEGY"},
            {"kicker": "02 · Export Surge", "metric": "$44.2B", "unit": "Electronics manufacturing output", "ctx_label": "CAGR", "ctx_val": "+28.4%"},
            {"kicker": "03 · Cost Advantage", "headline": "Logistics cost as % of GDP", "a_label": "Legacy Rail/Road Split", "a_val": 74, "a_tag": "14% GDP", "b_label": "Dedicated Freight Corridor", "b_val": 42, "b_tag": "8% TARGET"},
            {"kicker": "04 · Policy Brief", "doc_title": "Industrial Competitiveness Memo", "body": "Subsidizing raw transport neutralized local", "hl": "mineral proximity advantage", "tail": "while port hubs captured downstream margins.", "stamp": "KEY LESSON"},
            {"kicker": "05 · Supply Corridor", "nodes": ["Raw Input Hub", "Port Logistics", "Export Assembly"], "hub": "SCALE MOAT", "region": "India Corridor"},
            {"kicker": "06 · Case Study Host", "l3_top": "Business Strategy Breakdown", "l3_main": "Incentives shape geography faster than speeches.", "l3_pill": "CASE STUDY"}
        ]
    },
    "veritasium": {
        "polarity": "dark",
        "font_display": "'Inter', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Inter Bold + Clean Lab Sans",
        "font_weight": 800,
        "tracking": "-0.02em",
        "caps_rule": "Clear curiosity-question headlines; strictly zero dialogue subtitles",
        "visual_archetype": "Midnight Lab Physics Vectors & Paradox Diagrams",
        "bg_motif": "coord_grid",
        "card_radius": 10,
        "border_style": "cyan_clean",
        "motion_feel": "Sharp hook beats -> steady 5–8s physics diagram holds",
        "texture": "Midnight lab slate (#0B132B) with luminous cyan/amber vector plots",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Physics Paradox", "title": "Why the fastest path isn't a straight line.", "sub": "Testing intuition against the brachistochrone curve", "tag": "PARADOX"},
            {"kicker": "02 · Time Advantage", "metric": "-18.6%", "unit": "Faster descent on the cycloid track", "ctx_label": "Gravity", "ctx_val": "9.81 m/s²"},
            {"kicker": "03 · Experiment Result", "headline": "Arrival speed across three ramp shapes", "a_label": "Straight Inclined Ramp", "a_val": 64, "a_tag": "SLOWER", "b_label": "Cycloid Gravity Curve", "b_val": 91, "b_tag": "OPTIMAL"},
            {"kicker": "04 · Field Principle", "doc_title": "Fermat's Principle of Least Time", "body": "Steep early acceleration trades extra path length for", "hl": "higher average velocity", "tail": "across the entire remaining run.", "stamp": "PROVEN"},
            {"kicker": "05 · Force Vector Chain", "nodes": ["Initial Drop", "Peak Tangential g", "Minimal Transit"], "hub": "LEAST TIME", "region": "Phase Diagram"},
            {"kicker": "06 · Science Host", "l3_top": "Veritasium Experiment", "l3_main": "Our intuition optimizes distance, nature optimizes time.", "l3_pill": "EXPERIMENT"}
        ]
    },
    "vox": {
        "polarity": "light",
        "font_display": "'Playfair Display', Georgia, serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Playfair Display + Inter",
        "font_weight": 700,
        "tracking": "-0.015em",
        "caps_rule": "Editorial newspaper headlines + Canary yellow under-ink highlights; zero subtitles",
        "visual_archetype": "Warm Archival Newsprint & Print Data Journalism",
        "bg_motif": "halftone",
        "card_radius": 6,
        "border_style": "editorial_ink",
        "motion_feel": "Crisp editorial sweeps with under-ink canary highlights & tactile print cards",
        "texture": "Warm newsprint (#F2EFE9) with subtle halftone dot grid & crisp ink borders",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Urbanism Explainer", "title": "Why modern cities feel louder than ever", "sub": "Mapping decibel design across six decades of street grids", "tag": "DATA JOURNALISM"},
            {"kicker": "02 · Acoustic Shift", "metric": "+11 dB", "unit": "Average street noise rise since 1975", "ctx_label": "Source", "ctx_val": "Acoustic Survey"},
            {"kicker": "03 · Street Design Audit", "headline": "Perceived noise by street geometry", "a_label": "Tree-Lined Mixed Street", "a_val": 34, "a_tag": "QUIET", "b_label": "Six-Lane Asphalt Arterial", "b_val": 88, "b_tag": "HIGH STRESS"},
            {"kicker": "04 · Print Clipping", "doc_title": "Municipal Planning Journal · 2026", "body": "Reducing lane width by just two feet lowers", "hl": "tire-road roar by half", "tail": "while doubling pedestrian foot traffic.", "stamp": "DATA"},
            {"kicker": "05 · Policy Chain", "nodes": ["Zoning Code", "Asphalt Width", "Acoustic Load"], "hub": "STREET DESIGN", "region": "Metro Grid"},
            {"kicker": "06 · Explainer Card", "l3_top": "Vox · Urban Design", "l3_main": "Cities aren't naturally loud — cars are.", "l3_pill": "SOURCE: EPA"}
        ]
    },
    # Short-Form Specialists
    "ankur-warikoo": {
        "polarity": "dark",
        "font_display": "'Poppins', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Poppins Bold + Inter",
        "font_weight": 700,
        "tracking": "-0.015em",
        "caps_rule": "Clean readable sentence-case finance insights + yellow/green keyword pops",
        "visual_archetype": "Personal Finance SIP Navy & Compounding Splits",
        "bg_motif": "coord_grid",
        "card_radius": 14,
        "border_style": "gold_bar",
        "motion_feel": "Calm structured card flips with tabular ₹ compounding counters",
        "texture": "Deep slate navy (#0F172A) with clean card separation",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Compounding Math", "title": "Start 5 years early, invest half as much.", "sub": "Person A vs Person B at 12% index SIP", "tag": "FINANCE"},
            {"kicker": "02 · Corpus at 50", "metric": "₹3.52 Cr", "unit": "On just ₹15,000/month started at 25", "ctx_label": "Return", "ctx_val": "12% XIRR"},
            {"kicker": "03 · Person A vs B", "headline": "Starting at Age 25 vs Age 32", "a_label": "Starts at 32 (₹25k/mo)", "a_val": 49, "a_tag": "₹1.9 Cr", "b_label": "Starts at 25 (₹15k/mo)", "b_val": 90, "b_tag": "₹3.5 Cr"},
            {"kicker": "04 · Rule of Thumb", "doc_title": "20-Year SIP Reality Check", "body": "In the final five years alone, compounding generates", "hl": "more than all your deposits combined.", "tail": "Time beats timing every cycle.", "stamp": "START EARLY"},
            {"kicker": "05 · Money Allocation", "nodes": ["Emergency Fund", "Index SIP Core", "Annual Step-Up"], "hub": "FREEDOM", "region": "Wealth Plan"},
            {"kicker": "06 · Finance Short", "l3_top": "Personal Finance · SIP", "l3_main": "Waiting 5 years costs more than you think.", "l3_pill": "12% SIP"}
        ]
    },
    "codie-sanchez": {
        "polarity": "dark",
        "font_display": "'Syne', sans-serif",
        "font_body": "'Montserrat', sans-serif",
        "font_label": "Syne ExtraBold + Montserrat",
        "font_weight": 800,
        "tracking": "-0.02em",
        "caps_rule": "Assertive bold headlines + Wall-Street emerald & old-money gold P&L pills",
        "visual_archetype": "Wall-Street Forest Green & Old-Money Broadsheet P&L",
        "bg_motif": "paper_dots",
        "card_radius": 8,
        "border_style": "gold_bar",
        "motion_feel": "Confident sharp ledger drops & crisp green cashflow ticks",
        "texture": "Deep Wall-Street forest green (#0A2619) with parchment broadsheets",
        "default_engine": "Vintage Dossier PRO",
        "samples": [
            {"kicker": "01 · Boring Businesses", "title": "The unsexy laundromat printing cash.", "sub": "Breaking down a real seller-financed P&L", "tag": "CASHFLOW"},
            {"kicker": "02 · Net Profit", "metric": "$184K/yr", "unit": "Owner cashflow on 10% down", "ctx_label": "Multiple", "ctx_val": "2.8× SDE"},
            {"kicker": "03 · Deal Structure", "headline": "Bank Loan vs Seller Financing", "a_label": "Cash Buyer Equity", "a_val": 32, "a_tag": "CAPITAL HEAVY", "b_label": "Seller-Note Cash Return", "b_val": 88, "b_tag": "HIGH ROI"},
            {"kicker": "04 · Real P&L Ledger", "doc_title": "Quarterly Cashflow Statement", "body": "Recurring commercial routes lock in", "hl": "85% predictable revenue", "tail": "before adding automated pickup upsells.", "stamp": "PROFITABLE"},
            {"kicker": "05 · Acquisition Path", "nodes": ["Find Retiring Owner", "Seller Financing", "Modernize Ops"], "hub": "CASHFLOW", "region": "Deal Map"},
            {"kicker": "06 · Contrarian Host", "l3_top": "Contrarian Thinking", "l3_main": "Boring businesses build quiet generational wealth.", "l3_pill": "P&L AUDIT"}
        ]
    },
    "doctor-mike": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat Black + Inter",
        "font_weight": 900,
        "tracking": "-0.015em",
        "caps_rule": "Crisp medical Myth/Fact badges (Emerald vs Crimson) + bold clinical headers",
        "visual_archetype": "Clinical Scrub Navy & Myth-vs-Fact Checkups",
        "bg_motif": "dots",
        "card_radius": 14,
        "border_style": "clinical_emerald",
        "motion_feel": "Snappy clinical Myth/Fact stamps + smooth ECG pulse readouts",
        "texture": "Clinical scrub navy (#0B2545) with crisp off-white clinical cards",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Medical Myth Check", "title": "Does cracking knuckles cause arthritis?", "sub": "What 60 years of clinical imaging proves", "tag": "MYTH BUSTED"},
            {"kicker": "02 · Clinical Study", "metric": "0.0%", "unit": "Increased arthritis incidence across trials", "ctx_label": "Sample", "ctx_val": "215 Hands"},
            {"kicker": "03 · Evidence Verdict", "headline": "Viral Claim vs Peer-Reviewed MRI", "a_label": "Viral Internet Myth", "a_val": 18, "a_tag": "MYTH", "b_label": "Gas Cavitation Bubble", "b_val": 94, "b_tag": "FACT"},
            {"kicker": "04 · Clinical Note", "doc_title": "Journal of the ABFM · Summary", "body": "The audible pop comes from synovial", "hl": "nitrogen bubble collapse,", "tail": "not cartilage grinding against bone.", "stamp": "FACT"},
            {"kicker": "05 · Physiology Flow", "nodes": ["Joint Stretches", "Pressure Drops", "Gas Cavity Pops"], "hub": "HARMLESS", "region": "Joint Study"},
            {"kicker": "06 · Clinic Host", "l3_top": "Evidence-Based Medicine", "l3_main": "Check the peer-reviewed data before panicking.", "l3_pill": "CLINICAL FACT"}
        ]
    },
    "jeff-nippard": {
        "polarity": "dark",
        "font_display": "'Bebas Neue', sans-serif",
        "font_body": "'Montserrat', sans-serif",
        "font_label": "Bebas Neue + Montserrat",
        "font_weight": 700,
        "tracking": "0.04em",
        "caps_rule": "Tier-list S/A/B rank tags + clean scientific study highlights",
        "visual_archetype": "Science-Based Hypertrophy Lab & Tier-List Cards",
        "bg_motif": "coord_grid",
        "card_radius": 10,
        "border_style": "cyan_clean",
        "motion_feel": "Precision bar animations + study paper highlight cards",
        "texture": "Gym charcoal (#0E1015) with crisp study cards & cyan/gold ranks",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Biomechanics Audit", "title": "STRETCH-MEDIATED HYPERTROPHY", "sub": "Why lengthened partials beat top-half reps", "tag": "S-TIER"},
            {"kicker": "02 · Muscle Growth", "metric": "+41%", "unit": "Greater quad hypertrophy in deep stretch", "ctx_label": "Meta-Analysis", "ctx_val": "8 Trials"},
            {"kicker": "03 · Exercise Tier Audit", "headline": "Stimulus-to-Fatigue Ratio", "a_label": "Shortened-Only Partial", "a_val": 38, "a_tag": "C-TIER", "b_label": "Deep Lengthened ROM", "b_val": 92, "b_tag": "S-TIER"},
            {"kicker": "04 · PubMed Study", "doc_title": "JSCR · Resistance Profile Trial", "body": "Loading the target muscle at peak length drove", "hl": "significantly greater sarcomere growth", "tail": "at identical weekly set volume.", "stamp": "S-TIER"},
            {"kicker": "05 · Training Logic", "nodes": ["Deep Stretch Tension", "Controlled Eccentric", "Close to Failure"], "hub": "MAX GROWTH", "region": "EMG Profile"},
            {"kicker": "06 · Science Coach", "l3_top": "Evidence-Based Training", "l3_main": "Control the bottom of every single rep.", "l3_pill": "PUBMED DATA"}
        ]
    },
    "labour-law-advisor": {
        "polarity": "dark",
        "font_display": "'Poppins', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Poppins ExtraBold + Inter",
        "font_weight": 800,
        "tracking": "-0.01em",
        "caps_rule": "Clear Indian tax/legal headers + tabular ₹ numbers + mint/crimson verdicts",
        "visual_archetype": "Authority Navy & Govt Circular Clause Breakdown",
        "bg_motif": "coord_grid",
        "card_radius": 12,
        "border_style": "gold_bar",
        "motion_feel": "Sharp split-screen regime comparisons + circular yellow highlights",
        "texture": "Authority navy (#0A2540) with ivory official circular highlights",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Consumer Rights", "title": "Hidden bank fee you can reverse today.", "sub": "Exact RBI circular clause that protects cardholders", "tag": "RBI RULE"},
            {"kicker": "02 · Penalty Cap", "metric": "₹0", "unit": "Zero liability if reported within 3 days", "ctx_label": "Circular", "ctx_val": "RBI 2017"},
            {"kicker": "03 · Tax Regime Split", "headline": "Old vs New Regime at ₹15 Lakh CTC", "a_label": "Old Regime (Low Ded.)", "a_val": 74, "a_tag": "HIGHER TAX", "b_label": "New Regime Standard", "b_val": 48, "b_tag": "SAVES ₹42K"},
            {"kicker": "04 · Official Circular", "doc_title": "RBI Master Direction · Clause 6", "body": "Upon unauthorized transaction notice, the bank must", "hl": "shadow-credit within 10 working days", "tail": "while investigation proceeds.", "stamp": "PROTECTED"},
            {"kicker": "05 · Escalation Ladder", "nodes": ["Written Bank Ticket", "Nodal Officer (30d)", "RBI Ombudsman"], "hub": "FULL REFUND", "region": "India Law"},
            {"kicker": "06 · Legal Explainer", "l3_top": "Jagruk Consumer · LLA", "l3_main": "Always cite the circular number in writing.", "l3_pill": "RBI CLAUSE"}
        ]
    },
    "mark-rober": {
        "polarity": "dark",
        "font_display": "'Montserrat', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Montserrat Black + JetBrains Mono",
        "font_weight": 900,
        "tracking": "0.02em",
        "caps_rule": "High-energy engineering callouts + safety-orange & CAD cyan telemetry",
        "visual_archetype": "CrunchLabs CAD Telemetry & Force-Vector HUD",
        "bg_motif": "tech_grid",
        "card_radius": 8,
        "border_style": "cad_orange",
        "motion_feel": "High-energy physics pop-ins + precision CAD tracking brackets",
        "texture": "Workshop slate (#0D1117) with subtle blueprint CAD grid",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Engineering Build", "title": "Can a robot beat an Olympic archer?", "sub": "High-speed computer vision + carbon launch rig", "tag": "CAD BUILD"},
            {"kicker": "02 · Impact Velocity", "metric": "94 m/s", "unit": "Arrow launch speed at 2ms tracking lag", "ctx_label": "Accuracy", "ctx_val": "±1.4 mm"},
            {"kicker": "03 · Prototype Iterations", "headline": "Hit rate across 3 mechanical versions", "a_label": "Mark I Servo Rig", "a_val": 31, "a_tag": "TOO SLOW", "b_label": "Mark III Optical Lock", "b_val": 98, "b_tag": "BULLSEYE"},
            {"kicker": "04 · Build Spec", "doc_title": "CrunchLabs Telemetry Log #08", "body": "Switching to brushless direct-drive actuators cut", "hl": "reaction latency by 84%", "tail": "to intercept moving targets mid-air.", "stamp": "LOCKED"},
            {"kicker": "05 · Control Loop", "nodes": ["240fps IR Cam", "Trajectory Solver", "Pneumatic Release"], "hub": "BULLSEYE", "region": "Test Range"},
            {"kicker": "06 · Workshop Host", "l3_top": "Engineering Breakdown", "l3_main": "Test fast, break prototypes, trust the math.", "l3_pill": "MARK III"}
        ]
    },
    "mrbeast": {
        "polarity": "dark",
        "font_display": "'Luckiest Guy', sans-serif",
        "font_body": "'Montserrat', sans-serif",
        "font_label": "Luckiest Guy + Montserrat ExtraBold",
        "font_weight": 700,
        "tracking": "0.02em",
        "caps_rule": "Hyper-vivid ALL-CAPS challenge numbers & win/danger badges",
        "visual_archetype": "High-Stakes Challenge Tracker & Prize Counter",
        "bg_motif": "dots",
        "card_radius": 16,
        "border_style": "vivid_yellow",
        "motion_feel": "Hyper-energetic 150ms scale bounces & LED countdown ticks",
        "texture": "Deep punchy dark (#0A0A0A) with maximum-chroma yellow/green/red pops",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Challenge Stakes", "title": "LAST TO LEAVE THE CIRCLE!", "sub": "100 contestants · 100 hours · One winner", "tag": "CHALLENGE"},
            {"kicker": "02 · Grand Prize", "metric": "$500,000", "unit": "Remaining cash prize on the line", "ctx_label": "Left", "ctx_val": "4 / 100"},
            {"kicker": "03 · Survival Tracker", "headline": "Contestants remaining by Day", "a_label": "Day 1 Eliminations", "a_val": 64, "a_tag": "OUT", "b_label": "Day 4 Finalists", "b_val": 94, "b_tag": "FINAL ROUND"},
            {"kicker": "04 · Challenge Rule", "doc_title": "Official Circle Rule #01", "body": "Step even one inch over the red line and", "hl": "you instantly forfeit the prize", "tail": "while the cash rolls to the survivors.", "stamp": "ELIMINATED"},
            {"kicker": "05 · Escalation Arc", "nodes": ["Hour 01 Setup", "Hour 48 Temptation", "Hour 100 Showdown"], "hub": "$500K WIN", "region": "Arena Map"},
            {"kicker": "06 · Challenge Host", "l3_top": "100-Hour Challenge", "l3_main": "Who holds on for the final 60 seconds?", "l3_pill": "4 LEFT"}
        ]
    },
    "varun-mayya": {
        "polarity": "dark",
        "font_display": "'Syne', sans-serif",
        "font_body": "'Inter', sans-serif",
        "font_label": "Syne ExtraBold + JetBrains Mono",
        "font_weight": 800,
        "tracking": "-0.02em",
        "caps_rule": "Sharp sentence-case AI briefs + monospace benchmark numbers",
        "visual_archetype": "AI Systems Terminal & ArXiv Emerald Benchmarks",
        "bg_motif": "tech_grid",
        "card_radius": 8,
        "border_style": "emerald_terminal",
        "motion_feel": "Snappy terminal diffs & rapid benchmark bar wipes (180ms)",
        "texture": "Deep space black (#08090D) with emerald/cyan telemetry lines",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · AI Systems Brief", "title": "Why sparse MoE just crushed inference cost.", "sub": "Activating 8% of weights per token at frontier quality", "tag": "ARXIV"},
            {"kicker": "02 · Token Cost Drop", "metric": "-91%", "unit": "Cost per million output tokens YoY", "ctx_label": "Throughput", "ctx_val": "310 tok/s"},
            {"kicker": "03 · Benchmark Split", "headline": "Dense Model vs Sparse Router Latency", "a_label": "Legacy Dense 400B", "a_val": 84, "a_tag": "HIGH LATENCY", "b_label": "Sparse MoE Active 32B", "b_val": 24, "b_tag": "3.5× FASTER"},
            {"kicker": "04 · ArXiv Excerpt", "doc_title": "Paper 2604.1182 · Section 3.2", "body": "Auxiliary-loss-free load balancing eliminates", "hl": "routing collapse across 128 experts", "tail": "without degrading coding benchmarks.", "stamp": "SOTA"},
            {"kicker": "05 · Inference Stack", "nodes": ["Prompt Router", "Active Expert Shards", "Speculative Decode"], "hub": "310 TOK/S", "region": "Cluster Map"},
            {"kicker": "06 · Tech Breakdown", "l3_top": "AI Engineering · Brief", "l3_main": "Inference economics changed overnight.", "l3_pill": "MOE ARCH"}
        ]
    },
    "zack-d-films": {
        "polarity": "dark",
        "font_display": "'Anton', sans-serif",
        "font_body": "'Montserrat', sans-serif",
        "font_label": "Anton Impact + Montserrat Bold",
        "font_weight": 700,
        "tracking": "0.02em",
        "caps_rule": "Bold ALL-CAPS cutaway headlines + warning gold/crimson pointer callouts",
        "visual_archetype": "3D Mechanical & Anatomical Cross-Section Cutaways",
        "bg_motif": "radial_noir",
        "card_radius": 8,
        "border_style": "crimson_cutaway",
        "motion_feel": "Rapid step-by-step mechanical sequence with crisp pressure gauges",
        "texture": "Render void (#141416) with warm bone-cream & crimson cutaway contrast",
        "default_engine": "video-shotcraft",
        "samples": [
            {"kicker": "01 · Inside Look", "title": "HOW AN EJECTION SEAT SAVES YOU", "sub": "0.4 seconds of explosive engineering explained", "tag": "CUTAWAY"},
            {"kicker": "02 · Peak G-Force", "metric": "14 G", "unit": "Rocket catapult acceleration in 0.2s", "ctx_label": "Clearance", "ctx_val": "90 Feet"},
            {"kicker": "03 · Sequence Timing", "headline": "Canopy blow vs Drogue chute deployment", "a_label": "Canopy Detonation", "a_val": 24, "a_tag": "0.18 SEC", "b_label": "Main Chute Inflation", "b_val": 88, "b_tag": "2.40 SEC"},
            {"kicker": "04 · Mechanism Callout", "doc_title": "Cross-Section · Stage 02", "body": "Dual leg-restraint garters snap taut to prevent", "hl": "wind-blast flail injuries", "tail": "at 600-knot cockpit exit speed.", "stamp": "STAGE 02"},
            {"kicker": "05 · Action Sequence", "nodes": ["Pull Handle", "Canopy Shatters", "Rocket Fires"], "hub": "SAFE EXIT", "region": "Cockpit Cutaway"},
            {"kicker": "06 · Explainer Voice", "l3_top": "Mechanical Cutaway", "l3_main": "Every millisecond is mechanically timed.", "l3_pill": "0.4 SECONDS"}
        ]
    },
}

raw = json.loads(SRC.read_text(encoding="utf-8"))
portable_items = []

for bucket in ("long_form", "short_form"):
    for item in raw[bucket]:
        slug = item["slug"]
        fmt = item["format"]  # "long-form" or "short-form"
        uid = f"{slug}-{'long' if fmt == 'long-form' else 'short'}"
        prof = CREATOR_PROFILES[slug]
        t = item["tokens"]
        # Ensure zero raw #000000 / harsh #FFFFFF per editing-ground-rules!
        canvas_dark = "#0B0E16" if t["canvas_dark"].upper() == "#000000" else t["canvas_dark"]
        canvas_light = "#F5F2EA" if t["canvas_light"].upper() == "#FFFFFF" else t["canvas_light"]
        ink_light = "#F4F6FA" if t["ink_light"].upper() == "#FFFFFF" else t["ink_light"]
        ink_dark = "#12151E" if t["ink_dark"].upper() == "#000000" else t["ink_dark"]

        is_light = prof["polarity"] == "light"
        primary_canvas = canvas_light if is_light else canvas_dark
        primary_surface = "#FAF8F3" if is_light else t["surface_dark"]
        primary_ink = ink_dark if is_light else ink_light

        portable_items.append({
            "id": uid,
            "slug": slug,
            "creator": item["creator"],
            "format": fmt,
            "aspect": "16:9" if fmt == "long-form" else "9:16",
            "niche": item["niche"],
            "color_family": item["color_family"],
            "polarity": prof["polarity"],
            "default_engine": prof["default_engine"],
            "captions": item["captions"],
            "pacing": item["pacing"],
            "hex_palette": item["hex_palette"][:6],
            "tokens": {
                "canvas": primary_canvas,
                "surface": primary_surface,
                "canvas_dark": canvas_dark,
                "surface_dark": t["surface_dark"],
                "canvas_light": canvas_light,
                "ink": primary_ink,
                "ink_light": ink_light,
                "ink_dark": ink_dark,
                "muted": t["muted"],
                "accent_primary": t["accent_primary"],
                "accent_alert": t["accent_alert"],
                "accent_secondary": t["accent_secondary"],
                "highlighter": t["highlighter"],
            },
            "typography": {
                "display_css": prof["font_display"],
                "body_css": prof["font_body"],
                "label": prof["font_label"],
                "display_raw": item["fonts"]["display"],
                "body_raw": item["fonts"]["body"],
                "weight": prof["font_weight"],
                "tracking": prof["tracking"],
                "caps_rule": prof["caps_rule"],
                "captions": item["captions"],
            },
            "visuals": {
                "archetype": prof["visual_archetype"],
                "bg_motif": prof["bg_motif"],
                "card_radius": prof["card_radius"],
                "border_style": prof["border_style"],
                "motion_feel": prof["motion_feel"],
                "texture": prof["texture"],
                "pacing": item["pacing"],
            },
            "samples": prof["samples"],
        })

out_json = {
    "version": "2.0.0",
    "total_creators": len(portable_items),
    "long_form_count": sum(1 for x in portable_items if x["format"] == "long-form"),
    "short_form_count": sum(1 for x in portable_items if x["format"] == "short-form"),
    "single_video_rule": "Lock ONE engine (video-shotcraft OR Vintage Dossier PRO), ONE color palette, ONE typography system, and ONE visual archetype across 100% of a video. Never mix multiple palettes or fonts mid-video.",
    "creators": portable_items,
}

out_path = OUT_DIR / "catalog_public.json"
out_path.write_text(json.dumps(out_json, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"WROTE {out_path}: {len(portable_items)} creators ({out_json['long_form_count']} long + {out_json['short_form_count']} short), 0 private paths!")
