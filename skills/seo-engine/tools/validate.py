#!/usr/bin/env python3
"""Validate SEO Engine: skill structure, links between skills, route chains, scenario coverage.
Usage: python3 -I tools/validate.py [repo_root]
Also regenerates SKILL_INDEX.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent

REQUIRED_SECTIONS = [
    "Purpose", "Trigger conditions", "Required inputs", "Optional inputs", "Preconditions",
    "Workflow", "Decision logic", "Tools and data sources", "Execution instructions",
    "Edge cases", "Failure handling", "Quality control", "Output format", "Examples", "Related Skills",
]

skills = {}
errors, warnings = [], []

for p in sorted(ROOT.glob("*/*/SKILL.md")):
    text = p.read_text(encoding="utf-8")
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
    layer = p.parent.parent.name
    dirname = p.parent.name
    if not m:
        errors.append(f"{p}: bad frontmatter")
        continue
    name, desc = m.group(1).strip(), m.group(2).strip()
    if name != dirname:
        errors.append(f"{p}: name '{name}' != dir '{dirname}'")
    if len(desc) < 60:
        warnings.append(f"{p}: short description")
    for sec in REQUIRED_SECTIONS:
        if not re.search(rf"^## {re.escape(sec)}", text, re.M):
            errors.append(f"{p}: missing section '{sec}'")
    skills[name] = {"layer": layer, "desc": desc, "path": str(p.relative_to(ROOT)), "text": text}

# Related Skills links must resolve (skill names, adapters/..., or known aliases)
ALIASES = {"adapters/local-search", "adapters/ai-search", "adapters/google", "adapters/yandex", "adapters/bing",
           "content-architecture (content-strategy)", "recovery-plan (prioritization)"}
for name, s in skills.items():
    m = re.search(r"## Related Skills\n(.+?)(\n##|\Z)", s["text"], re.S)
    if not m:
        continue
    for ref in re.split(r"[,\n]", m.group(1)):
        ref = ref.strip().rstrip(".")
        if not ref or ref in ("Все скилы; seo-engine", "Все скилы"):
            continue
        base = ref.split(" (")[0]
        if base in skills or ref in ALIASES or base in {a.split(" (")[0] for a in ALIASES}:
            continue
        if ref.startswith("Все"):
            continue
        errors.append(f"{name}: unresolved related skill '{ref}'")

# Route table in seo-engine: every token must be a skill or a known pseudo-step
PSEUDO = {"(human)", "(данные: GSC/ЯВ/аналитика)", "recovery-plan (prioritization)", "serp-analysis (изменения выдачи)",
          "serp-analysis (валидация)", "site-architecture (mapping)", "keyword-research(гео)", "keyword-research (гео)",
          "indexation (фильтры, пагинация)", "serp-analysis (local pack)", "link-building (citations)",
          "technical-audit (доступность)", "content-optimization (title/snippet)", "eeat (YMYL)"}
eng = skills["seo-engine"]["text"]
routes = {}
for line in eng.splitlines():
    if line.startswith("| ") and "→" in line:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) == 2 and cells[0] not in ("Задача",):
            routes[cells[0]] = [t.strip() for t in cells[1].split("→")]
for task, chain in routes.items():
    for step in chain:
        base = re.sub(r"\s*\(.*\)$", "", step).strip()
        if base in skills or step in PSEUDO or base in ("(human)",) or step.startswith("(") or base == "recovery-plan":
            continue
        errors.append(f"route '{task}': unknown step '{step}'")

# Scenario coverage (desk-check): which route best matches each test and must contain these skills
SCENARIOS = {
    "TEST 1 новый сайт без трафика": ("Новый сайт, нет трафика", {"seo-strategy", "competitor-research", "keyword-research", "semantic-core", "site-architecture", "content-strategy", "monitoring"}),
    "TEST 2 много страниц, слабая индексация": ("Плохая индексация", {"indexation", "technical-audit", "internal-links", "prioritization"}),
    "TEST 3 падение 40%": ("Падение трафика", {"traffic-drop", "indexation", "technical-audit", "serp-analysis", "content-audit", "competitor-research", "ranking-diagnostics", "monitoring"}),
    "TEST 4 локальный бизнес": ("Локальный бизнес", {"local-seo", "keyword-research", "serp-analysis", "eeat", "link-building"}),
    "TEST 5 интернет-магазин": ("Магазин", {"site-architecture", "indexation", "keyword-clustering", "structured-data", "internal-links"}),
    "TEST 6 контент-проект": ("Контент-план/проект", {"topic-research", "topical-authority", "content-strategy", "content-brief"}),
    "TEST 7 показы без кликов": ("Много показов, мало кликов", {"ranking-diagnostics", "serp-analysis", "search-intent", "content-optimization"}),
    "TEST 8 сайт не растёт": ("Сайт не растёт при публикациях", {"ranking-diagnostics", "content-audit", "topical-authority", "indexation", "eeat"}),
}
scenario_results = []
for test, (route_key, must) in SCENARIOS.items():
    chain = routes.get(route_key)
    if not chain:
        errors.append(f"{test}: route '{route_key}' not found")
        scenario_results.append((test, "FAIL", "route not found"))
        continue
    present = {re.sub(r"\s*\(.*\)$", "", s).strip() for s in chain}
    missing = must - present
    if missing:
        errors.append(f"{test}: route lacks {sorted(missing)}")
        scenario_results.append((test, "FAIL", f"missing {sorted(missing)}"))
    else:
        scenario_results.append((test, "PASS", f"{len(chain)} steps"))

# Regenerate SKILL_INDEX.md
layers = ["core", "research", "technical", "content", "growth", "automation", "analytics"]
out = ["# SKILL_INDEX", "", f"Скилов: {len(skills)}. Сгенерировано `tools/validate.py`.", ""]
for layer in layers:
    items = [(n, s) for n, s in skills.items() if s["layer"] == layer]
    if not items:
        continue
    out += [f"## {layer}", "", "| Skill | Назначение | Файл |", "|---|---|---|"]
    for n, s in sorted(items):
        d = s["desc"][:140].replace("|", "/")
        out.append(f"| `{n}` | {d} | `{s['path']}` |")
    out.append("")
(ROOT / "SKILL_INDEX.md").write_text("\n".join(out), encoding="utf-8")

print(f"skills: {len(skills)}")
print(f"routes parsed: {len(routes)}")
for t, r, d in scenario_results:
    print(f"{r}: {t} ({d})")
for w in warnings:
    print("WARN", w)
for e in errors:
    print("ERROR", e)
print("RESULT:", "OK" if not errors else f"{len(errors)} errors")
sys.exit(1 if errors else 0)
