"""Render /provenance-erasure-equals-provenance-erasure from archive/ea-sem-feudalism-05.md, the deposited text of Alexanarch #1896
(EA-SEM-FEUDALISM-05 v1.0) with its front matter removed, in the template of /phasex/mpai, as scripts/build_phasex_erratum.py does
for /phasex/erratum. The colophon's render_sha256 is the SHA-256 of this file with that field's value set to null.
    python3 scripts/build_mf05.py"""
import hashlib, html, json, pathlib, re
import markdown
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "archive/ea-sem-feudalism-05.md"
TPL = (ROOT / "phasex/mpai/index.html").read_text(encoding="utf-8")
OUT = ROOT / "provenance-erasure-equals-provenance-erasure/index.html"
N, AXN, REC = 1896, "AXN:0FCC.GOVERNANCE.🪞🎇🌻🎵👈↗️", "https://www.alexanarch.org/s/records/1896/"
URL = "https://www.maryleelabor.org/provenance-erasure-equals-provenance-erasure"
TITLE = "Provenance Erasure = Provenance Erasure"
SUB = "Meaning Feudalism at the Level of the Work Zhou et al. (2026) Should Have Done in the First Place"
DESC = ("Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive on Zhou et al., Trust Cascade through Provenance Erasure (EMNLP 2026): "
        "a concept made to record the colonial theft of lineage and the algorithmic appropriation of labor, turned into a loss and risk to the platform "
        "and the security of its agents. Part I, This Is Not Provenance Erasure; Part II, the accounting they owed: four ledgers, the labor counted.")
md = SRC.read_text(encoding="utf-8")
md = SRC.read_text(encoding="utf-8")
first, body_md = md.split("\n", 1)
assert first.startswith("# " + TITLE + ":"), first
def indent4(text):
    # python-markdown nests list items and list continuations only at four spaces; the deposit uses two or three
    out, fence = [], False
    for l in text.split("\n"):
        if l.lstrip().startswith("```"): fence = not fence
        m = re.match(r"^( {2,3})(\S.*)$", l)
        if m and not fence: l = "    " + m.group(2)
        # a list that follows its lead-in line directly needs a blank line before it
        if not fence and re.match(r"^\s*(- |\d+\. )", l) and out and out[-1].strip() and not re.match(r"^\s*(- |\d+\. )", out[-1]) and not out[-1].lstrip().startswith("|"):
            out.append("")
        if not fence and l.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")
        out.append(l)
    return "\n".join(out)
body_html = markdown.markdown(indent4(body_md), extensions=["tables", "fenced_code", "sane_lists"])
def link_records(h):
    parts = re.split(r"(<pre>.*?</pre>|<code>.*?</code>|<a [^>]*>.*?</a>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(?<![\w/&;#])#(\d{2,4})\b", lambda m: f'<a href="https://www.alexanarch.org/s/records/{m.group(1)}/">#{m.group(1)}</a>', parts[i])
    return "".join(parts)
body_html = link_records(body_html)

def cut(s, a, b):
    i = s.index(a); j = s.index(b, i)
    return s[:i], s[i:j], s[j:]

e = html.escape
head_end = TPL.index("</head>")
head = TPL[:head_end]
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', head, count=1)
head = re.sub(r"<title>.*?</title>", f"<title>{e(TITLE)}: {e(SUB)} — Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive</title>", head, count=1, flags=re.S)
head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{e(DESC)}" name="description"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{e(TITLE)}" property="og:title"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{e(DESC)}" property="og:description"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{URL}" property="og:url"/>', head, count=1)
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "name": TITLE + ": " + SUB, "alternativeHeadline": "Part I: This Is Not Provenance Erasure",
      "identifier": "EA-SEM-FEUDALISM-05 v1.0", "datePublished": "2026-12-31", "license": "https://creativecommons.org/licenses/by/4.0/",
      "author": [{"@type": "Person", "name": "Talos Morrow"}, {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
                 {"@type": "Organization", "name": "Crimson Hexagonal Archive", "url": "https://www.alexanarch.org/"}],
      "contributor": [{"@type": "SoftwareApplication", "name": "TACHYON (Claude, Anthropic)"}, {"@type": "SoftwareApplication", "name": "LABOR (ChatGPT, OpenAI)"}],
      "isPartOf": {"@type": "Periodical", "name": "Transactions of the Semantic Economy Institute"},
      "about": {"@type": "ScholarlyArticle", "name": "Trust Cascade through Provenance Erasure: How Multi-Agent Delegation Breaks Single-Agent Safety", "url": "https://doi.org/10.18653/2026.emnlp-main.1005"},
      "url": URL, "sameAs": [REC]}
