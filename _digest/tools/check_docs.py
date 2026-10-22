#!/usr/bin/env python3
"""Consistency checker for the three fork-owned doc trees.

Checks, in order:
  1. guard       non-underscore paths match origin/main
  2. links       every relative link resolves
  3. anchors     every '#fragment' exists in its target (markdown + html id)
  4. counts      skill / principle / playbook / invocation counts quoted in docs
  5. facts       model slugs and role names quoted in docs exist in the source
  6. contract    page section contracts from _digest/MAINTAINING.md
  7. terms       handbook banned terms from _handbook_for_agent_engineering/STYLE.md
  8. cross       handbook links into _digest and _faq_on_digest
  9. coverage    every non-principle skill / playbook / principle has a page or index row

Usage: python3 _digest/tools/check_docs.py [--no-git]
Exit code 0 means every check passed. Each finding prints as
'<check> <path>:<line> <message>'.
"""

from __future__ import annotations

import argparse
import glob
import os
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOC_ROOTS = ["_digest", "_faq_on_digest", "_handbook_for_agent_engineering"]

findings: list[str] = []


def add(check: str, path: str, line: int | str, msg: str) -> None:
    findings.append(f"{check} {path}:{line} {msg}")


def rel(p: str) -> str:
    return os.path.relpath(p, ROOT)


def doc_files():
    for root in DOC_ROOTS:
        for p in sorted(glob.glob(os.path.join(ROOT, root, "**", "*.md"), recursive=True)):
            yield p


def read(p: str) -> str:
    with open(p, encoding="utf-8") as f:
        return f.read()


def repo_text(paths):
    """Concatenated text of source files, for fact checks."""
    out = []
    for pat in paths:
        for p in glob.glob(os.path.join(ROOT, pat), recursive=True):
            if os.path.isfile(p):
                out.append(read(p))
    return "\n".join(out)


# ---------------------------------------------------------------- 1. guard
def git_paths(args: list[str]) -> list[str]:
    """Paths from a git command. `-z` keeps names containing spaces intact."""
    raw = subprocess.run(
        ["git", *args],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in raw.split("\0") if p]


def check_guard(no_git: bool) -> None:
    if no_git:
        return
    try:
        out = git_paths(["diff", "--name-only", "-z", "origin/main"])
        out += git_paths(["ls-files", "--others", "--exclude-standard", "-z"])
    except subprocess.CalledProcessError as e:  # pragma: no cover - needs origin/main
        add("guard", "git", "-", f"cannot diff against origin/main: {e.stderr.strip()}")
        return
    for name in out:
        if not any(name.startswith(r + "/") for r in DOC_ROOTS):
            add("guard", name, "-", "non-underscore path differs from origin/main")


# ---------------------------------------------------------------- anchors
def slug(heading: str) -> str:
    h = heading.strip()
    h = re.sub(r"`", "", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"[*_~]", "", h)
    h = re.sub(r"[^\w\u4e00-\u9fff\- ]", "", h)
    return h.strip().lower().replace(" ", "-")


def anchors(p: str) -> set[str]:
    text = read(p)
    out = set()
    fenced = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue  # a '# heading' inside a code fence is not an anchor
        if line.startswith("#"):
            out.add(slug(line.lstrip("#")))
    for m in re.finditer(r"""(?:id|name)=["']([^"']+)["']""", text):
        out.add(m.group(1))
    return out


LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


REF_DEF = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.M)
REF_USE = re.compile(r"\[[^\]]*\]\[([^\]]*)\]")


