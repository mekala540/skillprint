# 24 of the most-starred agent skill repos, scanned

Rescanned **16 December 2026** with skillprint 0.2.2 (each repo's default branch; commits in `benchmark/results.json`). Star counts are approximate, taken from public rankings between 12 Sep and 12 Oct 2026 (sources in `benchmark/packs.txt`).

> **Correction (16 December 2026).** The first version of this page (12 October) modelled Claude Code's skill listing from its docs: descriptions dropped once the listing passed about 1% of the context window, so a big pack would push every skill to a bare name. We checked against real Claude Code runs (version 2.1.347, Haiku, Sonnet and Opus 5.5) and that was wrong. The listing has a budget of 30,000 characters, and when it doesn't fit Claude Code **shortens** descriptions evenly; skills show as names only only when the names alone don't fit. We also now count skills the way a plugin loads them (one level deep in its skills folder) and include plugin slash commands, which share the listing. ECC, for example, isn't "all 314 skills as bare names": all 414 entries are listed, with descriptions cut to about 20 characters. The old page is in the git history.

## Headline

- **Most packs fit.** Installed on its own, 16 of the 18 packs below keep every description in full in Claude Code's skill listing.
- **Two big packs squeeze every description, yours included.** ECC (328 skills and 86 slash commands) is listed with each description cut to about 20 characters (we measured 16 to 29 in a real run), and K-Dense (177 skills) to about 100. Your own skills share the same budget, so their descriptions get cut too, which can remove the words Claude matches your request against.
- **Bare names only happen for whole giant collections.** Installed whole, ComposioHQ's 864 skills and sickn33's 3,836 wouldn't fit even as names, so every description would be dropped. Nobody installs them whole; you pick from them.
- **7 of 18 packs run code on every prompt or tool call** through auto-run hooks. Only one pack (andrej-karpathy-skills) is pure instructions, with no scripts or hooks.
- "Heavy" means a pack loads a lot or runs code automatically and often, not that it is unsafe. skillprint describes what a pack can do, not intent. Read `skillprint <repo> --details` before judging.

## Packs you install as a unit

| Pack | Stars | Footprint | Skills | Descriptions shipped (tokens) | In Claude Code's skill listing, installed alone | Auto-run hooks | …on every prompt or tool call | Scripts |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers) | 285k | moderate | 15 | ≈673 | all full | 1 | 0 | 24 |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 268k | heavy | 328 + 86 commands | ≈27,013 | 414 cut to ≈18 chars | 28 | 16 | 800 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 260k | moderate | 27 | ≈1,068 | all full | 0 | 0 | 8 |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 212k | light | 1 | ≈60 | all full | 0 | 0 | 0 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 146k | heavy | 7 | ≈549 | all full | 3 | 1 | 42 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 131k | moderate | 7 | ≈691 | all full | 0 | 0 | 107 |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 108k | heavy | 22 + 1 command | ≈1,099 | all full | 4 | 1 | 241 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 99k | moderate | 26 | ≈2,770 | all full | 0 | 0 | 31 |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 95k | heavy | 40 | ≈2,885 | all full | 11 | 4 | 1,485 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 90k | moderate | 1 | ≈233 | all full | 0 | 0 | 153 |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 63k | moderate | 1 | ≈19 | all full | 1 | 0 | 184 |
| [blader/humanizer](https://github.com/blader/humanizer) | 52k | moderate | 1 | ≈78 | all full | 0 | 0 | 1 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 50k | heavy | 5 + 16 commands | ≈1,206 | all full | 2 | 1 | 257 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 42k | moderate | 1 + 7 commands | ≈255 | all full | 0 | 0 | 147 |
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | 39k | heavy | 85 + 2 commands | ≈4,020 | all full | 23 | 8 | 886 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 34k | moderate | 177 | ≈17,895 | 177 cut to ≈101 chars | 0 | 0 | 539 |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | 26k | heavy | 1 + 13 commands | ≈158 | all full | 7 | 3 | 312 |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 25k | moderate | 72 | ≈4,868 | all full | 0 | 0 | 1 |

## Catalogs you pick from

These repos are marketplaces or collections. You normally install a few plugins or skills from them, not everything, so the whole-repo totals are an upper bound, not what a user pays.

| Catalog | Stars | Kind | Skills | Descriptions shipped (tokens) | In the skill listing if installed whole |
| --- | --- | --- | --- | --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | 169k | marketplace, 5 plugins | 20 | ≈2,448 | all full |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 76k | collection | 864 | ≈29,018 | 864 names only |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 47k | marketplace, 33 plugins | 3,836 | ≈163,180 | 3,836 names only |
| [wshobson/agents](https://github.com/wshobson/agents) | 40k | marketplace, 94 plugins | 186 | ≈13,141 | 185 cut to ≈86 chars, 1 full |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 37k | marketplace, 316 plugins | 58 | ≈7,151 | 22 cut to ≈521 chars, 36 full |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 24k | marketplace, 121 plugins | 474 | ≈30,213 | 474 cut to ≈15 chars |

*In Claude Code's skill listing*: how this pack's skills and slash commands would be listed if it were all you had installed, alongside Claude Code's built-in skills. *Auto-run hooks* counts the largest hook config the pack ships (packs often ship one per tool). *Heavy* = hooks that fire on every prompt or tool call, a download piped into a shell, or hidden characters in instructions.

Not included: [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) (64k stars), which ships no `SKILL.md` skills.

## Method

- Shallow clone of each repo's default branch, scanned with skillprint (`scan()`). Tokens are estimated as characters ÷ 4.
- A repo whose root is the plugin users install (`.claude-plugin/plugin.json`, and no marketplace pointing elsewhere) is read as that plugin: skills load from the folders its manifest names (default `skills/`), one level deep, and its slash commands count. Other repos count every skill they contain.
- The skill listing follows measured Claude Code 2.1.347 behavior, not the docs: a 30,000-character budget (its debug log: `Skill listing over budget: … > 30000 budget — descriptions will be truncated`), about 6,600 of it used by Claude Code's built-in skills, names first, longer descriptions cut evenly, names only when the names overflow, each description capped at 1,536 characters. We checked skillprint against real runs on eight plugins (logging the request Claude Code sends): listed entries matched exactly on seven and were 2 off on ECC (414 vs 412); cut lengths were within about 10%, except ECC (≈18 vs about 24 characters). Treat cut lengths as estimates.
- Patterns count only where code can run (scripts, hook commands, code blocks in `SKILL.md`); comments, docs, tests and the repo's own CI are ignored.
- Reproduce with `python benchmark/run.py`. Raw numbers: `benchmark/results.json`.

Spotted a wrong number for your pack? Open an issue. Every rule has a test and we fix false positives quickly.