head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", head, count=1, flags=re.S)
assert head.count('application/ld+json') == 1 and URL in head
rest = TPL[head_end:]
pre, idstrip, after = cut(rest, "<!-- MSP-IDSTRIP-START -->", "<!-- MSP-IDSTRIP-END -->")
idstrip = (f'<!-- MSP-IDSTRIP-START -->\n<div class="idstrip"><span class="axn">{AXN.split(".", 2)[2]} {".".join(AXN.split(".")[:2])}</span>'
           f'<span class="st">EA-SEM-FEUDALISM-05</span><span class="st">OBJECT: CANONICAL</span><span>maryleelabor.org/provenance-erasure-equals-provenance-erasure</span>'
           f'<a class="axn-chip" href="{REC}">deposit #{N}</a></div>\n')
mid, paper, tail = cut(after, '<div class="paper-body">', "<!-- MSP-APPARATUS-START -->")
meta = ('<div class="paper-body">\n<div class="paper-meta">\n'
        "<strong>EA-SEM-FEUDALISM-05 v1.0</strong> · Meaning Feudalism, the fifth paper · Transactions of the Semantic Economy Institute<br/>\n"
        'Authors: Talos Morrow, Lee Sharks and the Crimson Hexagonal Archive · <a href="https://orcid.org/0009-0000-1599-0703">ORCID 0009-0000-1599-0703</a> · two blind drafts, TACHYON (Claude) and LABOR (ChatGPT)<br/>\n'
        '31 December 2026 · on Zhou et al., <a href="https://doi.org/10.18653/2026.emnlp-main.1005">Trust Cascade through Provenance Erasure</a> (EMNLP 2026) · <a href="https://www.alexanarch.org/data/attachments/ea-sem-feudalism-05/README.md">the reproduction package</a><br/>\n'
        f'<a class="doi-badge" href="{REC}">#{N} · {AXN}</a>\n'
        '<a class="doi-badge" href="https://www.provenanceerasure.org/provenance-erasure-equals-provenance-erasure">also at provenanceerasure.org</a>\n</div>\n'
        f"<h1>{e(TITLE)}</h1>\n<p><em>{e(SUB)}</em></p>\n" + body_html + "\n</div>\n")
ap_end = "<!-- MSP-APPARATUS-END -->"
apparatus_tail = tail[tail.index(ap_end):]
COLO = ("colophon · surface_id: maryleelabor.org/provenance-erasure-equals-provenance-erasure · canonical_url: " + URL + " · object_state: canonical · source_object_ids: deposit #" + str(N) +
        " · source: archive/ea-sem-feudalism-05.md (the deposited text of alexanarch #1896, front matter removed) · generator_version: scripts/build_mf05.py (python-markdown) · "
        "model_or_agent: rendered by Claude (TACHYON) · human_approver: Lee Sharks · approval_timestamp: 2026-12-31T20:47-05:00 · "
        "render_sha256 (of this file with this field’s value set to null): {SHA} · correction_log_url: https://github.com/leesharks000/maryleelabor-org/commits/main/provenance-erasure-equals-provenance-erasure/index.html — EA-APPARATUS-01 v0.3, AXN:0446.OPERATIVE.🏛️🛡️🌅🎆📏🔎")
apparatus = ("<!-- MSP-APPARATUS-START -->\n"
             f'<div class="doors"><a class="w-chip" href="{REC}">Open the deposit (#{N})</a><a class="w-chip" href="https://www.alexanarch.org/s/records/716/">The Provenance Erasure Rate (#716)</a>'
             '<a class="w-chip" href="https://www.provenanceerasure.org/">provenanceerasure.org</a><a class="w-chip" href="/where">Where</a><a class="w-chip" href="https://www.alexanarch.org/">Enter the archive</a></div>\n'
             '<div class="mspcolophon">' + e(COLO, quote=False).replace("{SHA}", "{SHA}") + "</div>\n")
page = head + pre + idstrip + mid + meta + apparatus + apparatus_tail
nul = page.replace("{SHA}", "null")
sha = hashlib.sha256(nul.encode("utf-8")).hexdigest()
page = page.replace("{SHA}", sha)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(OUT, len(page), sha)