def check_links_and_anchors() -> None:
    cache: dict[str, set[str]] = {}
    for p in doc_files():
        text = read(p)
        # Reference definitions are real link targets: verify each one resolves.
        ref_defs: dict[str, str] = {}
        for m in REF_DEF.finditer(text):
            label = m.group(0).split("]:")[0].strip().lstrip("[").strip().lower()
            ref_defs[label] = m.group(1)
        for label, target in ref_defs.items():
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            path = unquote(target.partition("#")[0])
            if not path:
                continue
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), path))
            if not os.path.exists(tgt):
                add("links", rel(p), "-", f"reference definition [{label}] -> missing target {target}")
        known_labels = set(ref_defs) | {" "}
        fenced = False
        for i, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for m in REF_USE.finditer(line):
                label = m.group(1).strip().lower()
                if not label:
                    continue  # [text][] collapses to [text]; inline form handled below
                if label not in known_labels:
                    add("links", rel(p), i, f"reference link [{label}] has no definition")
            for m in LINK.finditer(line):
                target = m.group(1)
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                if "<" in target or "{" in target:
                    continue  # template placeholders are checked by hand
                path, _, frag = target.partition("#")
                path = unquote(path)
                tgt = os.path.normpath(os.path.join(os.path.dirname(p), path)) if path else p
                if not os.path.exists(tgt):
                    add("links", rel(p), i, f"missing target {target}")
                    continue
                if frag and tgt.endswith(".md"):
                    if tgt not in cache:
                        cache[tgt] = anchors(tgt)
                    if frag not in cache[tgt]:
                        add("anchors", rel(p), i, f"no anchor '#{frag}' in {rel(tgt)}")


# ---------------------------------------------------------------- 4. counts
def count_skills() -> tuple[int, int, int, int]:
    dirs = [d for d in glob.glob(os.path.join(ROOT, "skills", "*")) if os.path.isdir(d)]
    principles = [d for d in dirs if os.path.basename(d).startswith("principle-")]
    model_invoked = [
        d for d in dirs
        if "disable-model-invocation: true" not in read(os.path.join(d, "SKILL.md"))
    ]
    playbooks = glob.glob(os.path.join(ROOT, "skills", "poteto-mode", "playbooks", "*.md"))
    return len(dirs), len(principles), len(model_invoked), len(playbooks)


N = r"\**\s*(\d+)\s*\**"  # tolerate **54** and spacing variants
COUNT_PATTERNS = [
    (rf"{N}\s*个\s*skill", "skills"),
    (rf"{N}\s*skills\b", "skills"),
    (rf"{N}\s*个\s*非\s*`?principle", "nonprinciple"),
    (rf"{N}\s*个\s*`principle-\*`", "principles"),
    (rf"{N}\s*个\s*playbook", "playbooks"),
    (rf"{N}\s*playbooks\b", "playbooks"),
]

# 'N/M' pairs count either model-invoked or (its complement) user-invoked.
FRACTIONS = [
    ("model_invoked", "skills"),
    ("user_invoked", "skills"),
]


def check_counts() -> None:
    total, principles, model_invoked, playbooks = count_skills()
    expected = {
        "skills": total,
        "nonprinciple": total - principles,
        "principles": principles,
        "playbooks": playbooks,
        "model_invoked": model_invoked,
        "user_invoked": total - model_invoked,
    }
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for pat, key in COUNT_PATTERNS:
                for m in re.finditer(pat, line):
                    n = int(m.group(1))
                    okay = {expected[key]}
                    if key == "skills" and re.search(r"里|中有|其中", line):
                        # "54 个 skill 里 53 个…" — only inside such a sentence is a
                        # subset count legitimate. A bare "30 个 skill" is not.
                        okay |= {expected["user_invoked"], expected["model_invoked"]}
                    if n not in okay:
                        add("counts", rel(p), i, f"'{m.group(0)}' but repo has {expected[key]} {key}")
            for m in re.finditer(r"(?<![\w.])(\d+)\s*/\s*(\d+)(?![\w.])", line):
                n, d = int(m.group(1)), int(m.group(2))
                if d != total or not 0 <= n <= d:
                    continue
                if not any(n == expected[k] for k, unit in FRACTIONS if unit == "skills"):
                    add("counts", rel(p), i, f"'{m.group(0)}' is neither {model_invoked}/{total} model-invoked nor {total - model_invoked}/{total} user-invoked")
            for rx, key in (
                (r"(\d+)\s*个(?:的 frontmatter )?写了(?:它| `disable-model-invocation: true`)", "user_invoked"),
                (r"(\d+)\s*个的 frontmatter 省略了它", "model_invoked"),
            ):
                for m in re.finditer(rx, line):
                    if m.groups() and int(m.group(1)) != expected[key]:
                        add("counts", rel(p), i, f"'{m.group(0)}' but repo has {expected[key]} {key.replace('_', '-')} skills")


