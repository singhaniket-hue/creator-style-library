# Installing & Sharing the Creator Style Library + Skills

This entire repository is 100% portable with **zero hardcoded user paths** and **zero build steps**.

- **Repository:** `https://github.com/singhaniket-hue/creator-style-library`
- **Live Style Library:** `https://singhaniket-hue.github.io/creator-style-library/`

## 1. Clone & Install the Skills Into Any AI Agent

```bash
git clone https://github.com/singhaniket-hue/creator-style-library.git
cd creator-style-library
```

### Google Antigravity
```powershell
# Windows (PowerShell)
Copy-Item -Recurse -Force ".\skill-pack\skills\creator-style-motion" "$env:USERPROFILE\.gemini\config\skills\"
Copy-Item -Recurse -Force ".\skill-pack\skills\editing-ground-rules" "$env:USERPROFILE\.gemini\config\skills\"
```
```bash
# macOS / Linux
cp -r ./skill-pack/skills/creator-style-motion ~/.gemini/config/skills/
cp -r ./skill-pack/skills/editing-ground-rules ~/.gemini/config/skills/
```

### Claude Code / Cursor / Codex
```bash
cp -r ./skill-pack/skills/creator-style-motion ~/.claude/skills/
cp -r ./skill-pack/skills/editing-ground-rules ~/.claude/skills/
```

## 2. Use Copied Styles With Your Agent

1. Open [https://singhaniket-hue.github.io/creator-style-library/](https://singhaniket-hue.github.io/creator-style-library/) (or local `index.html`).
2. Select **`video-shotcraft`** or **`Vintage Dossier PRO`**.
3. Pick **1 creator** (pure lock) or use **3-Creator Mixer** to choose **Colors (Creator A) + Fonts (Creator B) + Visuals (Creator C)**.
4. Click **Copy Style for AI Agent** and paste into your agent chat along with your footage path:

```text
Edit my talking-head footage at ./Video1/ using the CREATOR-STYLE-LOCK below.
Follow editing-ground-rules strictly: 1 engine, 1 color palette, 1 font system across 100% of scenes.

<paste copied CREATOR-STYLE-LOCK block>
```

## 3. CLI Usage (Optional)

```bash
python skill-pack/skills/creator-style-motion/scripts/style_lookup.py list
python skill-pack/skills/creator-style-motion/scripts/style_lookup.py mix \
  --colors dhruv-rathee-long --fonts lemmino-long --visuals nitish-rajput-long \
  --engine "Vintage Dossier PRO"
```

## 4. Fork & Host Your Own Copy on GitHub Pages

Fork this repo and enable **Settings → Pages → Deploy from branch (`main` / `/root`)**. Because the entire library is a single self-contained `index.html`, your fork goes live automatically at `https://<your-username>.github.io/creator-style-library/`.
