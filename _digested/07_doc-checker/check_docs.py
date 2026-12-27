#!/usr/bin/env python3
"""Consistency checker for the four fork-owned doc trees.

Checks, in order:
  1. guard       non-underscore paths match origin/main
  2. links       every relative link resolves
  3. anchors     every '#fragment' exists in its target (markdown + html id)
  4. counts      skill / principle / playbook / invocation counts quoted in docs
  5. facts       model slugs and role names quoted in docs exist in the source
  6. contract    page section contracts from _digested/MAINTAINING.md & _for_coding_agents/AGENTS.md
  7. terms       handbook banned terms from _handbook_for_agent_engineering/02_hardcore/meta/STYLE.md
  8. cross       handbook links into _digested and _faq_on_digested, plus _for_coding_agents index/pack integrity
  9. coverage    every non-principle skill / playbook / principle has a page or index row
 10. svg         every SVG parses as XML, has no emoji/symbol glyphs, and matches live repo counts
 11. isolation   prose outside a tree must not mirror another tree's inventory (counts, subdirs, page lists)

Usage: python3 _digested/07_doc-checker/check_docs.py [--no-git]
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

import defusedxml.ElementTree as ET

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DOC_ROOTS = [
    "_digested",
    "_faq_on_digested",
    "_handbook_for_agent_engineering",
    "_for_coding_agents",
]

findings: list[str] = []


def add(check: str, path: str, line: int | str, msg: str) -> None:
    findings.append(f"{check} {path}:{line} {msg}")


def rel(p: str) -> str:
    return os.path.relpath(p, ROOT)


def doc_files():
    for root in DOC_ROOTS:
        yield from sorted(glob.glob(os.path.join(ROOT, root, "**", "*.md"), recursive=True))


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
        r = rel(p)
        if "/_change_log/" in r:
            continue
        for i, line in enumerate(read(p).splitlines(), 1):
            if not r.startswith("_for_coding_agents/") or "pstack" in line.lower():
                for pat, key in COUNT_PATTERNS:
                    for m in re.finditer(pat, line):
                        n = int(m.group(1))
                        okay = {expected[key]}
                        if key == "skills" and re.search(r"里|中有|其中", line):
                            # "54 个 skill 里 53 个…" — only inside such a sentence is a
                            # subset count legitimate. A bare "30 个 skill" is not.
                            okay |= {expected["user_invoked"], expected["model_invoked"]}
                        if n not in okay:
                            add("counts", r, i, f"'{m.group(0)}' but repo has {expected[key]} {key}")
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
DIGESTED_FIGURE_SUBDIRS = (
    "01_system-architecture",
    "02_core-mechanisms",
    "03_workflow-playbooks",
    "04_engineering-principles",
    "05_skill-reference",
    "06_comparisons-and-critiques",
    "07_doc-checker",
)
HANDBOOK_TOP_SUBDIRS = {"01_getting_started", "02_hardcore"}


def check_figures() -> None:
    """Every SVG lives in an allowed subdir figures/ home and is referenced from a page."""
    # Each tree disperses its figures right beside the pages that explain them:
    #   - _digested/<subdir>/figures/*.svg
    #   - _faq_on_digested/NN_slug/figures/*.svg
    #   - _handbook_for_agent_engineering/{01_getting_started,02_hardcore}/**/figures/*.svg
    digested_figures = set()
    for sub in DIGESTED_FIGURE_SUBDIRS:
        digested_figures |= set(glob.glob(os.path.join(ROOT, "_digested", sub, "figures", "*.svg")))
    if os.path.isdir(os.path.join(ROOT, "_digested", "figures")):
        add("cross", "_digested/figures", "-", "legacy central _digested/figures/ must be dispersed into topic subdirs")
    faq_figures = set(glob.glob(os.path.join(ROOT, "_faq_on_digested", "*", "figures", "*.svg")))
    handbook_root = os.path.join(ROOT, "_handbook_for_agent_engineering")
    handbook_subdirs = {
        name for name in os.listdir(handbook_root)
        if os.path.isdir(os.path.join(handbook_root, name)) and not name.startswith(".")
    }
    if handbook_subdirs != HANDBOOK_TOP_SUBDIRS:
        add(
            "cross", "_handbook_for_agent_engineering", "-",
            f"handbook top-level subdirs must be exactly {sorted(HANDBOOK_TOP_SUBDIRS)}, got {sorted(handbook_subdirs)}",
        )
    handbook_figures = set()
    for top in HANDBOOK_TOP_SUBDIRS:
        handbook_figures |= set(glob.glob(os.path.join(handbook_root, top, "**", "figures", "*.svg"), recursive=True))
    figures = digested_figures | faq_figures | handbook_figures
    # Also catch any stray SVG living anywhere outside allowed homes.
    all_svgs = set()
    for root in DOC_ROOTS:
        all_svgs |= set(glob.glob(os.path.join(ROOT, root, "**", "*.svg"), recursive=True))
    for p in sorted(all_svgs - figures):
        add("cross", rel(p), "-", "SVG is outside the allowed subdir figures/ directories")
    referenced: set[str] = set()
    for p in doc_files():
        for m in LINK.finditer(read(p)):
            target = m.group(1).split("#")[0]
            if not target.lower().endswith(".svg"):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(p), unquote(target)))
            referenced.add(resolved)
            if os.path.exists(resolved) and resolved not in figures:
                add("cross", rel(p), "-", f"SVG '{target}' is outside the allowed figures/ directories")
    for p in sorted(figures - referenced):
        add("cross", rel(p), "-", "figure is not referenced by any page")
    for p in sorted(faq_figures):
        r = rel(p)
        if not re.fullmatch(r"_faq_on_digested/\d\d_[^/]+/figures/[^/]+\.svg", r):
            add("cross", r, "-", "FAQ figure must live at _faq_on_digested/NN_slug/figures/")


# ---------------------------------------------------------------- 4c. svg
SVG_SYMBOL_RE = re.compile(r"[\u2600-\u27BF\U0001F300-\U0001FAFF]")
SVG_SINGLE_PB_CTX = re.compile(r"(?:匹配|选|只用|用|单|那|这|每)\s*$")


def check_svg_contents() -> None:
    """Validate every SVG parses as XML, uses vector icons (no emoji glyphs), and matches live counts."""
    total, principles, model_invoked, playbooks = count_skills()
    expected = {
        "skills": total,
        "nonprinciple": total - principles,
        "principles": principles,
        "playbooks": playbooks,
        "model_invoked": model_invoked,
        "user_invoked": total - model_invoked,
    }
    svgs = []
    for root_dir in DOC_ROOTS:
        svgs.extend(sorted(glob.glob(os.path.join(ROOT, root_dir, "**", "*.svg"), recursive=True)))
    for p in svgs:
        r = rel(p)
        try:
            tree = ET.parse(p)
        except ET.ParseError as e:
            add("svg", r, "-", f"invalid XML: {e}")
            continue
        root = tree.getroot() if tree is not None else None
        if root is None:
            add("svg", r, "-", "invalid XML: missing root element")
            continue
        scan_svg_symbol_lines(r, read(p))
        scan_svg_text_counts(r, root, expected)


def scan_svg_symbol_lines(r: str, text: str) -> None:
    """Flag disallowed Unicode symbol glyphs in SVG source lines (vector icons only)."""
    for i, line in enumerate(text.splitlines(), 1):
        sym = SVG_SYMBOL_RE.search(line)
        if sym:
            add("svg", r, i, f"disallowed Unicode symbol '{sym.group(0)}' (use inline SVG vector icon)")


def scan_svg_text_counts(r: str, root, expected: dict[str, int]) -> None:
    """Inspect visible SVG text nodes for stale repo counts."""
    total = expected["skills"]
    model_invoked = expected["model_invoked"]
    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if tag not in ("text", "tspan"):
            continue
        s = (elem.text or "").strip()
        if not s:
            continue
        for m in re.finditer(r"(\d+)\s*(?:份|个|条)?\s*(?:playbooks?\b|流程)", s, re.I):
            n = int(m.group(1))
            ctx = s[: m.start()]
            if n == 1 and SVG_SINGLE_PB_CTX.search(ctx):
                continue
            if n != expected["playbooks"]:
                add("svg", r, "-", f"stale playbook count '{m.group(0)}' (repo has {expected['playbooks']})")
        for m in re.finditer(r"(\d+)\s*(?:个|条)?\s*(?:principles?\b|原则|词汇)", s, re.I):
            n = int(m.group(1))
            if n == 1 and re.search(r"(?:用|每|任一|单|那|这)\s*$", s[: m.start()]):
                continue
            if n != expected["principles"]:
                add("svg", r, "-", f"stale principle count '{m.group(0)}' (repo has {expected['principles']})")
        for m in re.finditer(r"(\d+)\s*(?:个)?\s*skills?\b", s, re.I):
            n = int(m.group(1))
            okay = {expected["skills"], expected["nonprinciple"]}
            if n == 1 and re.search(r"(?:用|每|单|只|唯一|那|这|1)\s*$", s[: m.start()]):
                continue
            if re.search(r"里|中有|其中|禁用|仅人|手动|自动", s):
                okay |= {expected["user_invoked"], expected["model_invoked"]}
            if n not in okay:
                add("svg", r, "-", f"stale skill count '{m.group(0)}' (repo has {expected['skills']})")
        for m in re.finditer(r"(?<![\w.])(\d+)\s*/\s*(\d+)(?![\w.])", s):
            n, d = int(m.group(1)), int(m.group(2))
            if d == total and n not in (model_invoked, total - model_invoked):
                add("svg", r, "-", f"invalid fraction '{m.group(0)}' for {total} skills")


# ---------------------------------------------------------------- 5. facts
def check_facts() -> None:
    setup = read(os.path.join(ROOT, "skills/setup-pstack/SKILL.md"))
    source = setup + "\n" + repo_text(["skills/*/SKILL.md", "skills/*/references/*.md"])
    known_slugs = set(re.findall(r"\b(?:claude|grok|gemini)-[a-z0-9.\-]+", setup))
    # Slugs the setup budget table produces (e.g. `small` turns the default into medium).
    families = sorted({re.sub(r"-(?:xhigh|high|medium|low|max)(?:-fast)?$", "", s) for s in list(known_slugs)})
    for fam in families:
        for effort in ("max", "xhigh", "high", "medium", "low"):
            known_slugs.add(f"{fam}-{effort}")
            known_slugs.add(f"{fam}-{effort}-fast")
    # Strict set: only slugs that actually appear in the plugin sources.
    strict_slugs = set(re.findall(r"\b(?:claude|grok|gemini)-[a-z0-9.\-]+", source))
    slug_re = re.compile(r"`((?:claude|grok|gemini)-[a-z0-9.\-]+)`")
    # Unbackticked slugs (settings-file examples inside fenced blocks) must also be real.
    bare_slug_re = re.compile(r"(?<![\w`])((?=(?:[a-z0-9.\-]*\d))((?:claude|grok|gemini)-[a-z0-9.\-]+))(?![\w`])")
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
            if got.startswith(("claude-", "grok-", "gemini-")):
                got_list = [x.strip() for x in got.split(",")]
                exp_list = [x.strip() for x in expected.split(",")]
                if got_list != exp_list and got not in exp_list:
                    add("facts", rel(p), i, f"role '{role}' is {got} here, setup-pstack says {expected}")
            elif "," in expected and got not in {"opus + grok", "两者", "opus、grok"}:
                # a list role written as prose should still name both families or say so
                if not ("opus" in got and "grok" in got):
                    add("facts", rel(p), i, f"list role '{role}' should describe {expected}, got '{got}'")
            elif "," not in expected and got != expected:
                add("facts", rel(p), i, f"role '{role}' is {got} here, setup-pstack says {expected}")

    # Every 01_system-architecture/ and 02_core-mechanisms/ page must explain WHY the thing exists,
    # either in place or by linking a page that does.
    why_re = re.compile(r"^## .*(为什么|背后的)", re.M)
    why_pages = {os.path.normpath(p) for p in doc_files() if why_re.search(read(p))}
    for p in doc_files():
        r = rel(p)
        if not r.startswith(("_digested/01_system-architecture/", "_digested/02_core-mechanisms/")):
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
    for p in sorted(glob.glob(os.path.join(ROOT, "_handbook_for_agent_engineering", "02_hardcore", "manual", "*.md"))):
        if os.path.basename(p) in {"README.md"}:
            continue
        body = read(p)
        if not re.search(r"^## 背后的判断", body, re.M):
            add("contract", rel(p), "-", "manual chapter has no 背后的判断 section")
        if not re.search(r"^## 代价与边界", body, re.M):
            add("contract", rel(p), "-", "manual chapter has no 代价与边界 section")
        for needle in ("### 它不解决什么", "## 源码"):
            if needle not in body:
                add("contract", rel(p), "-", f"manual chapter has no '{needle.strip('# ')}' section")

    # 06_comparisons-and-critiques/ is the only tree allowed to describe pstack's design in the
    # abstract without a source anchor. It still has to answer four things.
    landscape = sorted(glob.glob(os.path.join(ROOT, "_digested", "06_comparisons-and-critiques", "*.md")))
    if not landscape:
        add("contract", "_digested/06_comparisons-and-critiques", "-", "comparisons-and-critiques layer is empty")
    for p in landscape:
        body = read(p)
        if os.path.basename(p) != "README.md":
            if not re.search(r"^## 一句话", body, re.M):
                add("contract", rel(p), "-", "comparisons page has no 一句话 section")
            if not re.search(r"^## 继续阅读", body, re.M):
                add("contract", rel(p), "-", "comparisons page has no 继续阅读 section")
        if not re.search(r"^## 来源", body, re.M):
            add("contract", rel(p), "-", "comparisons page has no 来源 section")

    # Outside 06_comparisons-and-critiques/ and _change_log/, no page may carry a bare
    # external URL: keeping them in one registry is what stops link rot from
    # spreading across the trees.
    for p in doc_files():
        r = rel(p)
        if r.startswith("_digested/06_comparisons-and-critiques/") or "/_change_log/" in r:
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
                add("cross", r, i, "external URL outside _digested/06_comparisons-and-critiques/ and _change_log/")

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

    # The mirror's harness mapping is centralized in poteto-mode's Harness section.
    # That section is the one place that maps Cursor's names to another harness.
    mode_body = read(os.path.join(ROOT, "skills/poteto-mode/SKILL.md"))
    harness = re.search(r"^## Harness\n(.*?)(?=^## |\Z)", mode_body, re.S | re.M)
    required = ["Subagents", "Model settings", "Transcripts", "Skill folders"]
    if not harness or any(k not in harness.group(1) for k in required):
        add("facts", "skills/poteto-mode/SKILL.md", "-",
            "mirror Harness section is missing or incomplete")

    # role names quoted as `x` or in the role table must appear in setup-pstack.
    role_re = re.compile(r"`([a-z][a-z ,'\-]+)`")
    for p in doc_files():
        if "/_change_log/" in rel(p):
            continue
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
FAQ_QUESTIONS_REQUIRED = ["问题要解决什么"]


def headings(p: str) -> list[str]:
    return [re.sub(r"^#+\s*", "", line).strip() for line in read(p).splitlines() if line.startswith("## ")]


SKILL_DEEP_PAGES = {"why-skills.md"}


def check_contract() -> None:
    for p in doc_files():
        r = rel(p)
        hs = headings(p)
        if r.startswith("_digested/05_skill-reference/") and not r.endswith("README.md"):
            if os.path.basename(p) in SKILL_DEEP_PAGES:
                missing = [h for h in PATTERN_PAGE_REQUIRED if h not in hs]
                if not COST_HEADINGS & set(hs):
                    missing.append("代价/边界")
                if missing:
                    add("contract", r, "-", f"deep page missing sections {missing}")
            else:
                missing = [h for h in SKILL_PAGE_REQUIRED if h not in hs]
                if missing:
                    add("contract", r, "-", f"skill page missing sections {missing}")
        if r.startswith("_digested/01_system-architecture/") and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in SYSTEM_PAGE_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"system page missing sections {missing}")
        if r.startswith(("_digested/03_workflow-playbooks/", "_digested/04_engineering-principles/")) and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in PATTERN_PAGE_REQUIRED if h not in hs]
            if not COST_HEADINGS & set(hs):
                missing.append("代价/边界")
            if missing:
                add("contract", r, "-", f"deep page missing sections {missing}")
        if r.startswith("_digested/02_core-mechanisms/") and os.path.basename(p) not in INDEX_PAGES:
            missing = [h for h in PATTERN_PAGE_REQUIRED if h not in hs]
            if not COST_HEADINGS & set(hs):
                missing.append("代价/边界")
            if missing:
                add("contract", r, "-", f"pattern page missing sections {missing}")
        if "_change_log/" in r and os.path.basename(p) == "0001-baseline.md":
            continue
        if r.startswith("_faq_on_digested/") and r.endswith("answer.md"):
            missing = [h for h in FAQ_ANSWERS_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"FAQ answer missing sections {missing}")
        if r.startswith("_faq_on_digested/") and r.endswith("question.md"):
            missing = [h for h in FAQ_QUESTIONS_REQUIRED if h not in hs]
            if missing:
                add("contract", r, "-", f"FAQ question missing sections {missing}")


# ---------------------------------------------------------------- 7. terms
def banned_terms() -> str:
    style = read(os.path.join(ROOT, "_handbook_for_agent_engineering", "02_hardcore", "meta", "STYLE.md"))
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
    "_handbook_for_agent_engineering/01_getting_started/README.md",
    "_handbook_for_agent_engineering/01_getting_started/tutorial/README.md",
    "_handbook_for_agent_engineering/02_hardcore/README.md",
    "_handbook_for_agent_engineering/02_hardcore/manual/README.md",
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
        if not r.startswith("_digested/") or os.path.basename(p) == "README.md":
            continue
        if os.path.normpath(p) not in linked:
            add("cross", r, "-", "digest page is not linked from anywhere")


def check_cross() -> None:
    for p in doc_files():
        r = rel(p)
        if r in ENTRY_PAGES and not relinks(read(p)):
            add("cross", r, "-", "entry page has no link into _digested or _faq_on_digested")

    # Every numbered FAQ directory must appear in the FAQ index, with no gaps.
    faq_dirs = sorted(
        d for d in glob.glob(os.path.join(ROOT, "_faq_on_digested", "[0-9][0-9]_*"))
        if os.path.isdir(d)
    )
    faq_index = read(os.path.join(ROOT, "_faq_on_digested", "README.md"))
    nums = [int(os.path.basename(d)[:2]) for d in faq_dirs]
    if nums and nums != list(range(1, len(nums) + 1)):
        add("cross", "_faq_on_digested/README.md", "-", f"FAQ numbering has gaps or duplicates: {nums}")
    for d in faq_dirs:
        name = os.path.basename(d)
        if name not in faq_index:
            add("cross", f"_faq_on_digested/{name}", "-", "FAQ entry is not listed in _faq_on_digested/README.md")

    check_for_coding_agents()


FCA_PACK_FILES = ("README.md", "BRIEF.md", "ideas-and-source-map.md")
FCA_AGENTS_MAX_LINES = 50
FCA_AGENTS_MAX_CHARS = 3500
FCA_PACK_DIR_RE = re.compile(r"^\d\d-[a-z0-9-]+$")
FCA_UPSTREAM_RE = re.compile(r"^https://github\.com/cursor/plugins/(?:blob|tree)/main/pstack/([^#\s]+)")


def non_fenced_lines(text: str):
    fenced = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            yield i, line


def parsed_md_links(p: str) -> tuple[set[str], list[tuple[int, str]]]:
    """Return (resolved local targets, [(line_no, external_url)]) outside code fences."""
    local_targets: set[str] = set()
    ext_urls: list[tuple[int, str]] = []
    base_dir = os.path.dirname(p)
    for ln, line in non_fenced_lines(read(p)):
        for m in LINK.finditer(line):
            raw = m.group(1)
            if "<" in raw or "{" in raw:
                continue
            if raw.startswith(("http://", "https://", "mailto:")):
                ext_urls.append((ln, raw))
                continue
            path = unquote(raw.partition("#")[0])
            if not path:
                continue
            local_targets.add(os.path.normpath(os.path.join(base_dir, path)))
    return local_targets, ext_urls


def check_for_coding_agents() -> None:
    """Validate _for_coding_agents/ portability, self-containment, gate card, pack layout, and upstream URLs."""
    fca_root = os.path.join(ROOT, "_for_coding_agents")
    if not os.path.isdir(fca_root):
        return
    agents_path = os.path.join(fca_root, "AGENTS.md")
    readme_path = os.path.join(fca_root, "README.md")
    if not os.path.isfile(agents_path):
        add("contract", "_for_coding_agents/AGENTS.md", "-", "missing thin gate card AGENTS.md")
    else:
        agents_text = read(agents_path)
        line_count = len(agents_text.splitlines())
        char_count = len(agents_text)
        if line_count > FCA_AGENTS_MAX_LINES:
            add("contract", "_for_coding_agents/AGENTS.md", "-", f"{line_count} lines exceeds limit {FCA_AGENTS_MAX_LINES}")
        if char_count > FCA_AGENTS_MAX_CHARS:
            add("contract", "_for_coding_agents/AGENTS.md", "-", f"{char_count} chars exceeds limit {FCA_AGENTS_MAX_CHARS}")
    if not os.path.isfile(readme_path):
        add("contract", "_for_coding_agents/README.md", "-", "missing root router README.md")
        root_links: set[str] = set()
    else:
        root_links, _ = parsed_md_links(readme_path)

    # Whitelist top-level entries inside _for_coding_agents/ so stray files/dirs cannot slip past.
    pack_dirs: list[str] = []
    for entry in sorted(os.listdir(fca_root)):
        if entry.startswith("."):
            continue
        full = os.path.join(fca_root, entry)
        if entry in {"README.md", "AGENTS.md"} and os.path.isfile(full):
            continue
        if entry == "focused-briefs" and os.path.isdir(full):
            continue
        if os.path.isdir(full) and FCA_PACK_DIR_RE.fullmatch(entry):
            pack_dirs.append(full)
            continue
        add("contract", f"_for_coding_agents/{entry}", "-", "unexpected top-level entry in _for_coding_agents/")

    # Numbered core packs: 01-<slug>/ .. NN-<slug>/
    nums = [int(os.path.basename(d)[:2]) for d in pack_dirs]
    if nums and nums != list(range(1, len(nums) + 1)):
        add("cross", "_for_coding_agents/README.md", "-", f"pack numbering has gaps or duplicates: {nums}")
    for d in pack_dirs:
        name = os.path.basename(d)
        pack_readme = os.path.join(d, "README.md")
        if os.path.normpath(pack_readme) not in root_links:
            add("cross", f"_for_coding_agents/{name}", "-", "pack README is not linked from _for_coding_agents/README.md")
        required_pack_files = set(FCA_PACK_FILES)
        extra_pack_md: list[str] = []
        for entry in sorted(os.listdir(d)):
            if entry.startswith("."):
                continue
            full = os.path.join(d, entry)
            if not os.path.isfile(full) or not entry.endswith(".md"):
                add("contract", f"_for_coding_agents/{name}/{entry}", "-", "core pack only allows flat .md files")
                continue
            if entry not in required_pack_files:
                extra_pack_md.append(full)
        for req in FCA_PACK_FILES:
            p = os.path.join(d, req)
            if not os.path.isfile(p):
                add("contract", f"_for_coding_agents/{name}/{req}", "-", f"missing required pack file {req}")
        if os.path.isfile(pack_readme):
            pr_links, _ = parsed_md_links(pack_readme)
            for sibling in ("BRIEF.md", "ideas-and-source-map.md"):
                if os.path.normpath(os.path.join(d, sibling)) not in pr_links:
                    add("cross", f"_for_coding_agents/{name}/README.md", "-", f"pack README must link {sibling}")
            for extra in extra_pack_md:
                if os.path.normpath(extra) not in pr_links:
                    add("cross", rel(extra), "-", f"pack deep-dive sheet is not linked from _for_coding_agents/{name}/README.md")

    # focused-briefs/ is required and flat: every non-README .md must be linked in focused-briefs/README.md
    fb_dir = os.path.join(fca_root, "focused-briefs")
    if not os.path.isdir(fb_dir):
        add("contract", "_for_coding_agents/focused-briefs", "-", "missing required focused-briefs/ directory")
    else:
        fb_readme = os.path.join(fb_dir, "README.md")
        if not os.path.isfile(fb_readme):
            add("contract", "_for_coding_agents/focused-briefs/README.md", "-", "missing focused-briefs/README.md")
            fb_links: set[str] = set()
        else:
            fb_links, _ = parsed_md_links(fb_readme)
            if os.path.normpath(fb_readme) not in root_links:
                add("cross", "_for_coding_agents/README.md", "-", "root README must link focused-briefs/README.md")
        for entry in sorted(os.listdir(fb_dir)):
            if entry.startswith("."):
                continue
            full = os.path.join(fb_dir, entry)
            if not os.path.isfile(full) or not entry.endswith(".md"):
                add("contract", f"_for_coding_agents/focused-briefs/{entry}", "-", "focused-briefs/ only allows flat .md files")
                continue
            if entry == "README.md":
                continue
            if os.path.normpath(full) not in fb_links:
                add("cross", rel(full), "-", "focused brief is not linked from _for_coding_agents/focused-briefs/README.md")

    # Agent-native hygiene, copyable portability & section contracts across _for_coding_agents/
    pack_dir_norms = {os.path.normpath(d) for d in pack_dirs}
    for p in sorted(glob.glob(os.path.join(fca_root, "**", "*.md"), recursive=True)):
        r = rel(p)
        base = os.path.basename(p)
        parent_norm = os.path.normpath(os.path.dirname(p))
        text = read(p)
        # Ban YAML frontmatter across the whole tree (including BOM / CRLF variants).
        if text.lstrip("\ufeff").startswith(("---\n", "---\r\n")):
            add("contract", r, 1, "_for_coding_agents/ docs must not carry YAML frontmatter")
        # Ban actual SVG links/embeds and inline <svg> tags outside fenced code blocks.
        for ln, line in non_fenced_lines(text):
            for m in LINK.finditer(line):
                tgt = m.group(1).split("#")[0].lower()
                if tgt.endswith(".svg"):
                    add("contract", r, ln, "agent-facing doc must not link SVG images")
            if re.search(r"<img\b[^>]*\.svg\b|<svg\b", line, re.I):
                add("contract", r, ln, "agent-facing doc must not embed SVG markup")

        local_links, ext_urls = parsed_md_links(p)

        # Verify every upstream cursor/plugins/pstack GitHub URL maps to a real file in this repo.
        has_upstream_source = False
        for ln, url in ext_urls:
            um = FCA_UPSTREAM_RE.match(url)
            if um:
                up_rel = unquote(um.group(1)).rstrip("/")
                if not os.path.exists(os.path.join(ROOT, up_rel)):
                    add("links", r, ln, f"upstream pstack URL points to missing local path '{up_rel}'")
                elif up_rel.startswith(("skills/", "agents/")):
                    has_upstream_source = True

        # Copyable portability:
        #   - Any file inside a numbered pack (01-*/..NN-*/) must keep all local links inside that pack.
        #   - Any standalone focused brief (focused-briefs/<slug>.md) must carry ZERO local links.
        if parent_norm in pack_dir_norms:
            pack_prefix = parent_norm + os.sep
            for tgt in sorted(local_links):
                if not tgt.startswith(pack_prefix):
                    add("contract", r, "-", f"portable pack file has escaping local link '{rel(tgt)}' (use self-contained prose or upstream GitHub URL)")
        elif r.startswith("_for_coding_agents/focused-briefs/") and base != "README.md":
            for tgt in sorted(local_links):
                add("contract", r, "-", f"standalone focused brief must not carry local relative link '{rel(tgt)}' (use self-contained prose or upstream GitHub URL)")

        is_agent_body = (
            (parent_norm in pack_dir_norms and base != "README.md")
            or (r.startswith("_for_coding_agents/focused-briefs/") and base != "README.md")
        )
        if is_agent_body and not has_upstream_source:
            add("contract", r, "-", "agent-facing brief/map must anchor at least one upstream GitHub URL under skills/ or agents/")
        if base == "BRIEF.md":
            hs = headings(p)
            if len(hs) < 4:
                add("contract", r, "-", f"BRIEF.md must carry the 4-part open structure (found {len(hs)} H2 sections)")
        if base == "ideas-and-source-map.md":
            hs = headings(p)
            if not any("Harness" in h or "降级" in h for h in hs):
                add("contract", r, "-", "ideas-and-source-map.md missing cross-Harness degradation section")
            if not any("思考" in h or "追问" in h for h in hs):
                add("contract", r, "-", "ideas-and-source-map.md missing deep thinking / generative questions section")


def relinks(text: str) -> bool:
    return bool(re.search(r"\]\([^)]*_digested/", text) or re.search(r"\]\([^)]*_faq_on_digested/", text))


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
    skill_ref_root = os.path.join(ROOT, "_digested", "05_skill-reference")
    # Every single-skill page must live in a numbered category folder (01_* .. 06_*), not flat at root.
    for p in sorted(glob.glob(os.path.join(skill_ref_root, "*.md"))):
        base = os.path.basename(p)
        if base not in ({"README.md"} | SKILL_DEEP_PAGES):
            add("coverage", rel(p), "-", "single-skill page must live in a 01_*..06_* category subdirectory")
    skill_pages = {
        os.path.splitext(os.path.basename(p))[0]
        for p in glob.glob(os.path.join(skill_ref_root, "0[1-6]_*", "*.md"))
    }
    for name in sorted(skill_dirs - skill_pages):
        add("coverage", f"_digested/05_skill-reference/**/{name}.md", "-", "upstream non-principle skill has no page")
    for name in sorted(skill_pages - skill_dirs):
        add("coverage", f"_digested/05_skill-reference/**/{name}.md", "-", "page has no upstream non-principle skill")

    playbooks = {
        os.path.basename(p)
        for p in glob.glob(os.path.join(ROOT, "skills", "poteto-mode", "playbooks", "*.md"))
    }
    indexed_playbooks = {
        f"{name}.md"
        for name in index_links("_digested/03_workflow-playbooks/README.md", r"playbooks/([a-z0-9-]+)\.md")
    }
    for name in sorted(playbooks - indexed_playbooks):
        add("coverage", "_digested/03_workflow-playbooks/README.md", "-", f"playbook '{name}' missing from index")
    for name in sorted(indexed_playbooks - playbooks):
        add(
            "coverage", "_digested/03_workflow-playbooks/README.md", "-",
            f"index names '{name}', not in skills/poteto-mode/playbooks/",
        )

    principles = {
        os.path.basename(p.rstrip(os.sep))
        for p in glob.glob(os.path.join(ROOT, "skills", "principle-*", ""))
    }
    indexed_principles = index_links("_digested/04_engineering-principles/README.md", r"skills/(principle-[a-z0-9-]+)")
    for name in sorted(principles - indexed_principles):
        add("coverage", "_digested/04_engineering-principles/README.md", "-", f"principle '{name}' missing from index")
    for name in sorted(indexed_principles - principles):
        add("coverage", "_digested/04_engineering-principles/README.md", "-", f"index names '{name}', not in skills/")


# --- 11. isolation: trees point at each other, but never copy each other's facts ---
#
# A change inside one tree (adding a pack, an FAQ entry, re-counting single-skill pages)
# must never force an edit in a foreign tree. Cross-tree *links* stay legal: they are
# validated by the links check, so they cannot rot silently. What rots silently is prose
# that mirrors another tree's inventory: counts, subdirectory lists, page lists. Those
# live only inside their home tree.
TREE_ISOLATION_RULES: list[tuple[str, str, str]] = [
    # (owner tree, kind, prose pattern banned outside that tree)
    ("_for_coding_agents", "concept", r"稳态包|focused[-\s]briefs?"),
    ("_faq_on_digested", "concept", r"高频硬问"),
    ("_faq_on_digested", "count", r"\d+\s*个\s*(?:真实|真|硬)+问题"),
    ("_handbook_for_agent_engineering", "concept", r"01_getting_started|02_hardcore"),
    ("_digested", "count", r"\d+\s*个\s*单\s*skill|\d+\s*个\s*单页"),
]
# Historical records mirror the state of their time by nature; the contract file may name
# concepts (rules must name their subjects) but still may not quote live counts.
ISOLATION_SKIP_PREFIXES = ("_digested/_change_log/",)
ISOLATION_CONCEPT_EXEMPT = ("_digested/MAINTAINING.md",)


def check_tree_isolation() -> None:
    """Flag prose in one tree that mirrors another tree's inventory.

    Link targets are stripped before scanning: a link is a pointer kept honest by the
    links check, while the surrounding prose is where mirrored facts rot unnoticed.
    """
    owner_of = {
        "_faq_on_digested/": "_faq_on_digested",
        "_handbook_for_agent_engineering/": "_handbook_for_agent_engineering",
        "_for_coding_agents/": "_for_coding_agents",
    }
    for p in doc_files():
        r = rel(p)
        if any(r.startswith(s) for s in ISOLATION_SKIP_PREFIXES):
            continue
        owner = "_digested"
        for prefix, name in owner_of.items():
            if r.startswith(prefix):
                owner = name
                break
        prose = re.sub(r"\]\([^)]*\)", "]()", read(p))
        for line_no, line in enumerate(prose.splitlines(), 1):
            for tree, kind, pattern in TREE_ISOLATION_RULES:
                if tree == owner:
                    continue
                if kind == "concept" and r in ISOLATION_CONCEPT_EXEMPT:
                    continue
                m = re.search(pattern, line)
                if m:
                    add(
                        "isolation",
                        r,
                        line_no,
                        f"prose mirrors {tree} inventory (" + kind + " mirror): '"
                        + m.group(0)
                        + "'; describe the role and link instead",
                    )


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
    check_svg_contents()
    check_facts()
    check_contract()
    check_terms()
    check_orphans()
    check_cross()
    check_tree_isolation()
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