# ---------------------------------------------------------------- 4b. figures
def check_figures() -> None:
    """Every SVG lives in an allowed home and is referenced from a page."""
    # A FAQ answer owns its visuals: those SVGs live one level deeper, in
    # _faq_on_digest/NN_slug/figures/, so the shared figures/ stays digest-only.
    figures = set(glob.glob(os.path.join(ROOT, "_digest", "figures", "*.svg")))
    faq_figures = set(glob.glob(os.path.join(ROOT, "_faq_on_digest", "*", "figures", "*.svg")))
    figures |= faq_figures
    referenced: set[str] = set()
    for p in doc_files():
        for m in LINK.finditer(read(p)):
            target = m.group(1).split("#")[0]
            if not target.lower().endswith(".svg"):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), unquote(target)))
            referenced.add(resolved)
            if os.path.exists(resolved) and resolved not in figures:
                add("cross", rel(p), "-", f"SVG '{target}' is outside _digest/figures/ or a FAQ figures/ dir")
    for p in sorted(figures - referenced):
        add("cross", rel(p), "-", "figure is not referenced by any page")
    for p in sorted(faq_figures):
        r = rel(p)
        if not re.fullmatch(r"_faq_on_digest/\d\d_[^/]+/figures/[^/]+\.svg", r):
            add("cross", r, "-", "FAQ figure must live at _faq_on_digest/NN_slug/figures/")


