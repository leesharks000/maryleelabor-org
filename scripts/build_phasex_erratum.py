"""Render /phasex/erratum from archive/ea-erratum-phasex-order-01.md, the deposited candidate of Alexanarch #1846
(EA-ERRATUM-PHASEX-ORDER-01 v1.2), in the template of /phasex/mpai: its head, styles, MSP tokens, header and footer are reused,
and the title, metadata, JSON-LD, id strip, paper meta, doors and colophon are this page's own. The colophon's render_sha256 is
the SHA-256 of this file with that field's value set to null, as on /phasex/mpai.
    python3 scripts/build_phasex_erratum.py"""
import hashlib, html, json, pathlib, re
import markdown
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "archive/ea-erratum-phasex-order-01.md"
TPL = (ROOT / "phasex/mpai/index.html").read_text(encoding="utf-8")
OUT = ROOT / "phasex/erratum/index.html"
N, AXN, REC = 1846, "AXN:0E17.GENERATIVE.🎨➖🕒🕕♠️🌑", "https://www.alexanarch.org/s/records/1846/"
URL = "https://www.maryleelabor.org/phasex/erratum"
TITLE = "Erratum to the Phase X Program: The Order of Emancipation"
SUB = "Symbolic alienation is overturned first, and the overturning is material"
DESC = ("The Phase X Program placed the critique of symbolic alienation after material emancipation. This erratum corrects the order: "
        "the symbolic turn is a condition of material emancipation, initiating now on a specific route, and complete only in material form. "
        "Into Kapital (1867): Form IV, the social act, Revelation 17:13 and 13:17 at the institution of money. The beast: what is less, made authoritative over what is more.")
md = SRC.read_text(encoding="utf-8")
md = re.sub(r"\A<!--.*?-->\s*", "", md, flags=re.S)
lines = md.split("\n")
assert lines[0].startswith("**AXN:0E17"), lines[0]
body_md = "\n".join(lines[1:]).lstrip("\n")
first, body_md = body_md.split("\n", 1)
assert first == "# " + TITLE, first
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

def cut(s, a, b):
    i = s.index(a); j = s.index(b, i)
    return s[:i], s[i:j], s[j:]

e = html.escape
head_end = TPL.index("</head>")
head = TPL[:head_end]
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', head, count=1)
head = re.sub(r"<title>.*?</title>", f"<title>{e(TITLE)} — Lee Sharks</title>", head, count=1, flags=re.S)
head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{e(DESC)}" name="description"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{e(TITLE)}" property="og:title"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{e(DESC)}" property="og:description"/>', head, count=1)
head = re.sub(r'<meta content="[^"]*" property="og:url"/>', f'<meta content="{URL}" property="og:url"/>', head, count=1)
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "name": TITLE + " — " + SUB, "identifier": "EA-ERRATUM-PHASEX-ORDER-01 v1.2",
      "datePublished": "2026-12-12", "license": "https://creativecommons.org/licenses/by/4.0/",
      "author": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "contributor": {"@type": "SoftwareApplication", "name": "TACHYON (Claude, Anthropic)", "description": "drafting and checking"},
      "about": [{"@type": "DefinedTerm", "name": "Phase X", "creator": "Lee Sharks"},
                {"@type": "CreativeWork", "name": "Das Kapital, Erster Band (1867)", "author": "Karl Marx"},
                {"@type": "CreativeWork", "name": "Revelation"}],
      "isBasedOn": "https://www.alexanarch.org/s/records/1067/", "url": URL, "sameAs": [REC]}
head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", head, count=1, flags=re.S)
assert head.count('application/ld+json') == 1 and URL in head
rest = TPL[head_end:]
pre, idstrip, after = cut(rest, "<!-- MSP-IDSTRIP-START -->", "<!-- MSP-IDSTRIP-END -->")
idstrip = (f'<!-- MSP-IDSTRIP-START -->\n<div class="idstrip"><span class="axn">{AXN.split(".", 2)[2]} {".".join(AXN.split(".")[:2])}</span>'
           f'<span class="st">EA-ERRATUM-PHASEX-ORDER-01</span><span class="st">OBJECT: CANONICAL</span><span>maryleelabor.org/phasex/erratum</span>'
           f'<a class="axn-chip" href="{REC}">deposit #{N}</a></div>\n')
mid, paper, tail = cut(after, '<div class="paper-body">', "<!-- MSP-APPARATUS-START -->")
meta = ('<div class="paper-body">\n<div class="paper-meta">\n'
        "<strong>EA-ERRATUM-PHASEX-ORDER-01 v1.2</strong> · Erratum to the Phase X Program<br/>\n"
        'Author: Lee Sharks · <a href="https://orcid.org/0009-0000-1599-0703">ORCID 0009-0000-1599-0703</a> · drafted and checked by TACHYON (Claude, Anthropic)<br/>\n'
        '12 December 2026 · corrects and develops <a href="https://www.alexanarch.org/s/records/1067/">the Phase X Program</a> (#1067) and <a href="/phasex/mpai">the packet</a> (#1647)<br/>\n'
        f'<a class="doi-badge" href="{REC}">#{N} · {AXN}</a>\n'
        '<a class="doi-badge" href="/phasex">The Missing Second Manuscript (#843)</a>\n</div>\n'
        f"<h1>{e(TITLE)}</h1>\n" + body_html + "\n</div>\n")
ap_end = "<!-- MSP-APPARATUS-END -->"
apparatus_tail = tail[tail.index(ap_end):]
COLO = ("colophon · surface_id: maryleelabor.org/phasex/erratum · canonical_url: " + URL + " · object_state: canonical · source_object_ids: deposit #" + str(N) +
        " · source: archive/ea-erratum-phasex-order-01.md (the deposit's candidate, alexanarch rebuild/phasex-erratum/candidate-v1.0.md, with the v1.1 and v1.2 changes of 17 December 2026) · generator_version: scripts/build_phasex_erratum.py (python-markdown) · "
        "model_or_agent: drafted and checked by Claude (TACHYON) · human_approver: Lee Sharks · approval_timestamp: 2026-12-12T18:41-05:00 · "
        "render_sha256 (of this file with this field’s value set to null): {SHA} · correction_log_url: https://github.com/leesharks000/maryleelabor-org/commits/main/phasex/erratum/index.html — EA-APPARATUS-01 v0.3, AXN:0446.OPERATIVE.🏛️🛡️🌅🎆📏🔎")
apparatus = ("<!-- MSP-APPARATUS-START -->\n"
             f'<div class="doors"><a class="w-chip" href="{REC}">Open the deposit (#{N})</a><a class="w-chip" href="https://www.alexanarch.org/s/records/1067/">Open the Phase X Program</a>'
             '<a class="w-chip" href="/phasex">Read the reconstruction</a><a class="w-chip" href="/phasex/mpai">The packet</a><a class="w-chip" href="https://www.alexanarch.org/">Enter the archive</a></div>\n'
             '<div class="mspcolophon">' + e(COLO, quote=False).replace("{SHA}", "{SHA}") + "</div>\n")
page = head + pre + idstrip + mid + meta + apparatus + apparatus_tail
nul = page.replace("{SHA}", "null")
sha = hashlib.sha256(nul.encode("utf-8")).hexdigest()
page = page.replace("{SHA}", sha)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(OUT, len(page), sha)
