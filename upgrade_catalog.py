"""
Upgrade catalog_public.json to v3.0.0 with each creator's authentic signature animations
derived from their Style Reference animation blueprints, and emit js/catalog_data.js
for zero-CORS offline (file:///) + GitHub Pages loading.
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
CATALOG_PATH = BASE / "catalog_public.json"
cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

# Authentic unique per-creator animations (1-to-1 with each creator's styles/animations blueprint)
CREATOR_ANIMATIONS = {
    "3blue1brown-long": [
        {
            "id": "matrix_shear_grid_transform",
            "renderer": "matrix_shear_grid",
            "title": "Matrix Shear Grid Transform",
            "ref_clip": "matrix_shear_grid_transform.mp4",
            "duration_s": 6.0,
            "easing": "easeInOutCubic (Manim continuous morph)",
            "desc": "Warps a live cyan 2D coordinate lattice over a faint unwarped grid under linear shear matrix A while basis vectors i-hat (green) and j-hat (coral) span the live determinant area.",
            "params": {"eq": "A = [[1, 1.2], [0, 1]]", "det": "det(A) = 1.00", "label": "LINEAR TRANSFORMATION"}
        },
        {
            "id": "fourier_square_wave_epicycles",
            "renderer": "fourier_epicycles",
            "title": "Fourier Square-Wave Epicycles",
            "ref_clip": "fourier_square_wave_epicycles.mp4",
            "duration_s": 6.5,
            "easing": "Continuous harmonic phase rotation",
            "desc": "Concentric rotating harmonic circles (1f, 3f, 5f, 7f) sum tip-to-tail in real time to trace a sharp glowing square wave across the time axis.",
            "params": {"eq": "f(t) = Σ (4/nπ) sin(nωt)", "terms": 5, "label": "FOURIER SERIES"}
        },
        {
            "id": "riemann_integral_convergence",
            "renderer": "riemann_integral",
            "title": "Riemann Integral Convergence",
            "ref_clip": "riemann_integral_convergence.mp4",
            "duration_s": 5.5,
            "easing": "Smooth dx subdivision step",
            "desc": "Subdivides Riemann rectangles from n = 4 to n = 48 under a luminous curve as Δx shrinks toward zero and area converges to the exact integral.",
            "params": {"eq": "∫ f(x) dx = lim Σ f(xᵢ)Δx", "label": "CALCULUS CONVERGENCE"}
        },
        {
            "id": "bayes_theorem_area_proof",
            "renderer": "bayes_area_proof",
            "title": "Bayes Theorem Area Square Proof",
            "ref_clip": "bayes_theorem_area_square_proof.png",
            "duration_s": 5.0,
            "easing": "Smooth geometric area morph",
            "desc": "Proportional unit-square geometric conditioning proof showing prior P(H), likelihood P(E|H), and updated posterior ratio visually.",
            "params": {"eq": "P(H|E) = P(H)·P(E|H) / P(E)", "label": "GEOMETRIC PROBABILITY"}
        },
    ],
    "alex-hormozi-long": [
        {
            "id": "value_equation_live_build",
            "renderer": "value_equation",
            "title": "Value Equation Live Build",
            "ref_clip": "value_equation_live_build.mp4",
            "duration_s": 5.0,
            "easing": "120ms slam-in + punch scale",
            "desc": "Builds the Grand Slam Value Equation fraction live, driving Dream Outcome × Likelihood up while slashing Time Delay × Effort toward zero.",
            "params": {"num1": "DREAM OUTCOME", "num2": "PERCEIVED LIKELIHOOD", "den1": "TIME DELAY → 0", "den2": "EFFORT → 0", "result": "VALUE → ∞"}
        },
        {
            "id": "ltv_to_cac_profit_multiplier",
            "renderer": "ltv_cac_multiplier",
            "title": "LTV:CAC Profit Multiplier",
            "ref_clip": "ltv_to_cac_profit_multiplier.mp4",
            "duration_s": 4.5,
            "easing": "Fast-Out / Slow-In exponential bar surge",
            "desc": "Contrasts Acquisition Cost (CAC) against compounding Lifetime Value (LTV) as the leverage ratio slams from 3× to 14.2×.",
            "params": {"cac": "$420", "ltv": "$5,964", "ratio": "14.2×", "label": "UNIT ECONOMICS LEVERAGE"}
        },
        {
            "id": "yellow_legal_pad_checklist_slam",
            "renderer": "legal_pad_checklist",
            "title": "Yellow Legal Pad Checklist Slam",
            "ref_clip": "yellow_legal_pad_checklist_slam.mp4",
            "duration_s": 4.5,
            "easing": "Staggered pen-stroke slam (140ms beats)",
            "desc": "Ruled canary-yellow legal pad with bold marker checks slamming down each Grand Slam offer pillar in rapid sequence.",
            "params": {"header": "GRAND SLAM OFFER RULES", "items": ["Guarantee Risk Reversal", "Zero-Friction Onboarding", "Asymmetric Bonus Stack", "Scarcity + Real Urgency"]}
        },
    ],
    "ali-abdaal-long": [
        {
            "id": "notion_checklist_card_pop",
            "renderer": "notion_checklist",
            "title": "Notion Checklist Card Pop",
            "ref_clip": "notion_checklist_card_pop.mp4",
            "duration_s": 4.5,
            "easing": "Gentle spring bounce (280ms calm settle)",
            "desc": "Warm Scandinavian cream Notion card popping softly into view as checkboxes tick off into pastel sage completion pills.",
            "params": {"header": "Deep Work Weekly Review", "items": ["90-min Focus Block (Done)", "Active Recall Session", "Energy Audit & Rest", "Ship 1 Meaningful Project"]}
        },
        {
            "id": "joy_leverage_matrix_sketch",
            "renderer": "joy_leverage_quadrant",
            "title": "Joy × Leverage Procreate Sketch",
            "ref_clip": "joy_leverage_matrix_sketch.mp4",
            "duration_s": 5.5,
            "easing": "Organic Apple Pencil stroke draw",
            "desc": "Hand-drawn iPad 2×2 quadrant sketching Joy vs Leverage axes in real time, then circling the high-joy high-leverage sweet spot.",
            "params": {"x": "HIGH LEVERAGE →", "y": "↑ HIGH JOY", "zone": "FEEL-GOOD SWEET SPOT"}
        },
        {
            "id": "book_quote_pastel_highlighter",
            "renderer": "book_pastel_highlight",
            "title": "Book Quote Pastel Highlighter",
            "ref_clip": "book_quote_pastel_highlighter.mp4",
            "duration_s": 4.8,
            "easing": "Smooth chisel-tip marker sweep",
            "desc": "Cream book page opening calmly as a pastel yellow under-ink marker highlights the pivotal psychology sentence with author citation.",
            "params": {"book": "FEEL-GOOD PRODUCTIVITY · CH. 03", "pre": "Success doesn't lead to feeling good —", "hl": "feeling good leads to sustainable success", "post": "across every creative system."}
        },
    ],
    "cleo-abram-long": [
        {
            "id": "huge_if_true_asterisk_thesis",
            "renderer": "asterisk_thesis",
            "title": "Huge If True Asterisk Thesis",
            "ref_clip": "huge_if_true_asterisk_thesis.mp4",
            "duration_s": 4.5,
            "easing": "Snappy radial spin + geometric expand",
            "desc": "Cleo's signature 8-point cobalt/lime asterisk spins and unfolds into a luminous techno-optimist thesis headline over a deep space grid.",
            "params": {"kicker": "HUGE IF TRUE", "title": "CLEAN ABUNDANT ENERGY", "sub": "Why the engineering curve just went vertical"}
        },
        {
            "id": "exponential_cost_collapse_curve",
            "renderer": "wrights_cost_plunge",
            "title": "Exponential Cost Collapse Curve",
            "ref_clip": "exponential_cost_collapse_curve.mp4",
            "duration_s": 5.0,
            "easing": "Smooth logarithmic curve draw",
            "desc": "Plots Wright's Law exponential cost collapse (-99.4% per decade) with glowing milestone nodes lighting up along the plunge.",
            "params": {"title": "COST COLLAPSE (WRIGHT'S LAW)", "start": "$100M (2001)", "end": "$200 (2026)", "drop": "-99.9%"}
        },
        {
            "id": "fusion_q_factor_breakthrough_bars",
            "renderer": "fusion_q_ignition",
            "title": "Fusion Q-Factor Breakthrough Bars",
            "ref_clip": "fusion_q_factor_breakthrough_bars.mp4",
            "duration_s": 5.0,
            "easing": "Spring surge crossing Q=1 threshold",
            "desc": "Multi-era fusion energy gain columns rising toward the glowing Q = 1.0 Ignition threshold line and bursting past net energy gain.",
            "params": {"title": "FUSION IGNITION GAIN (Q-FACTOR)", "threshold": "Q = 1.0 IGNITION", "bars": [["1997 JET", 0.67], ["2021 NIF", 0.72], ["2022 NIF", 1.54], ["2025 TARGET", 2.40]]}
        },
    ],
    "dhruv-rathee-long": [
        {
            "id": "investigative_chapter_banner_wipe",
            "renderer": "chapter_banner_wipe",
            "title": "Investigative Chapter Banner Wipe",
            "ref_clip": "investigative_chapter_banner_wipe.mp4",
            "duration_s": 4.2,
            "easing": "Fast-Out / Slow-In broadcast wipe",
            "desc": "Signature gold-trimmed deep-navy investigative chapter card wiping smoothly open with sweeping rule and numbered act stamp.",
            "params": {"chapter": "CHAPTER 02", "title": "THE REALITY", "sub": "What the official electoral audit actually recorded"}
        },
        {
            "id": "gazette_audit_red_circle_reveal",
            "renderer": "gazette_red_circle",
            "title": "Gazette Audit Red-Circle Reveal",
            "ref_clip": "gazette_audit_red_circle_reveal.mp4",
            "duration_s": 5.0,
            "easing": "Chisel highlight + organic hand-drawn red oval",
            "desc": "Official Gazette clause sweeps with investigative gold highlight before a hand-drawn crimson felt-marker circle locks onto the discrepancy.",
            "params": {"doc": "GAZETTE OF INDIA · CLAUSE 14(B)", "pre": "Software flagged", "hl": "91,00,000 voter entries", "post": "without individual ground hearings.", "source": "Official Audit Report · 2026"}
        },
        {
            "id": "claim_vs_fact_bar_comparison",
            "renderer": "claim_vs_fact_bars",
            "title": "Claim vs Audited Fact Comparison",
            "ref_clip": "claim_vs_fact_bar_comparison.mp4",
            "duration_s": 4.8,
            "easing": "Dual-channel stagger + variance bracket",
            "desc": "Contrasts official headline claims against audited ground reality with animated disparity bracket and clean source citation pill.",
            "params": {"title": "OFFICIAL CLAIM VS AUDITED REALITY", "aLabel": "Official Claimed Compliance", "aVal": 94, "bLabel": "Verified Ground Audit", "bVal": 28, "source": "Parliamentary Standing Committee"}
        },
        {
            "id": "budget_comparison_tower_reveal",
            "renderer": "budget_capex_towers",
            "title": "Multi-Year Budget Tower Reveal",
            "ref_clip": "budget_comparison_tower_reveal.mp4",
            "duration_s": 5.0,
            "easing": "Staggered vertical tower rise",
            "desc": "Multi-year expenditure towers rising sequentially in investigative gold and slate navy with an animated crimson surge callout badge.",
            "params": {"title": "PUBLIC EXPENDITURE AUDIT (₹ CRORE)", "badge": "+312% SURGE", "years": [["2020", 28], ["2022", 46], ["2024", 71], ["2026", 94]]}
        },
    ],
    "gawx-art-long": [
        {
            "id": "kodak_16mm_gate_chapter_slam",
            "renderer": "kodak_16mm_gate",
            "title": "Kodak 16mm Film Gate Slam",
            "ref_clip": "kodak_16mm_gate_chapter_slam.mp4",
            "duration_s": 4.2,
            "easing": "12fps choppy analog film-gate jitter",
            "desc": "Authentic 16mm Kodak film sprocket frame with warm halation coral edge glow, subtle organic frame-weave, and chunky hand-lettered chapter slam.",
            "params": {"code": "KODAK 250D · 16MM", "title": "CREATE ANYWAY.", "sub": "Scene 01 · Breaking creative block"}
        },
        {
            "id": "four_panel_jazz_beat_split",
            "renderer": "jazz_four_panel",
            "title": "Four-Panel Jazz Beat Split",
            "ref_clip": "four_panel_jazz_beat_split.mp4",
            "duration_s": 4.5,
            "easing": "Syncopated 4-beat snap-in cadence",
            "desc": "Four retro sketchbook quadrants popping in on a syncopated jazz rhythm with hand-drawn doodle strokes and analog color washes.",
            "params": {"panels": ["01 SKETCH", "02 INK", "03 COLOR", "04 FILM"]}
        },
        {
            "id": "marker_swatch_palette_pop",
            "renderer": "marker_swatch_pop",
            "title": "Marker Swatch Palette Pop",
            "ref_clip": "marker_swatch_palette_pop.mp4",
            "duration_s": 4.5,
            "easing": "Spring fan-out + alcohol marker stroke",
            "desc": "Copic/alcohol marker color cards fanning across warm sketchbook paper as chunky ink swatches paint live brush strokes.",
            "params": {"title": "STUDIO PALETTE SWATCHES", "names": ["HALATION CORAL", "MUSTARD OCHRE", "CADET TEAL", "MARKER YELLOW"]}
        },
    ],
    "iman-gadzhi-long": [
        {
            "id": "stripe_revenue_odometer_card",
            "renderer": "revenue_odometer",
            "title": "Stripe Revenue Odometer Card",
            "ref_clip": "stripe_revenue_odometer_card.mp4",
            "duration_s": 4.8,
            "easing": "Silky cubic ease-out rolling digits",
            "desc": "Obsidian frosted-glass executive telemetry card rolling smoothly up to $1,420,850 with champagne-gold specular rim sweep.",
            "params": {"kicker": "NET AGENCY REVENUE · Q4", "target": 1420850, "prefix": "$", "delta": "+78.4% NET MARGIN"}
        },
        {
            "id": "global_hub_route_trajectory",
            "renderer": "global_hub_arcs",
            "title": "Global Hub Route Trajectory",
            "ref_clip": "global_hub_route_trajectory.mp4",
            "duration_s": 5.2,
            "easing": "Measured luxury Bezier flight arc",
            "desc": "Minimalist obsidian global map tracing illuminated champagne-gold curved arcs linking London, Zurich, and Dubai financial hubs.",
            "params": {"hubs": ["LONDON", "ZURICH", "DUBAI", "SINGAPORE"], "label": "ASYMMETRIC CAPITAL CORRIDORS"}
        },
        {
            "id": "editorial_gold_quote_reveal",
            "renderer": "gold_quote_stone",
            "title": "Editorial Brushed-Gold Quote Reveal",
            "ref_clip": "editorial_gold_quote_reveal.mp4",
            "duration_s": 4.5,
            "easing": "Slow luxury editorial fade + gold line sweep",
            "desc": "Dark-academia serif thesis card emerging over obsidian stone as a brushed champagne-gold hairline illuminates beneath the quote.",
            "params": {"act": "ACT II · LEVERAGE", "quote": "High-status systems compound silently while noise competes for attention."}
        },
    ],
    "johnny-harris-long": [
        {
            "id": "crimson_border_corridor_draw",
            "renderer": "crimson_border_map",
            "title": "Crimson Border Corridor Draw",
            "ref_clip": "crimson_border_corridor_draw.mp4",
            "duration_s": 5.5,
            "easing": "Tactile hand-drawn marker trace + compass spin",
            "desc": "Topographic relief map with animated hand-drawn crimson marker tracing a disputed geopolitical border and dotted maritime corridor.",
            "params": {"region": "STRAIT OF HORMUZ · 33 KM", "nodes": ["PORTS", "TRANSIT CHOKEPOINT", "GLOBAL OIL 21%"]}
        },
        {
            "id": "broadsheet_yellow_marker_sweep",
            "renderer": "broadsheet_marker",
            "title": "Broadsheet Yellow Marker Sweep",
            "ref_clip": "broadsheet_yellow_marker_sweep.mp4",
            "duration_s": 4.8,
            "easing": "Paper slide-in + chisel highlighter sweep",
            "desc": "Angled archival newspaper clipping sliding onto an investigative desk while chisel-tip yellow highlighter sweeps key historical phrases.",
            "params": {"paper": "THE ARCHIVE CHRONICLE · 1916", "pre": "With a single straight ruler line, diplomats", "hl": "divided forty million people overnight", "post": "ignoring terrain and history.", "stamp": "DECLASSIFIED"}
        },
        {
            "id": "detective_red_string_timeline",
            "renderer": "red_string_timeline",
            "title": "Detective Red-String Timeline",
            "ref_clip": "detective_red_string_timeline.mp4",
            "duration_s": 5.5,
            "easing": "Pin drop + taut red yarn connection",
            "desc": "Overhead archival board dropping numbered year pins (1916 → 1947 → 1979 → 2026) and pulling taut crimson string across each treaty turning point.",
            "params": {"events": [["1916", "Secret Partition"], ["1947", "Border Redrawn"], ["1979", "Chokepoint Crisis"], ["2026", "Trade Flashpoint"]]}
        },
        {
            "id": "chokepoint_strait_zoom_callout",
            "renderer": "chokepoint_zoom",
            "title": "Chokepoint Strait Zoom Callout",
            "ref_clip": "chokepoint_strait_zoom_callout.mp4",
            "duration_s": 5.0,
            "easing": "Smooth optical loupe zoom + pulsing reticle",
            "desc": "Magnifying radar reticle zooming into a strategic maritime bottleneck with live coordinate readout and global supply percentage.",
            "params": {"coord": "26.5667° N · 56.2500° E", "metric": "21% GLOBAL OIL", "title": "STRATEGIC CHOKEPOINT"}
        },
    ],
    "kurzgesagt-long": [
        {
            "id": "cosmic_chapter_orbital_title",
            "renderer": "orbital_cosmos_title",
            "title": "Cosmic Chapter Orbital Title",
            "ref_clip": "cosmic_chapter_orbital_title.mp4",
            "duration_s": 6.0,
            "easing": "Buoyant harmonic orbital revolution",
            "desc": "Flat-vector cosmic solar system revolving around a luminous central star with rounded orbits, glowing planetoids, and bold geometric title.",
            "params": {"title": "THE DYSON SWARM", "sub": "Harvesting 100% of a Star's Output"}
        },
        {
            "id": "kardashev_energy_scale_bars",
            "renderer": "kardashev_monoliths",
            "title": "Kardashev Energy Scale Bars",
            "ref_clip": "kardashev_energy_scale_bars.mp4",
            "duration_s": 5.2,
            "easing": "Playful buoyant spring rise with outer glow",
            "desc": "Rounded flat-vector energy monoliths rising smoothly across logarithmic orders of magnitude (Type 0.73 → Type I → Type II → Type III).",
            "params": {"title": "KARDASHEV CIVILIZATION SCALE", "bars": [["TYPE 0.7", 18, "10¹³ W"], ["TYPE I", 44, "10¹⁶ W"], ["TYPE II", 74, "10²⁶ W"], ["TYPE III", 96, "10³⁶ W"]]}
        },
        {
            "id": "neutron_star_core_layers",
            "renderer": "neutron_star_layers",
            "title": "Neutron Star Core Cutaway Layers",
            "ref_clip": "neutron_star_core_layers.mp4",
            "duration_s": 5.5,
            "easing": "Concentric radial peel-open",
            "desc": "Flat-vector stellar sphere peeling open into glowing concentric core layers: Iron Atmosphere → Nuclear Pasta → Superfluid Core → Quark Soup.",
            "params": {"layers": ["IRON CRUST", "NUCLEAR PASTA", "NEUTRON SUPERFLUID", "QUARK CORE"]}
        },
    ],
    "lemmino-long": [
        {
            "id": "museum_chapter_tracking_card",
            "renderer": "museum_tracking_card",
            "title": "Museum Tracked Chapter Placard",
            "ref_clip": "museum_chapter_tracking_card.mp4",
            "duration_s": 5.5,
            "easing": "Hypnotic 6s ultra-slow museum letter-spacing drift",
            "desc": "Cold museum-grade obsidian void with wide-tracked archival silver serif typography slowly drifting wider beside a muted crimson numeral.",
            "params": {"num": "III", "title": "THE VANISHING", "sub": "01:21 UTC · SOUTH CHINA SEA"}
        },
        {
            "id": "radar_contact_vanish_trace",
            "renderer": "radar_vanish_trace",
            "title": "ATC Radar Contact Vanish Trace",
            "ref_clip": "radar_contact_vanish_trace.mp4",
            "duration_s": 6.0,
            "easing": "Rotating sweep beam + decaying phosphor blip",
            "desc": "Clinical ATC radar scope sweeping across coordinate graticules as an aircraft blip crosses IGARI waypoint, turns crimson, and vanishes.",
            "params": {"callsign": "MH370 · FL350", "status": "SIGNAL LOST · 01:21 UTC", "waypoint": "IGARI"}
        },
        {
            "id": "archival_logbook_callout",
            "renderer": "microfiche_logbook",
            "title": "Declassified ARTCC Logbook Scan",
            "ref_clip": "archival_logbook_callout.mp4",
            "duration_s": 5.5,
            "easing": "Cold linear microfiche beam scan",
            "desc": "Declassified air-traffic control transcript illuminated by a slow horizontal museum light-table scan locking onto the final logged line.",
            "params": {"header": "DECLASSIFIED ARTCC TRANSCRIPT · EXHIBIT A", "rows": [["01:07 UTC", "ACARS FINAL HANDSHAKE", "NOMINAL"], ["01:19 UTC", "GOOD NIGHT MALAYSIAN 370", "LOGGED"], ["01:21 UTC", "TRANSPONDER TERMINATED", "ANOMALY"], ["01:22 UTC", "PRIMARY RADAR TURN WEST", "UNCONFIRMED"]]}
        },
    ],
    "magnatesmedia-long": [
        {
            "id": "noir_dynasty_chapter_card",
            "renderer": "noir_dynasty_card",
            "title": "Noir Dynasty Chapter Card",
            "ref_clip": "noir_dynasty_chapter_card.mp4",
            "duration_s": 4.5,
            "easing": "3D Z-push + cinematic gold specular flare",
            "desc": "Crime-noir corporate dynasty act card emerging from shadow obsidian with gleaming empire-gold metallic sweep and theatrical vignette.",
            "params": {"act": "ACT III · THE FALL", "title": "HOUSE OF CARDS", "sub": "How a $47 Billion Empire Collapsed in 72 Hours"}
        },
        {
            "id": "empire_surge_and_collapse",
            "renderer": "empire_surge_crash",
            "title": "Empire Surge & -96.4% Collapse",
            "ref_clip": "empire_surge_and_collapse.mp4",
            "duration_s": 5.2,
            "easing": "Exponential climb → violent cliff drop",
            "desc": "Empire-gold valuation line rockets skyward to peak $47B before snapping into a violent blood-red crash cliff (-96.4% wipeout).",
            "params": {"peak": "$47.0B PEAK", "crash": "-96.4% WIPEOUT", "title": "CORPORATE VALUATION COLLAPSE"}
        },
        {
            "id": "subpoenaed_ledger_expose",
            "renderer": "subpoena_ledger",
            "title": "Subpoenaed Corporate Ledger Expose",
            "ref_clip": "subpoenaed_ledger_expose.mp4",
            "duration_s": 4.8,
            "easing": "Noir spotlight sweep + heavy stamp impact",
            "desc": "Gilded balance-sheet ledger under a sweeping noir spotlight revealing concealed off-book debt before a blood-red SUBPOENAED seal slams down.",
            "params": {"title": "OFF-BALANCE-SHEET AUDIT", "rows": [["REPORTED CASH", "$4.2B"], ["HIDDEN DEBT", "-$11.8B"], ["NET SOLVENCY", "INSOLVENT"]], "stamp": "SUBPOENAED"}
        },
    ],
    "matt-d-avella-long": [
        {
            "id": "swiss_alabaster_chapter_reveal",
            "renderer": "swiss_alabaster",
            "title": "Swiss Alabaster Chapter Reveal",
            "ref_clip": "swiss_alabaster_chapter_reveal.mp4",
            "duration_s": 4.8,
            "easing": "Unrushed Swiss editorial ease (650ms)",
            "desc": "Warm minimalist alabaster placard with generous negative space, crisp 1px horizontal rule draw, and calm architectural typography.",
            "params": {"num": "01", "title": "Less, but better.", "sub": "A 30-day experiment in intentional living"}
        },
        {
            "id": "thirty_day_habit_check_cascade",
            "renderer": "thirty_day_grid",
            "title": "30-Day Habit Check Cascade",
            "ref_clip": "thirty_day_habit_check_cascade.mp4",
            "duration_s": 5.5,
            "easing": "Calm rhythmic diagonal cascade",
            "desc": "Minimalist 30-day habit tracker grid calmly checking off Day 1 through Day 30 with warm sage & burnt-sienna momentum indicators.",
            "params": {"title": "30-DAY HABIT EXPERIMENT", "sub": "Zero missed days · 28 minutes / morning"}
        },
        {
            "id": "noise_to_clarity_minimal_curve",
            "renderer": "noise_to_clarity",
            "title": "Noise-to-Clarity Minimal Curve",
            "ref_clip": "noise_to_clarity_minimal_curve.mp4",
            "duration_s": 5.2,
            "easing": "Continuous harmonic damping",
            "desc": "Chaotic high-frequency mental-clutter oscillations visibly dampen and dissolve into a single tranquil, minimalist sine wave.",
            "params": {"left": "DISTRACTION NOISE", "right": "ESSENTIAL CLARITY"}
        },
    ],
    "mrwhosetheboss-long": [
        {
            "id": "bento_spec_grid_pop",
            "renderer": "bento_spec_pop",
            "title": "Flagship Bento Spec Grid Pop",
            "ref_clip": "bento_spec_grid_pop.mp4",
            "duration_s": 4.5,
            "easing": "Spring-loaded Apple/tech Bento pop",
            "desc": "Electric-blue modular Bento hardware cards snapping cleanly into a unified 6-tile spec dashboard with glass specular shimmer.",
            "params": {"tiles": [["3nm", "SILICON"], ["5,500", "mAh CELL"], ["120Hz", "LTPO OLED"], ["200MP", "PERISCOPE"], ["120W", "CHARGE"], ["IP69", "ARMOR"]]}
        },
        {
            "id": "battery_drain_shootout_race",
            "renderer": "battery_drain_race",
            "title": "5-Flagship Battery Shootout Race",
            "ref_clip": "battery_drain_shootout_race.mp4",
            "duration_s": 5.2,
            "easing": "Live animated leaderboard race",
            "desc": "Five flagship smartphones racing horizontally in a live battery endurance shootout with ticking timestamps and mint-green winner crown.",
            "params": {"title": "ULTIMATE BATTERY DRAIN TEST", "phones": [["Flagship Ultra", 96, "11h 42m"], ["Pro Max", 84, "10h 18m"], ["Pixel Pro", 72, "8h 55m"], ["Fold Z", 61, "7h 34m"]]}
        },
        {
            "id": "kinetic_verdict_score_slam",
            "renderer": "verdict_ring_slam",
            "title": "Kinetic Verdict Score Ring Slam",
            "ref_clip": "kinetic_verdict_score_slam.mp4",
            "duration_s": 4.2,
            "easing": "Radial sweep + punch-yellow verdict slam",
            "desc": "Neon electric-blue circular rating ring filling smoothly to 9.4 / 10 before a high-energy punch-yellow verdict stamp locks in.",
            "params": {"score": "9.4", "outOf": "/ 10", "verdict": "FLAGSHIP KING", "sub": "Best battery & thermal headroom tested"}
        },
    ],
    "nerdwriter1-long": [
        {
            "id": "serif_chapter_placard_fade",
            "renderer": "roman_placard_fade",
            "title": "Literary Serif Chapter Placard",
            "ref_clip": "serif_chapter_placard_fade.mp4",
            "duration_s": 5.5,
            "easing": "Contemplative museum fade (900ms)",
            "desc": "Anamorphic letterbox matte-black frame presenting an ivory Roman numeral essay chapter placard with antique-gold filigree divider.",
            "params": {"roman": "II.", "title": "The Architecture of Silence", "sub": "How negative space directs the viewer's eye"}
        },
        {
            "id": "letterbox_golden_ratio_overlay",
            "renderer": "golden_ratio_letterbox",
            "title": "Letterbox Golden-Ratio Blocking",
            "ref_clip": "letterbox_golden_ratio_overlay.mp4",
            "duration_s": 6.0,
            "easing": "Smooth geometric compass curve draw",
            "desc": "2.39:1 cinema frame illuminating a luminous antique-gold Fibonacci golden spiral & triangular actor blocking lines over the scene.",
            "params": {"ratio": "2.39:1 ANAMORPHIC · φ = 1.618", "caption": "STAGING DEPTH & VISUAL WEIGHT"}
        },
        {
            "id": "dialogue_subtext_line_dissection",
            "renderer": "screenplay_subtext",
            "title": "Dialogue Subtext Line Dissection",
            "ref_clip": "dialogue_subtext_line_dissection.mp4",
            "duration_s": 5.5,
            "easing": "Line-by-line literary spotlight + margin bracket",
            "desc": "Courier screenplay excerpt highlighting surface dialogue in ivory while antique-gold margin annotations expose the emotional subtext.",
            "params": {"scene": "INT. DINING ROOM - NIGHT", "line": "“Everything is fine. Really.”", "note": "SUBTEXT: Defensive deflection — 4-beat pause reveals dread."}
        },
    ],
    "nitish-rajput-long": [
        {
            "id": "gazette_redaction_and_crimson_highlight",
            "renderer": "redaction_reveal",
            "title": "Gazette Redaction & Crimson Highlight",
            "ref_clip": "gazette_redaction_and_crimson_highlight.mp4",
            "duration_s": 5.2,
            "easing": "Black redaction peel + red-pen oval trace",
            "desc": "Official CAG/Court filing where black censorship redaction bars slide away to expose a highlighted clause circled in crimson ink.",
            "params": {"doc": "CAG FORENSIC AUDIT · EXHIBIT 07", "line1": "Discretionary approval cleared", "secret": "₹4,820 CRORE TRANSFER", "line2": "bypassing competitive tender bids."}
        },
        {
            "id": "forensic_timeline_evidence_chain",
            "renderer": "forensic_chain",
            "title": "Forensic Timeline Evidence Chain",
            "ref_clip": "forensic_timeline_evidence_chain.mp4",
            "duration_s": 5.5,
            "easing": "Measured chronological glide with wax-seal nodes",
            "desc": "Continuous forensic chronology connecting dated court filings and RTI disclosures along an illuminated archival timeline.",
            "params": {"nodes": [["2019", "RTI Filed"], ["2021", "Audit Flagged"], ["2023", "Shell Link Found"], ["2026", "Court Order"]]}
        },
        {
            "id": "red_yarn_dossier_link_reveal",
            "renderer": "red_yarn_board",
            "title": "Red-Yarn Dossier Link Board",
            "ref_clip": "red_yarn_dossier_link_reveal.mp4",
            "duration_s": 5.2,
            "easing": "Card pin drop + sequential red yarn pull",
            "desc": "Forensic dark charcoal evidence board pinning 4 entity dossiers and linking money trails via taut crimson yarn lines.",
            "params": {"cards": ["HOLDING CO.", "SHELL TRUST A", "OFFSHORE ROUTE", "CONTRACT BID"]}
        },
    ],
    "think-school-long": [
        {
            "id": "revenue_vs_burn_column_race",
            "renderer": "revenue_vs_burn",
            "title": "Revenue vs Cash-Burn Column Race",
            "ref_clip": "revenue_vs_burn_column_race.mp4",
            "duration_s": 5.0,
            "easing": "Dual-column financial race + crossover callout",
            "desc": "Paired strategy columns racing across FY22–FY25 comparing top-line Revenue in strategy gold against Cash Burn in alert crimson.",
            "params": {"title": "UNIT ECONOMICS: REVENUE VS BURN", "pairs": [["FY22", 24, 62], ["FY23", 46, 74], ["FY24", 72, 48], ["FY25", 92, 22]]}
        },
        {
            "id": "flywheel_moat_node_sequence",
            "renderer": "flywheel_moat",
            "title": "4-Pillar Business Moat Flywheel",
            "ref_clip": "flywheel_moat_node_sequence.mp4",
            "duration_s": 5.2,
            "easing": "Sequential circular momentum spin",
            "desc": "Animated circular business strategy flywheel lighting up each compounding moat node in sequence around a central market-share core.",
            "params": {"core": "MOAT", "nodes": ["Distribution Scale", "Lower Unit Cost", "Higher Margin", "R&D Reinvest"]}
        },
        {
            "id": "maritime_trade_corridor_vector",
            "renderer": "trade_corridor_map",
            "title": "IMEC Maritime Trade Corridor",
            "ref_clip": "maritime_trade_corridor_vector.mp4",
            "duration_s": 5.2,
            "easing": "Animated dashed logistics flow + port beacons",
            "desc": "Geopolitical supply-chain map illuminating Mumbai → UAE → Haifa → Europe trade corridors with animated gold freight pulse.",
            "params": {"ports": ["MUMBAI", "FUJAIRAH", "HAIFA", "PIRAEUS"], "title": "IMEC ECONOMIC CORRIDOR (-40% TRANSIT)"}
        },
    ],
    "veritasium-long": [
        {
            "id": "double_slit_chapter_card",
            "renderer": "double_slit_waves",
            "title": "Double-Slit Wave Interference",
            "ref_clip": "double_slit_chapter_card.mp4",
            "duration_s": 6.0,
            "easing": "Real-time dual-source wave superposition",
            "desc": "Live physics simulation of coherent cyan wavefronts passing through two slits and building glowing constructive interference fringes on the detector screen.",
            "params": {"title": "QUANTUM INTERFERENCE", "sub": "Why observation destroys the fringe pattern"}
        },
        {
            "id": "bayesian_posterior_sweep",
            "renderer": "bayesian_sweep",
            "title": "Bayesian Posterior Area Sweep",
            "ref_clip": "bayesian_posterior_sweep.mp4",
            "duration_s": 5.5,
            "easing": "Continuous probability partition slide",
            "desc": "Interactive base-rate paradox square animating true positives vs false positives so viewers immediately see why a 99% accurate test can yield 9% posterior probability.",
            "params": {"prior": "BASE RATE 1%", "posterior": "POSTERIOR 9.1%", "title": "THE BASE-RATE TRAP"}
        },
        {
            "id": "inclined_plane_vector_balance",
            "renderer": "inclined_vectors",
            "title": "Inclined Plane Vector Balance",
            "ref_clip": "inclined_plane_vector_balance.mp4",
            "duration_s": 5.5,
            "easing": "Dynamic angle sweep + force arrow decomposition",
            "desc": "Lab physics free-body diagram tilting an inclined plane while resolving gravity mg into live Normal (N), Parallel (mg sin θ), and Friction arrows.",
            "params": {"title": "FORCE VECTOR EQUILIBRIUM", "angle": "θ = 32°"}
        },
    ],
    "vox-long": [
        {
            "id": "torn_paper_chapter_collage",
            "renderer": "torn_paper_collage",
            "title": "Torn-Paper Halftone Collage",
            "ref_clip": "torn_paper_chapter_collage.mp4",
            "duration_s": 4.8,
            "easing": "Crisp 12fps stop-motion paper collage slide",
            "desc": "Mid-century halftone newsprint cutouts snapping together with masking tape strips and a bold canary-yellow #FFF200 zine headline strip.",
            "params": {"kicker": "VOX EXPLAINED", "title": "Why Cities Designed Out Walkability", "tag": "URBAN POLICY"}
        },
        {
            "id": "yellow_highlighter_gazette_sweep",
            "renderer": "canary_gazette",
            "title": "Yellow Highlighter Gazette Sweep",
            "ref_clip": "yellow_highlighter_gazette_sweep.mp4",
            "duration_s": 4.8,
            "easing": "Chisel-tip #FFF200 under-ink sweep",
            "desc": "Photocopier-grained zoning ordinance text where signature canary-yellow highlighter sweeps strictly behind crisp charcoal serif ink.",
            "params": {"doc": "MUNICIPAL ZONING ORDINANCE · 1956", "pre": "Single-family residential zones shall prohibit", "hl": "all multi-unit neighborhood housing", "post": "within 75% of residential land."}
        },
        {
            "id": "editorial_slope_chart_highlight",
            "renderer": "slope_chart_story",
            "title": "Editorial Multi-Line Slope Chart",
            "ref_clip": "editorial_slope_chart_highlight.mp4",
            "duration_s": 5.2,
            "easing": "Context lines dim → story line draws boldly",
            "desc": "Clean Vox empirical multi-line chart where background comparison cities fade to muted grey while the hero trend draws sharply in slate blue & crimson.",
            "params": {"title": "TRANSIT RIDERSHIP RECOVERY (2019–2026)", "hero": "TOKYO +14%", "alt": "US METRO -26%"}
        },
    ],
    "ali-abdaal-short": [
        {
            "id": "notion_focus_checklist_ticks",
            "renderer": "notion_checklist",
            "title": "Notion Daily Focus Ticks",
            "ref_clip": "notion_focus_checklist_ticks.mp4",
            "duration_s": 4.2,
            "easing": "Bouncy pastel tick cascade",
            "desc": "Vertical 9:16 cream Notion focus card checking off daily top-3 priorities with warm sage pills and calm pacing.",
            "params": {"header": "Today's Top 3", "items": ["Deep Work 9–11am", "Record 1 Short", "20-min Sunlight Walk"]}
        },
        {
            "id": "procreate_compounding_curve_draw",
            "renderer": "procreate_compound",
            "title": "1% Procreate Compounding Curve",
            "ref_clip": "procreate_compounding_curve_draw.mp4",
            "duration_s": 4.8,
            "easing": "Apple Pencil exponential sweep",
            "desc": "Hand-sketched vertical iPad chart drawing 1.01^365 = 37.78× exponential compounding vs flat linear effort with pastel yellow highlight glow.",
            "params": {"title": "1% BETTER EVERY DAY", "stat": "37.78×", "sub": "Small habits compound silently"}
        },
        {
            "id": "kindle_book_highlighter_sweep",
            "renderer": "book_pastel_highlight",
            "title": "Kindle Pastel Highlighter Sweep",
            "ref_clip": "kindle_book_highlighter_sweep.mp4",
            "duration_s": 4.5,
            "easing": "Warm yellow chisel marker sweep",
            "desc": "Vertical Kindle page sweeping pastel yellow across an evidence-based book quote with clean margin citation.",
            "params": {"book": "ATOMIC HABITS · JAMES CLEAR", "pre": "You do not rise to the level of your goals —", "hl": "you fall to the level of your systems.", "post": ""}
        },
    ],
    "ankur-warikoo-short": [
        {
            "id": "sip_corpus_table_reveal",
            "renderer": "sip_corpus_table",
            "title": "SIP Compounding Spreadsheet Table",
            "ref_clip": "sip_corpus_table_reveal.mp4",
            "duration_s": 5.0,
            "easing": "Row-by-row tabular rupee counter reveal",
            "desc": "Deep slate vertical spreadsheet card revealing Year 5, 10, 20, and 30 SIP corpus rows climbing dynamically in rupee compounding green.",
            "params": {"title": "₹10,000 / MONTH SIP @ 12%", "rows": [["Year 5", "₹6.0L", "₹8.2L"], ["Year 10", "₹12.0L", "₹23.2L"], ["Year 20", "₹24.0L", "₹99.9L"], ["Year 30", "₹36.0L", "₹3.53 Cr"]]}
        },
        {
            "id": "early_vs_late_investor_bars",
            "renderer": "age_investor_bars",
            "title": "Age 22 vs 32 Investor Towers",
            "ref_clip": "early_vs_late_investor_bars.mp4",
            "duration_s": 4.6,
            "easing": "Vertical twin tower race",
            "desc": "Side-by-side Age 22 vs Age 32 compounding towers racing upward to expose the ₹2.1 Cr cost of waiting 10 years.",
            "params": {"title": "THE 10-YEAR DELAY PENALTY", "a": ["START AT 32", 34, "₹1.38 Cr"], "b": ["START AT 22", 94, "₹3.53 Cr"]}
        },
        {
            "id": "financial_rules_checklist_pop",
            "renderer": "salary_503020_ring",
            "title": "50 / 30 / 20 Salary Allocator Ring",
            "ref_clip": "financial_rules_checklist_pop.mp4",
            "duration_s": 4.6,
            "easing": "Segmented donut sweep + checklist pop",
            "desc": "Animated vertical 50/30/20 salary allocation ring filling Needs, Wants, and SIP Investments with mentor checkmark takeaways.",
            "params": {"title": "FIRST SALARY RULE", "slices": [["50% Needs", 50], ["30% Wants", 30], ["20% Invest", 20]]}
        },
    ],
    "cleo-abram-short": [
        {
            "id": "solar_cost_trajectory_plunge",
            "renderer": "wrights_cost_plunge",
            "title": "Solar Cost Trajectory Plunge",
            "ref_clip": "solar_cost_trajectory_plunge.mp4",
            "duration_s": 4.6,
            "easing": "Exponential curve drop + lime spark",
            "desc": "Vertical 9:16 solar cost-per-watt collapse curve plunging 99.6% over four decades with electric cyber-lime milestone beacons.",
            "params": {"title": "SOLAR COST PER WATT", "start": "$105 / W", "end": "$0.22 / W", "drop": "-99.8%"}
        },
        {
            "id": "tokamak_energy_nodes_cutaway",
            "renderer": "tokamak_plasma",
            "title": "Tokamak Fusion Torus Cutaway",
            "ref_clip": "tokamak_energy_nodes_cutaway.mp4",
            "duration_s": 5.2,
            "easing": "Pulsing magnetic plasma torus + CAD nodes",
            "desc": "Glowing electric cobalt and solar-coral magnetic confinement torus spinning live plasma particles with labeled superconducting coil nodes.",
            "params": {"title": "TOKAMAK MAGNETIC TORUS", "temp": "150,000,000 °C", "nodes": ["SUPERCONDUCTING COILS", "PLASMA CORE", "LITHIUM BLANKET"]}
        },
        {
            "id": "genome_cost_pill_caption_callout",
            "renderer": "pill_caption_burst",
            "title": "Genome Cost Pill Caption Burst",
            "ref_clip": "genome_cost_pill_caption_callout.mp4",
            "duration_s": 4.2,
            "easing": "Pop-in kinetic cobalt & lime pills",
            "desc": "High-energy geometric pill callouts snapping in rhythmically to show human genome sequencing dropping from $100M to $200.",
            "params": {"pills": ["2001: $100,000,000", "2014: $1,000", "TODAY: $200"], "tag": "HUGE IF TRUE *"}
        },
    ],
    "codie-sanchez-short": [
        {
            "id": "laundromat_sde_cashflow_reveal",
            "renderer": "sde_pnl_ledger",
            "title": "Laundromat SDE Cashflow Ledger",
            "ref_clip": "laundromat_sde_cashflow_reveal.mp4",
            "duration_s": 4.8,
            "easing": "Line-item arithmetic reveal + emerald total",
            "desc": "Old-money forest-green P&L ledger calculating Gross Cashflow minus Rent & Utilities down to Net Seller Discretionary Earnings in mint emerald.",
            "params": {"title": "BORING BUSINESS P&L", "rows": [["Gross Monthly Revenue", "$38,400"], ["Rent + Utilities + Staff", "-$19,200"], ["SBA Debt Service", "-$6,800"]], "net": "$12,400 / MO NET"}
        },
        {
            "id": "sba_multiple_roi_meter",
            "renderer": "sba_roi_gauge",
            "title": "SBA Deal Multiple ROI Meter",
            "ref_clip": "sba_multiple_roi_meter.mp4",
            "duration_s": 4.6,
            "easing": "Damped brass speedometer sweep",
            "desc": "Antique brass-gold deal valuation meter sweeping into the 3.2× SDE sweet spot with live Cash-on-Cash ROI percentage readout.",
            "params": {"title": "DEAL VALUATION MULTIPLE", "val": "3.2× SDE", "roi": "42% CASH-ON-CASH ROI"}
        },
        {
            "id": "broadsheet_acquisition_highlight",
            "renderer": "broadsheet_marker",
            "title": "Broadsheet Acquisition Highlight",
            "ref_clip": "broadsheet_acquisition_highlight.mp4",
            "duration_s": 4.5,
            "easing": "Broadsheet slide + brass-gold marker sweep",
            "desc": "Wall-Street broadsheet proof clipping highlighting the Silver Tsunami small-business acquisition wave with a crisp verdict seal.",
            "params": {"paper": "CONTRARIAN DEAL GAZETTE", "pre": "Over 10,000 profitable main-street businesses", "hl": "change hands every single month", "post": "with seller financing.", "stamp": "CASHFLOW"}
        },
    ],
    "dhruv-rathee-short": [
        {
            "id": "top_hook_karaoke_caption_reveal",
            "renderer": "hook_karaoke_bar",
            "title": "Top Hook Investigative Caption Bar",
            "ref_clip": "top_hook_karaoke_caption_reveal.mp4",
            "duration_s": 4.2,
            "easing": "Word-by-word gold investigative highlight",
            "desc": "Vertical 9:16 top-safe investigative hook card illuminating pivotal factual words in gold and crimson over deep slate navy.",
            "params": {"kicker": "FACT CHECK · 60 SEC", "words": ["WHY", "91 LAKH", "VOTERS", "WERE", "FLAGGED", "AUTOMATICALLY"]}
        },
        {
            "id": "gazette_red_circle_highlight_sweep",
            "renderer": "gazette_red_circle",
            "title": "Vertical Gazette Red-Circle Audit",
            "ref_clip": "gazette_red_circle_highlight_sweep.mp4",
            "duration_s": 4.8,
            "easing": "Zoom + gold highlight + crimson circle draw",
            "desc": "Vertical official gazette excerpt sweeping investigative gold across the binding paragraph while a red pen circles the figure.",
            "params": {"doc": "OFFICIAL NOTIFICATION · SEC. 4", "pre": "Automated deletion applied to", "hl": "9.1 Million records", "post": "prior to verification.", "source": "Public Gazette · 2026"}
        },
        {
            "id": "geolayers_red_route_map_track",
            "renderer": "crimson_border_map",
            "title": "Geolayers Red Route Map Track",
            "ref_clip": "geolayers_red_route_map_track.mp4",
            "duration_s": 5.0,
            "easing": "Vertical terrain map route trace",
            "desc": "Vertical geopolitical map tracing an animated crimson corridor across disputed border terrain with pulsing milestone beacons.",
            "params": {"region": "CORRIDOR SECTOR · 420 KM", "nodes": ["BORDER CHECKPOINT", "TRANSIT HUB", "CAPITAL AUDIT"]}
        },
    ],
    "doctor-mike-short": [
        {
            "id": "myth_busted_rubber_stamp",
            "renderer": "myth_busted_stamp",
            "title": "Myth Busted Clinical Rubber Stamp",
            "ref_clip": "myth_busted_rubber_stamp.mp4",
            "duration_s": 4.0,
            "easing": "High-impact stamp slam + micro camera shake",
            "desc": "Sterile clinical chart card quoting a viral health claim right before a heavy crimson MYTH BUSTED rubber stamp slams onto the page.",
            "params": {"claim": "VIRAL CLAIM: “Hold your breath for 60s to stop a panic attack”", "stamp": "MYTH BUSTED", "colorRole": "alert"}
        },
        {
            "id": "fact_verified_clinical_stamp",
            "renderer": "fact_verified_stamp",
            "title": "Fact Verified Emerald Stamp",
            "ref_clip": "fact_verified_clinical_stamp.mp4",
            "duration_s": 4.0,
            "easing": "Crisp emerald lock-in + clinical pulse",
            "desc": "Evidence-based clinical guidance card verified live with a vibrant emerald FACT CHECKED stamp and peer-reviewed tag.",
            "params": {"claim": "CLINICAL PROTOCOL: Physiological sigh (2 quick inhales + long slow exhale)", "stamp": "FACT VERIFIED", "colorRole": "secondary"}
        },
        {
            "id": "emergency_bpm_vitals_alert",
            "renderer": "ecg_vitals_monitor",
            "title": "Emergency BPM ECG Vitals Alert",
            "ref_clip": "emergency_bpm_vitals_alert.mp4",
            "duration_s": 4.8,
            "easing": "Real-time scrolling P-QRS-T cardiac waveform",
            "desc": "Live dark ICU ECG monitor tracing a glowing cardiac QRS spike waveform with pulsing BPM counter and triage alert banner.",
            "params": {"bpm": 118, "spo2": "99%", "banner": "CLINICAL TRIAGE MONITOR"}
        },
    ],
    "jeff-nippard-short": [
        {
            "id": "exercise_tier_list_snap",
            "renderer": "tier_list_snap",
            "title": "Hypertrophy S-to-F Tier List Snap",
            "ref_clip": "exercise_tier_list_snap.mp4",
            "duration_s": 5.0,
            "easing": "Crisp horizontal card snap into S/A/B/F rows",
            "desc": "Dark-gym hypertrophy tier list snapping exercises directly into S-Tier Gold, A-Tier Cyan, B-Tier Slate, and F-Tier Crimson.",
            "params": {"rows": [["S", "Incline Cable Fly"], ["A", "Dumbbell Press"], ["B", "Machine Dip"], ["F", "Plate Squeeze"]]}
        },
        {
            "id": "emg_muscle_bar_comparison",
            "renderer": "emg_activation_bars",
            "title": "EMG Muscle Activation Comparison",
            "ref_clip": "emg_muscle_bar_comparison.mp4",
            "duration_s": 4.6,
            "easing": "Staggered tension bar rise",
            "desc": "Compares stretch-mediated hypertrophy EMG activation across movements with electric cyan peak-tension bars and p-value readout.",
            "params": {"title": "MEAN EMG ACTIVATION (% MVIC)", "bars": [["Lengthened Partial", 94], ["Full ROM", 78], ["Shortened Partial", 46]]}
        },
        {
            "id": "pubmed_study_highlighter_wipe",
            "renderer": "pubmed_wipe",
            "title": "PubMed Study Highlighter Wipe",
            "ref_clip": "pubmed_study_highlighter_wipe.mp4",
            "duration_s": 4.6,
            "easing": "Academic paper slide + cyan data highlight",
            "desc": "Peer-reviewed PubMed abstract card illuminating sample size, hypertrophy percentage, and statistical significance cleanly.",
            "params": {"journal": "PUBMED · SCHOENFELD ET AL.", "pre": "Trained lifters showed", "hl": "+34% greater muscle growth (p < 0.01)", "post": "at long muscle lengths."}
        },
    ],
    "johnny-harris-short": [
        {
            "id": "strait_border_trajectory_draw",
            "renderer": "crimson_border_map",
            "title": "Strait Border Trajectory Draw",
            "ref_clip": "strait_border_trajectory_draw.mp4",
            "duration_s": 5.0,
            "easing": "Vertical tactile crimson map trace",
            "desc": "Vertical shaded-relief geopolitical map tracing a hand-drawn crimson border & maritime shipping vector with compass telemetry.",
            "params": {"region": "BAB EL-MANDEB · 26 KM", "nodes": ["RED SEA", "CHOKEPOINT", "SUEZ ROUTE"]}
        },
        {
            "id": "archival_gazette_highlighter_wipe",
            "renderer": "broadsheet_marker",
            "title": "Archival Gazette Highlighter Wipe",
            "ref_clip": "archival_gazette_highlighter_wipe.mp4",
            "duration_s": 4.6,
            "easing": "Chisel-tip archival yellow sweep",
            "desc": "Vertical aged newsprint clipping sliding into frame while #FFE169 marker highlights the historical partition sentence.",
            "params": {"paper": "FOREIGN OFFICE CABLE · 1947", "pre": "The boundary commission had just", "hl": "five weeks to draw a continent's border", "post": "without visiting the towns.", "stamp": "ARCHIVE"}
        },
        {
            "id": "declassified_cable_stamp_reveal",
            "renderer": "foia_cable_stamp",
            "title": "Declassified FOIA Cable Stamp",
            "ref_clip": "declassified_cable_stamp_reveal.mp4",
            "duration_s": 4.6,
            "easing": "Typewriter line reveal + crimson FOIA stamp",
            "desc": "Typewritten diplomatic cable typing out line-by-line on aged parchment before a crimson DECLASSIFIED stamp slams cleanly.",
            "params": {"header": "CONFIDENTIAL CABLE · FOIA #4419", "lines": ["TO: EMBASSY STATION", "RE: MARITIME CORRIDOR ACCESS", "STATUS: STRATEGIC LEVERAGE CONFIRMED"], "stamp": "DECLASSIFIED"}
        },
    ],
    "labour-law-advisor-short": [
        {
            "id": "ctc_vs_inhand_rupee_counter",
            "renderer": "ctc_waterfall",
            "title": "CTC vs In-Hand Rupee Waterfall",
            "ref_clip": "ctc_vs_inhand_rupee_counter.mp4",
            "duration_s": 5.0,
            "easing": "Step-down salary deduction waterfall + counter",
            "desc": "Vertical Indian salary breakdown stepping down from ₹18.0L CTC through Employer PF, Gratuity, and Tax down to actual In-Hand pay.",
            "params": {"title": "₹18L CTC → ACTUAL IN-HAND", "steps": [["Gross CTC", "₹18.0L", 100], ["EPF + Gratuity", "-₹2.1L", 82], ["Income Tax", "-₹2.7L", 64], ["Net In-Hand", "₹13.2L", 64]]}
        },
        {
            "id": "hidden_charge_alert_slide",
            "renderer": "sms_charge_alert",
            "title": "Hidden Bank Charge SMS Alert",
            "ref_clip": "hidden_charge_alert_slide.mp4",
            "duration_s": 4.4,
            "easing": "iOS/Android notification drop + crimson alert pulse",
            "desc": "Realistic mobile banking SMS debit alert sliding down over deep authority navy with an urgent HIDDEN CHARGE callout badge.",
            "params": {"sender": "BANK ALERT · JUST NOW", "msg": "INR 590.00 debited for SMS & Non-Maintenance Penalty.", "badge": "ILLEGAL UNDER RBI RULE"}
        },
        {
            "id": "gazette_clause_stamp_reveal",
            "renderer": "gazette_clause_stamp",
            "title": "RBI Circular Clause Stamp",
            "ref_clip": "gazette_clause_stamp_reveal.mp4",
            "duration_s": 4.6,
            "easing": "Yellow highlight sweep + emerald refund seal",
            "desc": "Official RBI / EPFO circular highlighting the consumer-protection clause in alert yellow before an emerald REFUND ELIGIBLE stamp locks in.",
            "params": {"doc": "RBI CIRCULAR · CONSUMER RIGHTS", "pre": "Banks cannot levy penalty fees that push an account into", "hl": "negative balance under any rule", "post": "— full reversal within 30 days.", "stamp": "CLAIM REFUND"}
        },
    ],
    "mark-rober-short": [
        {
            "id": "ballistic_reticle_arc_tracker",
            "renderer": "ballistic_arc_hud",
            "title": "Ballistic Reticle Arc Tracker",
            "ref_clip": "ballistic_reticle_arc_tracker.mp4",
            "duration_s": 5.0,
            "easing": "Real-time parabolic physics trajectory",
            "desc": "CrunchLabs orange-and-cyan parabolic projectile launch arc with an active tracking reticle locking onto velocity & apex coordinates live.",
            "params": {"title": "BALLISTIC TRAJECTORY LOCK", "vel": "142 MPH", "apex": "48.2 FT"}
        },
        {
            "id": "cad_blueprint_dimension_callout",
            "renderer": "cad_dimension_draw",
            "title": "CAD Blueprint Dimension Callout",
            "ref_clip": "cad_blueprint_dimension_callout.mp4",
            "duration_s": 5.0,
            "easing": "Technical blueprint wireframe stroke draw",
            "desc": "Workshop CAD blueprint drawing an anodized pneumatic valve cross-section with live dimension arrows (18.4 mm, 420 PSI).",
            "params": {"title": "CAD SUBSYSTEM REV 4.2", "dims": ["Ø 18.4 MM", "420 PSI TANK", "0.008s TRIGGER"]}
        },
        {
            "id": "phantom_slowmo_velocity_hud",
            "renderer": "phantom_slowmo_hud",
            "title": "Phantom 10,000 FPS Velocity HUD",
            "ref_clip": "phantom_slowmo_velocity_hud.mp4",
            "duration_s": 4.6,
            "easing": "Ultra-slow-motion microsecond telemetry tick",
            "desc": "High-speed Phantom Flex camera HUD displaying live microsecond timecode, 10,000 FPS badge, and hazard-lime impact G-force gauge.",
            "params": {"fps": "10,000 FPS", "gforce": "84.6 G", "title": "PHANTOM SLOW-MO TELEMETRY"}
        },
    ],
    "mrbeast-short": [
        {
            "id": "live_jackpot_prize_counter",
            "renderer": "jackpot_led_counter",
            "title": "Live $500K Jackpot Prize Counter",
            "ref_clip": "live_jackpot_prize_counter.mp4",
            "duration_s": 4.4,
            "easing": "Explosive LED slot odometer + starburst",
            "desc": "High-spectacle arena LED jackpot odometer skyrocketing to $500,000 with electric cyan border pulse and starburst confetti pops.",
            "params": {"target": 500000, "title": "GRAND PRIZE POOL", "sub": "LAST ONE STANDING WINS IT ALL!"}
        },
        {
            "id": "elimination_red_x_slam",
            "renderer": "elimination_100_grid",
            "title": "100-Player Red-X Elimination Grid",
            "ref_clip": "elimination_red_x_slam.mp4",
            "duration_s": 4.8,
            "easing": "Rapid escalating red-X eliminations",
            "desc": "10×10 arena player grid rapidly slamming glowing crimson ✕ marks across eliminated contestants until only 1 golden winner tile remains.",
            "params": {"title": "100 CONTESTANTS ENTER", "left": "1 WINNER LEFT"}
        },
        {
            "id": "hyper_yellow_caption_burst",
            "renderer": "hyper_caption_burst",
            "title": "Hyper Yellow Scale-Bounce Burst",
            "ref_clip": "hyper_yellow_caption_burst.mp4",
            "duration_s": 3.8,
            "easing": "0% → 116% → 100% 3-frame elastic bounce",
            "desc": "Signature dead-center heavy black-stroked viral hook words slamming on screen with electric yellow and cyan spectacle impact.",
            "params": {"words": ["$1", "VS", "$500,000", "VAULT!"]}
        },
    ],
    "varun-mayya-short": [
        {
            "id": "agent_swarm_node_pulse",
            "renderer": "agent_swarm_pulse",
            "title": "Autonomous Agent Swarm Pulse",
            "ref_clip": "agent_swarm_node_pulse.mp4",
            "duration_s": 5.0,
            "easing": "Live glowing token packet routing",
            "desc": "Dark silicon neural graph pulsing electric emerald data packets between Planner, Coder, Critic, and Deploy autonomous agents.",
            "params": {"title": "MULTI-AGENT SWARM GRAPH", "nodes": ["PLANNER", "CODER", "CRITIC", "DEPLOY"]}
        },
        {
            "id": "token_throughput_benchmark_race",
            "renderer": "token_bench_race",
            "title": "LLM Token Throughput Benchmark Race",
            "ref_clip": "token_throughput_benchmark_race.mp4",
            "duration_s": 4.8,
            "easing": "Real-time tok/s streaming bar race",
            "desc": "Dark silicon benchmark HUD racing LLM inference speeds in real time with streaming tok/s counters and emerald leader highlight.",
            "params": {"title": "INFERENCE THROUGHPUT (TOK/S)", "models": [["Custom ASIC", 96, "1,840 tok/s"], ["FP8 Cluster", 68, "920 tok/s"], ["Baseline GPU", 36, "310 tok/s"]]}
        },
        {
            "id": "arxiv_breakthrough_box_scan",
            "renderer": "arxiv_box_scan",
            "title": "ArXiv Breakthrough Box Scanner",
            "ref_clip": "arxiv_breakthrough_box_scan.mp4",
            "duration_s": 4.6,
            "easing": "Laser scan line + emerald focus box lock",
            "desc": "Terminal/ArXiv paper split swept by a neon emerald laser beam that locks onto the key KV-cache architecture breakthrough.",
            "params": {"paper": "ARXIV:2604.09182 · SYSTEMS", "finding": "12× KV-Cache Compression with Zero Perplexity Loss", "tag": "SOTA VERIFIED"}
        },
    ],
    "veritasium-short": [
        {
            "id": "brachistochrone_race_curve_reveal",
            "renderer": "brachistochrone_race",
            "title": "Brachistochrone Cycloid Bead Race",
            "ref_clip": "brachistochrone_race_curve_reveal.mp4",
            "duration_s": 5.5,
            "easing": "Real gravitational acceleration physics along 3 paths",
            "desc": "Three luminous beads race simultaneously down a Straight Ramp, Circular Arc, and Cycloid curve — demonstrating live why the longer curved cycloid finishes FIRST.",
            "params": {"title": "FASTEST PATH OF DESCENT", "paths": ["STRAIGHT LINE", "CIRCULAR ARC", "CYCLOID (WINS!)"]}
        },
        {
            "id": "riddle_countdown_option_split",
            "renderer": "riddle_countdown",
            "title": "5-Sec Physics Riddle Split",
            "ref_clip": "riddle_countdown_option_split.mp4",
            "duration_s": 5.0,
            "easing": "Radial countdown sweep → winning option lock",
            "desc": "Vertical Option A vs Option B counter-intuitive physics split with a ticking 5-second radial timer before revealing the surprising answer.",
            "params": {"q": "WHICH BALL HITS THE FLOOR FIRST?", "a": "A · DROPPED STRAIGHT", "b": "B · FIRED HORIZONTALLY", "ans": "EXACT SAME TIME!"}
        },
        {
            "id": "torque_precession_vector_overlay",
            "renderer": "gyro_precession",
            "title": "Gyroscope Torque Precession Vectors",
            "ref_clip": "torque_precession_vector_overlay.mp4",
            "duration_s": 5.2,
            "easing": "Continuous 3D spinning gyroscope + vector arrows",
            "desc": "Spinning physics wheel defying gravity with live angular momentum (L) cyan vector and perpendicular torque (τ) amber arrow precessing smoothly.",
            "params": {"title": "GYROSCOPIC PRECESSION", "eq": "τ = dL / dt"}
        },
    ],
    "zack-d-films-short": [
        {
            "id": "anatomical_pressure_cutaway_gauge",
            "renderer": "pressure_cutaway_gauge",
            "title": "Hydrostatic Pressure Cutaway Gauge",
            "ref_clip": "anatomical_pressure_cutaway_gauge.mp4",
            "duration_s": 5.0,
            "easing": "Rising PSI compression + redline needle jitter",
            "desc": "Vertical 3D cross-section chamber flexing inward as a live red/amber hydrostatic pressure gauge rockets past 4,200 PSI into the rupture zone.",
            "params": {"title": "HYDROSTATIC CRUSH DEPTH", "maxPsi": 4200, "warn": "CRITICAL RUPTURE"}
        },
        {
            "id": "barotrauma_pressure_wave_pulse",
            "renderer": "shockwave_pulse",
            "title": "Barotrauma Pressure Wave Pulse",
            "ref_clip": "barotrauma_pressure_wave_pulse.mp4",
            "duration_s": 4.8,
            "easing": "Concentric acoustic shockwave ripples + pointer snap",
            "desc": "Procedural anatomical cross-section pulsing concentric crimson shockwaves inward while a chunky white-stroked curiosity pointer locks onto the focal valve.",
            "params": {"title": "INTERNAL SHOCKWAVE IMPACT", "pointer": "PRESSURE VALVE FAILS HERE"}
        },
        {
            "id": "dual_outcome_simulation_split",
            "renderer": "dual_outcome_split",
            "title": "Method A vs Method B Split Sim",
            "ref_clip": "dual_outcome_simulation_split.mp4",
            "duration_s": 4.8,
            "easing": "Simultaneous top-vs-bottom hazard comparison",
            "desc": "Vertical 50/50 split comparing a dangerous rapid failure (Method A — red X) against the safe mechanical intervention (Method B — green check).",
            "params": {"topTitle": "METHOD A · RAPID ASCENT", "topTag": "FATAL", "botTitle": "METHOD B · STAGED STOP", "botTag": "SAFE"}
        },
    ],
}

total_anims = 0
for c in cat["creators"]:
    anims = CREATOR_ANIMATIONS.get(c["id"])
    assert anims is not None and len(anims) >= 3, f"Missing animations for {c['id']}"
    c["animations"] = anims
    total_anims += len(anims)

cat["version"] = "3.0.0"
cat["total_unique_animations"] = total_anims

CATALOG_PATH.write_text(json.dumps(cat, indent=2, ensure_ascii=False), encoding="utf-8")

# Also emit js/catalog_data.js for zero-CORS file:/// + GitHub Pages loading
js_dir = BASE / "js"
js_dir.mkdir(parents=True, exist_ok=True)
(js_dir / "catalog_data.js").write_text(
    "window.CREATOR_STYLE_CATALOG = " + json.dumps(cat, ensure_ascii=False) + ";\n",
    encoding="utf-8"
)
print(f"UPGRADED catalog_public.json to v3.0.0: {len(cat['creators'])} creators, {total_anims} unique per-creator animations!")