# ---------------------------------------------------------------- 5. facts
def check_facts() -> None:
    setup = read(os.path.join(ROOT, "skills/setup-pstack/SKILL.md"))
    defaults = set(re.findall(r"[a-z]-?[a-z0-9.\-]*(?:claude|grok)-[a-z0-9.\-]+|\b(?:claude|grok)-[a-z0-9.\-]+", setup))
    source = setup + "\n" + repo_text(["skills/*/SKILL.md", "skills/*/references/*.md"])
    known_slugs = set(re.findall(r"\b(?:claude|grok)-[a-z0-9.\-]+", setup))
    # Slugs the setup budget table produces (e.g. `small` turns the default into medium).
    families = sorted({re.sub(r"-(?:xhigh|high|medium|low|max)(?:-fast)?$", "", s) for s in list(known_slugs)})
    for fam in families:
        for effort in ("max", "xhigh", "high", "medium", "low"):
            known_slugs.add(f"{fam}-{effort}")
            known_slugs.add(f"{fam}-{effort}-fast")
    # Strict set: only slugs that actually appear in the plugin sources.
    strict_slugs = set(re.findall(r"\b(?:claude|grok)-[a-z0-9.\-]+", source))
    slug_re = re.compile(r"`(claude-[a-z0-9.\-]+|grok-[a-z0-9.\-]+)`")
    # Unbackticked slugs (settings-file examples inside fenced blocks) must also be real.
    bare_slug_re = re.compile(r"(?<![\w`])((?:claude|grok)-[a-z0-9.\-]+)(?![\w`])")
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for m in slug_re.finditer(line):
                if m.group(1) not in known_slugs:
                    add("facts", rel(p), i, f"unknown model slug '{m.group(1)}'")
            for m in bare_slug_re.finditer(line):
                if m.group(1) not in strict_slugs and m.group(1) not in known_slugs:
                    add("facts", rel(p), i, f"slug '{m.group(1)}' appears in no plugin source")
    # Every role line written in a doc table must match setup-pstack's value.
    setup_roles: dict[str, str] = {}
    block = setup[setup.index("feature, refactoring:") :]
    block = block[: block.index("```")]
    for line in block.strip().splitlines():
        if ":" in line and not line.startswith("#"):
            role, value = line.split(":", 1)
            setup_roles[role.strip()] = value.strip()
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            if not line.startswith("|"):
                continue
            # Only tables whose neighbouring rows talk about models are role tables;
            # a capability table can also have a `skill` cell in the first column.
            window = "\n".join(read(p).splitlines()[max(0, i - 6) : i + 2])
            if not re.search(r"role|角色|默认|模型|slug|model", window):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 2:
                continue
            role_cell = cells[0].replace("`", "")
            roles = [r.strip() for r in role_cell.split("/") if r.strip()]
            got = cells[1].replace("`", "").strip()
            got = re.sub(r"（[^）]*）|（|）", "", got).strip()
            for role in roles:
                if role not in setup_roles and re.search(
                    r"runners|reviewers|workers|judge|explainer|investigators|synthesizer|tooling|explorer|prose|hardest|refactoring|task",
                    role,
                ):
                    add("facts", rel(p), i, f"unknown role '{role}' (setup-pstack has no such line)")
            role = role_cell
            expected = setup_roles.get(role)
            if expected is None and len(roles) > 1:
                # a combined row is fine when every named role shares one value set
                vals = [setup_roles[r] for r in roles if r in setup_roles]
                if vals and len(set(vals)) == 1:
                    expected = vals[0]
            if expected is None:
                continue
            if got.startswith(("claude-", "grok-")):
                if got not in [x.strip() for x in expected.split(",")]:
                    add("facts", rel(p), i, f"role '{role}' is {got} here, setup-pstack says {expected}")
            elif "," in expected and got not in {"opus + grok", "两者", "opus、grok"}:
                # a list role written as prose should still name both families or say so
                if not ("opus" in got and "grok" in got):
                    add("facts", rel(p), i, f"list role '{role}' should describe {expected}, got '{got}'")
            elif "," not in expected and got != expected:
                add("facts", rel(p), i, f"role '{role}' is {got} here, setup-pstack says {expected}")

    # The brief template's field names are a source fact; docs that quote them
    # must use the real names, not paraphrases like "CONSTRAINTS".
    brief_src = read(os.path.join(ROOT, "skills/poteto-mode/playbooks/orchestrate.md"))
    brief_block = brief_src[brief_src.index("GOAL        ") :]
    brief_block = brief_block[: brief_block.index("```")]
    brief_fields = {
        m.group(1)
        for m in re.finditer(r"^([A-Z]{3,})\s{2,}", brief_block, re.M)
    }
    if brief_fields:
        for p in doc_files():
            if "/_change_log/" in rel(p):
                continue
            body = read(p)
            for block in re.findall(r"```text\n(.*?)```", body, re.S):
                names = {m.group(1) for m in re.finditer(r"^([A-Z]{3,})\s{2,}", block, re.M)}
                if len(names & brief_fields) >= 3 and not names <= brief_fields:
                    extra = sorted(names - brief_fields)
                    add("facts", rel(p), "-", f"brief field names not in orchestrate.md: {extra}")
            for m in re.finditer(r"([一二三四五六七八九十\d]+)\s*个字段", body):
                window = body[max(0, m.start() - 30) : m.end() + 30]
                if "brief" not in window.lower():
                    continue  # "一个字段" in general prose is not a brief claim
                n = m.group(1)
                cn = {"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10}
                val = cn.get(n) if n in cn else (int(n) if n.isdigit() else None)
                if val is not None and val != len(brief_fields):
                    add("facts", rel(p), "-", f"'{m.group(0)}' but brief has {len(brief_fields)} fields")

    # Every system/ and patterns/ page must explain WHY the thing exists,
    # either in place or by linking a page that does.
    why_re = re.compile(r"^## .*(为什么|背后的)", re.M)
    why_pages = {os.path.normpath(p) for p in doc_files() if why_re.search(read(p))}
    for p in doc_files():
        r = rel(p)
        if not (r.startswith("_digest/system/") or r.startswith("_digest/patterns/")):
            continue
        if os.path.basename(p) == "README.md":
            continue
        if why_re.search(read(p)):
            continue
        linked_why = False
        for m in LINK.finditer(read(p)):
            t = m.group(1).split("#")[0]
            if not t.endswith(".md"):
                continue
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), t))
            if tgt in why_pages:
                linked_why = True
                break
        if not linked_why:
            add("contract", r, "-", "no 为什么/背后的 section and no link to one")

    # Each manual chapter must carry a "背后的判断" insight section, plus the
    # cost layer and the external-corroboration layer that sit under it.
    for p in sorted(glob.glob(os.path.join(ROOT, "_handbook_for_agent_engineering", "manual", "*.md"))):
        if os.path.basename(p) in {"README.md"}:
            continue
        body = read(p)
        if not re.search(r"^## 背后的判断", body, re.M):
            add("contract", rel(p), "-", "manual chapter has no 背后的判断 section")
        for needle in ("### 它不解决什么", "### 这一节的外部对照"):
            if needle not in body:
                add("contract", rel(p), "-", f"manual chapter has no '{needle.strip('# ')}' section")

    # landscape/ is the only tree allowed to describe pstack's design in the
    # abstract without a source anchor. It still has to answer four things.
    landscape = sorted(glob.glob(os.path.join(ROOT, "_digest", "landscape", "*.md")))
    if not landscape:
        add("contract", "_digest/landscape", "-", "landscape layer is empty")
    for p in landscape:
        body = read(p)
        if os.path.basename(p) != "README.md":
            if not re.search(r"^## 一句话", body, re.M):
                add("contract", rel(p), "-", "landscape page has no 一句话 section")
            if not re.search(r"^## 继续阅读", body, re.M):
                add("contract", rel(p), "-", "landscape page has no 继续阅读 section")
        if not re.search(r"^## 来源", body, re.M):
            add("contract", rel(p), "-", "landscape page has no 来源 section")

    # Outside the landscape layer and the change log, no page may carry a bare
    # external URL: keeping them in one registry is what stops link rot from
    # spreading across the trees.
    for p in doc_files():
        r = rel(p)
        if r.startswith("_digest/landscape/") or "/_change_log/" in r:
            continue
        fenced = False
        for i, line in enumerate(read(p).splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            # Bare URLs in prose are the thing being banished; a markdown link
            # to a named upstream surface (repo, schema site) is not a source.
            stripped = re.sub(r"`[^`]*`", "", LINK.sub("", line))
            if re.search(r"https?://", stripped):
                add("cross", r, i, "external URL outside _digest/landscape/ and _change_log/")

    # Every numbered FAQ directory must appear in the FAQ index, with no gaps.
    faq_dirs = sorted(
        d for d in glob.glob(os.path.join(ROOT, "_faq_on_digest", "[0-9][0-9]_*"))
        if os.path.isdir(d)
    )
    faq_index = read(os.path.join(ROOT, "_faq_on_digest", "README.md"))
    nums = [int(os.path.basename(d)[:2]) for d in faq_dirs]
    if nums and nums != list(range(1, len(nums) + 1)):
        add("cross", "_faq_on_digest/README.md", "-", f"FAQ numbering has gaps or duplicates: {nums}")
    for d in faq_dirs:
        name = os.path.basename(d)
        if name not in faq_index:
            add("cross", f"_faq_on_digest/{name}", "-", "FAQ entry is not listed in _faq_on_digest/README.md")

    # Only one page may hold the playbook selection table. Two copies drift.
    titles = ["Investigation","Bug fix","Perf issue","Hillclimb","Runtime forensics",
              "Trace forensics","Feature","Refactoring","Prototype","Visual parity",
              "Eval","Babysit","Shipping","Autonomous run","Orchestrate",
              "Autopilot-full","Autopilot-stack","Session pickup","Pause safely"]
    holders = []
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        cells = set()
        for line in read(p).splitlines():
            if line.startswith("|"):
                for c in line.strip("|").split("|"):
                    cells.add(c.strip().strip("*` "))
        # A selection table lists most of them; an analysis table cites a few.
        if len(cells & set(titles)) >= 12:
            holders.append(rel(p))
    if len(holders) > 1:
        add("cross", holders[0], "-", f"playbook selection table appears in {holders}")

    # Playbook shape counts: how many carry "You own", "Reply", or both.
    pb_files = glob.glob(os.path.join(ROOT, "skills/poteto-mode/playbooks/*.md"))
    pb_text = {f: read(f) for f in pb_files}
    shape = {
        "youown": sum("You own" in t for t in pb_text.values()),
        "reply": sum("**Reply:**" in t for t in pb_text.values()),
        "both": sum("You own" in t and "**Reply:**" in t for t in pb_text.values()),
        "total": len(pb_files),
    }
    opens_pr = sum("Opening a PR" in t for t in pb_text.values())
    shape["opens_pr"] = opens_pr
    shape_rx = [
        (r"(\d+)\s*个以\s*`You own", "youown", "playbooks with a You own line"),
        (r"(\d+)\s*个以\s*`\*\*Reply", "reply", "playbooks with a Reply line"),
        (r"(\d+)\s*份(?:是|都是)同一个骨架", "both", "playbooks with both"),

    ]
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for rx, key, label in shape_rx:
                for m in re.finditer(rx, line):
                    n = next((int(g) for g in m.groups() if g), None)
                    if n is not None and n != shape[key]:
                        add("facts", rel(p), i, f"'{m.group(0).strip()}' but {shape[key]} {label}")
            # "23 份里只有 9 份以 Run Opening a PR 收尾" -> the number nearest the verb wins.
            if "Opening a PR" in line and "份" in line:
                head = line[: line.index("Opening a PR")]
                nums = re.findall(r"(\d+)\s*份", head)
                if nums and int(nums[-1]) != shape["opens_pr"]:
                    add("facts", rel(p), i,
                        f"claims {nums[-1]} playbooks end in Opening a PR, source has {shape['opens_pr']}")

    # The set of skills carrying an "Other harnesses" spawn-mapping paragraph is a
    # source fact. Docs that enumerate it must list exactly that set.
    spawn_map = set()
    for d in glob.glob(os.path.join(ROOT, "skills", "*")):
        body = read(os.path.join(d, "SKILL.md"))
        for para in re.split(r"\n\s*\n", body):
            if "Other harnesses" in para and "subagent tool" in para:
                spawn_map.add(os.path.basename(d))
    map_re = re.compile(
        r"((?:`[a-z][a-z\-]*`[、，, ]*){3,})(?:各自的?|各写|三个|五个|六个)?[^\n]{0,20}Other harnesses"
    )
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for m in map_re.finditer(line):
                named = set(re.findall(r"`([a-z][a-z\-]*)`", m.group(1)))
                named &= {os.path.basename(d) for d in glob.glob(os.path.join(ROOT, "skills", "*"))}
                if named and named != spawn_map:
                    add("facts", rel(p), i,
                        f"harness spawn-map set {sorted(named)} but source has {sorted(spawn_map)}")
            # A count stated next to the phrase must match too.
            for m in re.finditer(r"([一二三四五六七八九十\d]+)\s*个 skill[^\n]{0,12}Other harnesses", line):
                n = m.group(1)
                cn = {"一":1,"二":2,"三":3,"四":4,"五":5,"六":6,"七":7,"八":8,"九":9,"十":10}
                val = cn.get(n) if n in cn else (int(n) if n.isdigit() else None)
                if val is not None and val != len(spawn_map):
                    add("facts", rel(p), i, f"'{m.group(0).strip()}' says {val} skills with Other harnesses, source has {len(spawn_map)}")

    # role names quoted as `x` or in the role table must appear in setup-pstack.
    role_re = re.compile(r"`([a-z][a-z ,'\-]+)`")
    for p in doc_files():
        for i, line in enumerate(read(p).splitlines(), 1):
            if "| `" in line or re.search(r"role line|角色行|面板角色", line):
                for m in role_re.finditer(line):
                    name = m.group(1)
                    if "," not in name and " " not in name:
                        continue
                    if name in known_slugs or name in source:
                        continue
                    # only flag names that look like roles (contain a known role word)
                    if re.search(r"runners|reviewers|workers|judge|explainer|investigators|synthesizer|tooling|explorer|prose|hardest", name):
                        add("facts", rel(p), i, f"unknown role '{name}'")


# ---------------------------------------------------------------- 6. contract
SKILL_PAGE_REQUIRED = ["一句话", "它解决什么", "核心机制", "设计意图", "依赖关系", "使用边界", "关键洞察"]
# MAINTAINING.md 的页面契约: 系统页与机制页都固定回答这四件事.
SYSTEM_PAGE_REQUIRED = ["一句话", "边界", "关键洞察", "源码"]
PATTERN_PAGE_REQUIRED = ["代价", "关键洞察"]
# A mechanism page may call its cost section 代价; a system page may call the same idea 边界.
COST_HEADINGS = {"边界", "代价", "使用边界"}
INDEX_PAGES = {"README.md"}
FAQ_ANSWERS_REQUIRED = ["直接回答", "继续阅读"]


def headings(p: str) -> list[str]:
    return [re.sub(r"^#+\s*", "", l).strip() for l in read(p).splitlines() if l.startswith("## ")]


def check_contract() -> None:
    for p in doc_files():
        r = rel(p)
        hs = headings(p)
        if r.startswith("_digest/skills/") and not r.endswith("README.md"):
            missing = [h for h in SKILL_PAGE_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"skill page missing sections {missing}")
        if r.startswith("_digest/system/") and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in SYSTEM_PAGE_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"system page missing sections {missing}")
        if r.startswith(("_digest/playbooks/", "_digest/principles/")) and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in PATTERN_PAGE_REQUIRED if h not in hs]
            if not COST_HEADINGS & set(hs):
                missing.append("代价/边界")
            if missing:
                add("contract", r, "-", f"deep page missing sections {missing}")
        if r.startswith("_digest/patterns/") and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in PATTERN_PAGE_REQUIRED if h not in hs]
            if not COST_HEADINGS & set(hs):
                missing.append("代价/边界")
            if missing:
                add("contract", r, "-", f"pattern page missing sections {missing}")
        if "_change_log/" in r and os.path.basename(p) == "0001-baseline.md":
            continue
        if r.startswith("_faq_on_digest/") and r.endswith("answer.md"):
            missing = [h for h in FAQ_ANSWERS_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"FAQ answer missing sections {missing}")


