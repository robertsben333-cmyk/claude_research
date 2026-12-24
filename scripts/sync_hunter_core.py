#!/usr/bin/env python3
"""Copy config/hunter-core.md into every live hunter definition, verbatim.

One source, many copies: the harness loads each agent definition as a single file and an
agent cannot include another, so the shared core is written into each definition between
two markers, right after the frontmatter. Edit config/hunter-core.md, never a copy, and
run this script. `--check` exits 1 if any copy has drifted; smoke_test.py runs it.

It also adds `abs_move_pct`, `p_up` and `rejected_candidates` to a definition's output
schema when that schema does not carry them yet, because the core asks for all three.

    python3 scripts/sync_hunter_core.py           # write
    python3 scripts/sync_hunter_core.py --check   # verify, change nothing
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(REPO, "config", "hunter-core.md")
AGENTS = os.path.join(REPO, ".claude", "agents")

# Searchers and judges carry `omitClaudeMd: true` (2026-12-24): the project file used to
# quote outcomes, and hunts of December 2026 cited it as evidence. They work from their own
# definition and the files they are handed. Needs Claude Code 2.1.271 or later.

# Every hunter that runs live, in every region. The corpus hunter is the sealed
# backtest's arm and is left as it was, so archived results stay reproducible.
HUNTERS = [
    "unpriced-hunter.md",
    "unpriced-hunter-uk.md", "unpriced-hunter-de.md", "unpriced-hunter-fr.md",
    "unpriced-hunter-it.md", "unpriced-hunter-es.md", "unpriced-hunter-pl.md",
    "unpriced-hunter-nordic.md",
    "unpriced-hunter-jp.md", "unpriced-hunter-au.md", "unpriced-hunter-ca.md",
    "reversal-hunter.md",
    "unpriced-hunter-ipo.md",
]

# Model variants: a definition generated WHOLE from another one, with only frontmatter
# fields replaced. unpriced-hunter-sonnet is stage E-S (2026-10-01): the US hunt with the
# hunters on Sonnet and everything else unchanged, so the hunter model is the only
# variable. Never hand-edit a variant; edit its source and run this script.
VARIANTS = {
    # stage E-P (2026-10-01): the US hunter on Opus 5.5 as the SEARCHER for a four-model
    # judging panel. Same definition with config/searcher-addendum.md inserted after the
    # core, so the search, the event check, the hard source rule and the output contract
    # stay identical to stage E's hunter.
    "unpriced-searcher.md": ("unpriced-hunter.md", {
        "name": "unpriced-searcher",
        "omitClaudeMd": "true",
        "model": "claude-opus-5-5",
        "description": ("Stage E-P. The unpriced-hunter run as the evidence SEARCHER for a "
                        "four-model judging panel, with the same search and output contract and "
                        "breadth over polish because its own sizes are not used to rank. "
                        "Generated from unpriced-hunter.md plus config/searcher-addendum.md "
                        "by scripts/sync_hunter_core.py; never edit this copy. Give it the "
                        "ticker, the event window and the path to the sealed baseline."),
    }, "searcher-addendum.md"),
    # stage E-PF (2026-10-14, operator's instruction): stage E-P with the searcher on
    # Fable 5.1 instead of Opus 5.5. The same source and the same addendum, so the
    # searcher model is the only thing that differs from stage E-P's searcher.
    "unpriced-searcher-fable.md": ("unpriced-hunter.md", {
        "name": "unpriced-searcher-fable",
        "omitClaudeMd": "true",
        "model": "claude-fable-5-1",
        "description": ("Stage E-PF. The stage E-P searcher, byte for byte, run on Fable 5.1 "
                        "instead of Opus 5.5 so the searcher model is the only thing that "
                        "differs from stage E-P. Generated from unpriced-hunter.md plus "
                        "config/searcher-addendum.md by scripts/sync_hunter_core.py; never "
                        "edit this copy. Give it the ticker, the event window and the path "
                        "to the sealed baseline."),
    }, "searcher-addendum.md"),
    # stage E-P v3b (2026-11-14, operator's instruction): stage E-P's searcher with a
    # second addendum, config/searcher-addendum-v3b.md, written from the review of
    # us-panel.v3 (research/analyses/us-panel-v3-information/): evidence-type tags, an
    # expectations block, mid-quarter statements, the next guide, counterparties before
    # peers. Same model as stage E-P's searcher, so the prompt is the variable.
    "unpriced-searcher-v3b.md": ("unpriced-hunter.md", {
        "name": "unpriced-searcher-v3b",
        "omitClaudeMd": "true",
        "model": "claude-opus-5-5",
        "description": ("Stage E-P v3b. The stage E-P searcher on Opus 5.5 with a second "
                        "addendum that searches for the reaction, not only the quarter, with an "
                        "expectations block, statements made inside the quarter, the next "
                        "guide, counterparties before peers, and an evidence_type on every "
                        "item. Generated from unpriced-hunter.md plus "
                        "config/searcher-addendum.md and config/searcher-addendum-v3b.md by "
                        "scripts/sync_hunter_core.py; never edit this copy. Give it the "
                        "ticker, the event window and the path to the sealed baseline."),
    }, ("searcher-addendum.md", "searcher-addendum-v3b.md")),
    # stage D (2026-10-07): the US hunter as a DEEP researcher on three names a day, with
    # config/deep-addendum.md inserted after the core: key questions frozen before the
    # research, a frozen quick first read as the depth control, a premortem. Bash for curl
    # and arithmetic, maximum effort and up to 400 turns (operator: cost is no constraint). Same event check, source rule and
    # output contract, so its impact_sum sits on stage E's scale.
    "deep-question-researcher.md": ("unpriced-hunter.md", {
        "name": "deep-question-researcher",
        "model": "claude-opus-5-5",
        "tools": "WebSearch, WebFetch, Read, Write, Bash",
        "maxTurns": "400",
        "effort": "max",
        "description": ("Stage D. Researches ONE US company reporting earnings imminently in "
                        "depth. It writes and freezes the 3-6 questions the reaction will turn on, "
                        "freezes a quick first read, researches each question its own way, and "
                        "returns stage E's finding contract plus the questions, the evidence "
                        "and a confidence per question. Generated from unpriced-hunter.md plus "
                        "config/deep-addendum.md by scripts/sync_hunter_core.py; never edit "
                        "this copy. Give it the ticker, the event window, the sealed baseline "
                        "and its sweep row."),
    }, "deep-addendum.md"),
    "unpriced-hunter-sonnet.md": ("unpriced-hunter.md", {
        "name": "unpriced-hunter-sonnet",
        "model": "sonnet",
        "description": ("Stage E-S. The unpriced-hunter, byte for byte, run on Sonnet instead "
                        "of Opus so the hunter model is the only thing that differs from "
                        "stage E. Generated from unpriced-hunter.md by "
                        "scripts/sync_hunter_core.py; never edit this copy. Same contract - "
                        "give it the ticker, the event window and the path to the sealed "
                        "priced-in baseline."),
    }),
}
# Stage E-P judges (2026-10-01): one source, config/panel-judge.md, one definition per
# model, each pinned to a full model ID. Four DIFFERENT models because the measured gain
# came from model diversity: five runs of one model added nothing over one
# (research/analyses/judge-lab/). Never hand-edit a judge; edit the source.
PANEL_SOURCE = os.path.join(REPO, "config", "panel-judge.md")
PANEL_JUDGES = {
    "panel-judge-opus5.md": "claude-opus-5",
    "panel-judge-opus55.md": "claude-opus-5-5",
    "panel-judge-sonnet55.md": "claude-sonnet-5-5",
    "panel-judge-fable51.md": "claude-fable-5-1",
}
PANEL_NOTE = ("<!-- GENERATED from config/panel-judge.md by scripts/sync_hunter_core.py; "
              "edit the source, not this copy -->\n\n")
# The same four models for the non-US stages (EU, J, AU, CA; 2026-10-08, operator's
# instruction). A separate source because each pack names its own market's hunter and
# lessons file, which the E-P judges are not allowed to open; the E-P judges are left
# exactly as they were.
INTL_PANEL_SOURCE = os.path.join(REPO, "config", "panel-judge-intl.md")
INTL_PANEL_JUDGES = {
    "panel-judge-intl-opus5.md": "claude-opus-5",
    "panel-judge-intl-opus55.md": "claude-opus-5-5",
    "panel-judge-intl-sonnet55.md": "claude-sonnet-5-5",
    "panel-judge-intl-fable51.md": "claude-fable-5-1",
}
INTL_PANEL_NOTE = ("<!-- GENERATED from config/panel-judge-intl.md by scripts/sync_hunter_core.py; "
                   "edit the source, not this copy -->\n\n")
# Stage IPO (2026-10-09): the same four models judging the IPO hunter's evidence. Its own
# source because the window is intraday (first trade or open to the same close) and a
# judge left to its earnings habits would size the offer-to-open pop, which the window
# excludes. The E-P and -intl- judges are left exactly as they were.
IPO_PANEL_SOURCE = os.path.join(REPO, "config", "panel-judge-ipo.md")
IPO_PANEL_JUDGES = {
    "panel-judge-ipo-opus5.md": "claude-opus-5",
    "panel-judge-ipo-opus55.md": "claude-opus-5-5",
    "panel-judge-ipo-sonnet55.md": "claude-sonnet-5-5",
    "panel-judge-ipo-fable51.md": "claude-fable-5-1",
}
IPO_PANEL_NOTE = ("<!-- GENERATED from config/panel-judge-ipo.md by scripts/sync_hunter_core.py; "
                  "edit the source, not this copy -->\n\n")
# Stage E-P v3b (2026-11-14): the same four models with a judge brief rewritten from the
# review of us-panel.v3 (a consensus beat is the base case, expectations and the next
# guide first, a three-part forecast recorded beside the numbers). Its own source and
# its own agents, so stage E-P's judges are left exactly as they were.
V3B_PANEL_SOURCE = os.path.join(REPO, "config", "panel-judge-v3b.md")
V3B_PANEL_JUDGES = {
    "panel-judge-v3b-opus5.md": "claude-opus-5",
    "panel-judge-v3b-opus55.md": "claude-opus-5-5",
    "panel-judge-v3b-sonnet55.md": "claude-sonnet-5-5",
    "panel-judge-v3b-fable51.md": "claude-fable-5-1",
}
V3B_PANEL_NOTE = ("<!-- GENERATED from config/panel-judge-v3b.md by scripts/sync_hunter_core.py; "
                  "edit the source, not this copy -->\n\n")


def render_judge(name, model, body, intl=False, ipo=False, v3b=False):
    if v3b:
        desc = ("Stage E-P v3b panel judge on %s. Judges the day's v3b searcher evidence blind, "
                "from a packs file with the searcher's sizes removed, weighing expectations, the "
                "next guide and counterparties ahead of a consensus beat, and returns abs_move_pct, "
                "p_up, a signed impact_sum and a three-part forecast per company. Read and Write "
                "only; one instance per model per day; give it the packs file and the output "
                "path." % model)
    elif ipo:
        desc = ("Stage IPO panel judge on %s. Judges the day's IPO hunter evidence (US debuts "
                "and lock-up expiries, intraday window) blind, from a packs file with the hunters' "
                "sizes removed, and returns abs_move_pct, p_up and a signed impact_sum per company. "
                "Read and Write only; one instance per model per run; give it the packs file and "
                "the output path." % model)
    elif intl:
        desc = ("Non-US panel judge (stages EU, J, AU, CA) on %s. Judges the day's hunter "
                "evidence blind, from a packs file with the hunters' sizes removed, under the "
                "hunter definition and lessons file each pack names, and returns abs_move_pct, "
                "p_up and a signed impact_sum per company. Read and Write only; one instance per "
                "model per run; give it the packs file and the output path." % model)
    else:
        desc = ("Stage E-P panel judge on %s. Judges the day's searcher evidence blind, from a "
                "packs file with the searcher's sizes removed, and returns abs_move_pct, p_up and "
                "a signed impact_sum per company. Read and Write only; one instance per model per "
                "day; give it the packs file and the output path." % model)
    return ("---\nname: %s\ndescription: %s\ntools: Read, Write\nmodel: %s\neffort: high\n"
            "maxTurns: 60\ncolor: cyan\nomitClaudeMd: true\n---\n\n" % (name[:-3], desc, model)) + \
        (V3B_PANEL_NOTE if v3b else IPO_PANEL_NOTE if ipo else INTL_PANEL_NOTE if intl else PANEL_NOTE) \
        + body.strip() + "\n"


VARIANT_NOTE = ("<!-- GENERATED from %s by scripts/sync_hunter_core.py with the frontmatter "
                "above replaced; edit the source, not this copy -->\n\n")


def render_variant(src_text, fields, src_name, addendum=None):
    m = re.match(r"---\n(.*?)\n---\n", src_text, re.S)
    if not m:
        raise SystemExit("no frontmatter in " + src_name)
    lines = []
    for line in m.group(1).split("\n"):
        key = line.split(":", 1)[0]
        lines.append("%s: %s" % (key, fields[key]) if key in fields else line)
    present = {line.split(":", 1)[0] for line in lines}
    lines += ["%s: %s" % (k, v) for k, v in fields.items() if k not in present]
    body = src_text[m.end():].lstrip("\n")
    if addendum:
        if END not in body:
            raise SystemExit("an addendum needs the hunter core in " + src_name)
        pre, post = body.split(END, 1)
        body = pre + END + "\n\n" + addendum.strip() + "\n" + post
    return "---\n" + "\n".join(lines) + "\n---\n\n" + VARIANT_NOTE % src_name + body


BEGIN = "<!-- HUNTER-CORE BEGIN: generated from config/hunter-core.md by scripts/sync_hunter_core.py; edit the source, not this copy -->"
END = "<!-- HUNTER-CORE END -->"

SCHEMA_ADD = {
    "abs_move_pct": '  "abs_move_pct": 0.0,',
    "p_up": '  "p_up": 50,',
    "rejected_candidates": (
        '  "rejected_candidates": [\n'
        '    {\n'
        '      "candidate": "a sourced fact you found and did not file",\n'
        '      "source": "https://...",\n'
        '      "reason": "no_source | outside_window | duplicate | contradicted_by_document",\n'
        '      "detail": "one line: which document, which finding it duplicates, or which date"\n'
        '    }\n'
        '  ],'),
}


def render(text, core):
    block = BEGIN + "\n\n" + core.strip() + "\n\n" + END + "\n"
    if BEGIN in text:
        pre, rest = text.split(BEGIN, 1)
        _, post = rest.split(END, 1)
        text = pre + block + "\n" + post.lstrip("\n")
    else:
        m = re.match(r"(---\n.*?\n---\n)", text, re.S)
        if not m:
            raise SystemExit("no frontmatter in a hunter definition")
        text = m.group(1) + "\n" + block + "\n" + text[m.end():].lstrip("\n")
    # The output schema: add what the core asks for, after the
    # searched_and_found_nothing line of the first JSON block.
    anchor = re.search(r'^  "searched_and_found_nothing":.*$', text, re.M)
    if anchor:
        adds = [v for k, v in SCHEMA_ADD.items() if '"%s"' % k not in text.split(END, 1)[1]]
        if adds:
            text = text[:anchor.end()] + "\n" + "\n".join(adds) + text[anchor.end():]
    return text


def main():
    check = "--check" in sys.argv
    core = open(CORE, encoding="utf-8").read()
    drift = []
    for name in HUNTERS:
        path = os.path.join(AGENTS, name)
        old = open(path, encoding="utf-8").read()
        new = render(old, core)
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    for name, spec in VARIANTS.items():
        src, fields = spec[0], spec[1]
        add = None
        if len(spec) > 2:
            # one addendum, or a tuple of them inserted in order (stage E-P v3b)
            names = spec[2] if isinstance(spec[2], tuple) else (spec[2],)
            add = "\n\n".join(open(os.path.join(REPO, "config", n), encoding="utf-8").read().strip()
                               for n in names)
        path = os.path.join(AGENTS, name)
        src_text = open(os.path.join(AGENTS, src), encoding="utf-8").read()
        if src in HUNTERS:
            src_text = render(src_text, core)
        new = render_variant(src_text, fields, src, add)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    body = open(PANEL_SOURCE, encoding="utf-8").read()
    for name, model in PANEL_JUDGES.items():
        path = os.path.join(AGENTS, name)
        new = render_judge(name, model, body)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    body = open(INTL_PANEL_SOURCE, encoding="utf-8").read()
    for name, model in INTL_PANEL_JUDGES.items():
        path = os.path.join(AGENTS, name)
        new = render_judge(name, model, body, intl=True)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    body = open(IPO_PANEL_SOURCE, encoding="utf-8").read()
    for name, model in IPO_PANEL_JUDGES.items():
        path = os.path.join(AGENTS, name)
        new = render_judge(name, model, body, ipo=True)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    body = open(V3B_PANEL_SOURCE, encoding="utf-8").read()
    for name, model in V3B_PANEL_JUDGES.items():
        path = os.path.join(AGENTS, name)
        new = render_judge(name, model, body, v3b=True)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if new != old:
            drift.append(name)
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    if check:
        if drift:
            print("hunter core out of date in: " + ", ".join(drift))
            sys.exit(1)
        print("hunter core current in all %d hunters, %d variants and %d panel judges"
              % (len(HUNTERS), len(VARIANTS), len(PANEL_JUDGES) + len(INTL_PANEL_JUDGES) + len(IPO_PANEL_JUDGES)
                 + len(V3B_PANEL_JUDGES)))
    else:
        print("updated %d of %d hunters, variants and panel judges"
              % (len(drift), len(HUNTERS) + len(VARIANTS) + len(PANEL_JUDGES) + len(INTL_PANEL_JUDGES) + len(IPO_PANEL_JUDGES)
                 + len(V3B_PANEL_JUDGES)))


if __name__ == "__main__":
    main()
