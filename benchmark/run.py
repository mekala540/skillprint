"""Reproduce BENCHMARK.md: clone each pack in packs.txt and run skillprint on it.

    python benchmark/run.py            # writes benchmark/results.json and benchmark/results-tables.md
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from skillprint.insights import listing
from skillprint.scan import scan, HOOK_EVENTS_EVERY_ACTION

HERE = Path(__file__).parent
# Marketplaces and collections: users install a few plugins or skills from them, not everything.
CATALOGS = {"anthropics/skills", "ComposioHQ/awesome-claude-skills", "sickn33/agentic-awesome-skills",
            "wshobson/agents", "anthropics/claude-plugins-official", "alirezarezvani/claude-skills"}


def outcome_text(l) -> str:
    if l["names_only"]:
        return f"{l['names_only']:,} names only"
    if l["shortened"]:
        return f"{l['shortened']:,} cut to ≈{l['cut_to']} chars" + (f", {l['described']:,} full" if l["described"] else "")
    return "all full"


def plugins_in(dest: Path) -> int:
    try:
        return len(json.loads((dest / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")).get("plugins") or [])
    except (OSError, ValueError):
        return 0


def tables(rows) -> str:
    k = lambda n: f"{round(n / 1000):,}k"
    t = lambda n: f"≈{n:,}"
    gh = lambda repo: f"[{repo}](https://github.com/{repo})"
    out = ["## Packs you install as a unit", "",
           "| Pack | Stars | Footprint | Skills | Descriptions shipped (tokens) | In Claude Code's skill listing, installed alone | Auto-run hooks | …on every prompt or tool call | Scripts |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        if r["repo"] in CATALOGS or not r["skills"]:
            continue
        cmds = (f" + {r['commands']} command" + ("s" if r["commands"] != 1 else "")) if r.get("commands") else ""
        out.append(f"| {gh(r['repo'])} | {k(r['stars'])} | {r['footprint']} | {r['skills']:,}{cmds} | {t(r['upfront_tokens'])} | "
                   f"{outcome_text(r['listing'])} | {r['hooks_main_config']} | {r['hooks_every_action']} | {r['scripts']:,} |")
    out += ["", "## Catalogs you pick from", "",
            "These repos are marketplaces or collections. You normally install a few plugins or skills from them, not "
            "everything, so the whole-repo totals are an upper bound, not what a user pays.", "",
            "| Catalog | Stars | Kind | Skills | Descriptions shipped (tokens) | In the skill listing if installed whole |",
            "| --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        if r["repo"] not in CATALOGS:
            continue
        kind = f"marketplace, {r['plugins']:,} plugins" if r.get("plugins") else "collection"
        out.append(f"| {gh(r['repo'])} | {k(r['stars'])} | {kind} | {r['skills']:,} | {t(r['upfront_tokens'])} | {outcome_text(r['listing'])} |")
    return "\n".join(out) + "\n"


def main() -> int:
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for line in (HERE / "packs.txt").read_text().splitlines():
            if not line.strip():
                continue
            repo, stars, star_source = line.split()
            dest = Path(tmp) / repo.replace("/", "_")
            subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(dest)], check=True)
            r = scan(dest)
            groups = r.hooks_by_config()
            main_hooks = next(iter(groups.values()), [])
            lst = listing(r)
            commit = subprocess.run(["git", "-C", str(dest), "log", "-1", "--format=%h %cs"],
                                    capture_output=True, text=True, check=True).stdout.split()
            rows.append({
                "repo": repo, "stars": int(stars), "star_source": star_source, "commit": commit[0], "date": commit[1],
                "footprint": r.footprint, "skills": len(r.loaded_skills), "commands": len(r.commands),
                "plugins": plugins_in(dest),
                "upfront_tokens": r.upfront_tokens, "on_use_tokens": r.on_use_tokens,
                "hooks_main_config": len(main_hooks),
                "hooks_every_action": sum(1 for h in main_hooks if h.event.lower() in HOOK_EVENTS_EVERY_ACTION),
                "scripts": len(r.scripts), "findings": r.finding_counts(),
                "listing": {k: getattr(lst, k) for k in ("budget_chars", "chars", "described", "shortened", "names_only", "cut_to")},
            })
            print(f"{repo:45} {r.footprint:6} {r.upfront_tokens:>7} tokens", file=sys.stderr)
    (HERE / "results.json").write_text(json.dumps(rows, indent=1))
    (HERE / "results-tables.md").write_text(tables(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