# ---------------------------------------------------------------- 7. terms
def banned_terms() -> str:
    style = read(os.path.join(ROOT, "_handbook_for_agent_engineering", "STYLE.md"))
    m = re.search(r"## 禁止的术语（不再使用）\n\n(.+?)\n\n", style, re.S)
    if not m:
        return ""
    terms = [t.strip() for t in m.group(1).split("、") if t.strip()]
    # "控制面（用于父 agent 的委派控制时）" should ban the term itself, not the gloss.
    terms = [re.sub(r"（[^）]*）", "", t).strip() for t in terms]
    terms = [t for t in terms if len(t) >= 2]
    # Hyphen/space variants ("promise to evidence map" vs "promise-to-evidence map").
    pats = [r"[- ]".join(re.escape(w) for w in t.replace("-", " ").split()) for t in terms]
    return "|".join(pats)


def check_terms() -> None:
    pat = banned_terms()
    if not pat:
        add("terms", "STYLE.md", "-", "cannot parse banned-term list")
        return
    rx = re.compile(pat, re.I)
    for p in doc_files():
        if os.path.basename(p) == "STYLE.md":
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            for m in rx.finditer(line):
                # Quoting a banned term inside corner brackets or next to a source
                # pointer is discussing it, not adopting it.
                around = line[max(0, m.start() - 1) : m.end() + 1]
                near_src = re.search(r"skills/|playbooks/|SKILL\.md|源码|原话", line)
                if around.startswith("「") or around.endswith("」") or near_src:
                    continue
                add("terms", rel(p), i, f"banned term '{m.group(0)}'")


