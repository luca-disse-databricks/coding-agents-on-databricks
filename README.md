# Coding agents on Databricks

An interactive click-through guide showing how any coding agent (Genie Code, Claude Code, Codex, GitHub Copilot, Cursor) reads and steers the Databricks platform, and how to set it up.

**Open it:** https://luca-disse-databricks.github.io/coding-agents-on-databricks/

| Part | What it shows |
|---|---|
| 1 · Architecture | Data sources → lakehouse → assets → users, with Unity Ontology as context and agents acting directly on the platform |
| 2 · Ways in | REST API & SDKs, CLI & bundles, MCP servers, browser — plus the official agent tooling |
| 3 · The brain | Databricks-hosted or your own models behind Unity Gateway, Smart Router, Genie Code's models |
| 4 · Setup & workflow | Five setup steps with who does each, then one task end to end through Git (Path A) or directly in dev (Path B) |

**Navigate:** click, or use ← → / Space. Tabs jump to a part. Number keys 1–4 open a part fully. Add `?scene=4&all` to a link to open a part fully revealed.

Every claim links to the public Azure Databricks documentation on Microsoft Learn.

## Change the wording

Edit the files in `src/` only. `docs/` is generated, so changes made there are overwritten on the next build.

| What you want to change | File | Where in the file |
|---|---|---|
| Slide text: titles, boxes, labels | `src/slides.src.html` | One `<section class="slide">` block per slide. `@@/` in links is short for `https://learn.microsoft.com/en-us/azure/databricks/` |
| Caption bar text for each click step | `src/build_site.py` | The `CAPS` list: one line per step, one block per slide |
| Landing page headline and card text | `src/build_site.py` | The `index = f"""…"""` block |
| Which box appears at which click | `src/build_site.py` | The `GROUPS` list |

**In the browser (no setup):**
1. Open the file on github.com, e.g. [`src/slides.src.html`](src/slides.src.html), and click the pencil icon.
2. Change the words between the tags; leave the `<…>` parts alone.
3. Click **Commit changes**. The **Rebuild site from src** action rebuilds `docs/` and republishes. The live site updates in about 2 minutes. Check progress under the **Actions** tab.

**On your laptop:**
1. Edit the files in `src/`.
2. Run `python3 src/build_site.py`, then open `docs/walkthrough.html` in a browser to check.
3. Commit and push. The action finds `docs/` already up to date and only republishes.

⚠︎ If you change how many click steps a slide has, keep `CAPS` and `GROUPS` in step. The build stops with an error if the number of captions doesn't match the number of steps.

The preview images `docs/thumb-*.png` don't update by themselves. To refresh them, screenshot `docs/walkthrough.html?scene=1&all` and `?scene=4&all` at 1280×828.