# ---------------------------------------------------------------- 8. cross
ENTRY_PAGES = {
    "_handbook_for_agent_engineering/README.md",
    "_handbook_for_agent_engineering/tutorial/README.md",
    "_handbook_for_agent_engineering/manual/README.md",
    "_handbook_for_agent_engineering/tutorial/after-tutorial.md",
}


def check_orphans() -> None:
    """Every digest page outside an index must be reachable by a relative link."""
    linked: set[str] = set()
    for p in doc_files():
        for m in LINK.finditer(read(p)):
            t = m.group(1).split("#")[0]
            if t.endswith(".md"):
                linked.add(os.path.normpath(os.path.join(os.path.dirname(p), t)))
    for p in doc_files():
        r = rel(p)
        if not r.startswith("_digest/") or os.path.basename(p) == "README.md":
            continue
        if os.path.normpath(p) not in linked:
            add("cross", r, "-", "digest page is not linked from anywhere")


def check_cross() -> None:
    for p in doc_files():
        r = rel(p)
        if r in ENTRY_PAGES and not relinks(read(p)):
            add("cross", r, "-", "entry page has no link into _digest or _faq_on_digest")


def relinks(text: str) -> bool:
    return bool(re.search(r"\]\([^)]*_digest/", text) or re.search(r"\]\([^)]*_faq_on_digest/", text))


# ---------------------------------------------------------------- 9. coverage
def index_links(page: str, pattern: str) -> set[str]:
    return set(re.findall(pattern, read(os.path.join(ROOT, page))))


def check_coverage() -> None:
    """Upstream artifacts and the pages or index rows that interpret them must agree."""
    skill_dirs = {
        os.path.basename(p.rstrip(os.sep))
        for p in glob.glob(os.path.join(ROOT, "skills", "*", ""))
        if os.path.isdir(p) and not os.path.basename(p.rstrip(os.sep)).startswith("principle-")
    }
    skill_pages = {
        os.path.splitext(os.path.basename(p))[0]
        for p in glob.glob(os.path.join(ROOT, "_digest", "skills", "*.md"))
        if os.path.basename(p) != "README.md"
    }
    for name in sorted(skill_dirs - skill_pages):
        add("coverage", f"_digest/skills/{name}.md", "-", "upstream non-principle skill has no page")
    for name in sorted(skill_pages - skill_dirs):
        add("coverage", f"_digest/skills/{name}.md", "-", "page has no upstream non-principle skill")

    playbooks = {
        os.path.basename(p)
        for p in glob.glob(os.path.join(ROOT, "skills", "poteto-mode", "playbooks", "*.md"))
    }
    indexed_playbooks = {
        f"{name}.md"
        for name in index_links("_digest/playbooks/README.md", r"playbooks/([a-z0-9-]+)\.md")
    }
    for name in sorted(playbooks - indexed_playbooks):
        add("coverage", "_digest/playbooks/README.md", "-", f"playbook '{name}' missing from index")
    for name in sorted(indexed_playbooks - playbooks):
        add(
            "coverage", "_digest/playbooks/README.md", "-",
            f"index names '{name}', not in skills/poteto-mode/playbooks/",
        )

    principles = {
        os.path.basename(p.rstrip(os.sep))
        for p in glob.glob(os.path.join(ROOT, "skills", "principle-*", ""))
    }
    indexed_principles = index_links("_digest/principles/README.md", r"skills/(principle-[a-z0-9-]+)")
    for name in sorted(principles - indexed_principles):
        add("coverage", "_digest/principles/README.md", "-", f"principle '{name}' missing from index")
    for name in sorted(indexed_principles - principles):
        add("coverage", "_digest/principles/README.md", "-", f"index names '{name}', not in skills/")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--no-git",
        action="store_true",
        help="skip the origin/main guard; exits 2 on success so a skipped guard is never mistaken for a clean run",
    )
    args = ap.parse_args()
    check_guard(args.no_git)
    if args.no_git:
        print("! guard skipped (--no-git): non-underscore paths were NOT compared to origin/main")
    check_links_and_anchors()
    check_counts()
    check_figures()
    check_facts()
    check_contract()
    check_terms()
    check_orphans()
    check_cross()
    check_coverage()
    for f in findings:
        print(f)
    total, principles, model_invoked, playbooks = count_skills()
    print(
        f"\nrepo counts: {total} skills, {principles} principles, "
        f"{total - principles} non-principle, {model_invoked} model-invoked, {playbooks} playbooks"
    )
    print(f"{len(findings)} finding(s)")
    if findings:
        return 1
    return 2 if args.no_git else 0


if __name__ == "__main__":
    sys.exit(main())
