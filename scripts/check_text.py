#!/usr/bin/env python3
"""check_text.py - mechanical sweep for AI-writing patterns and rhythm.

This is NOT an AI detector. It counts the patterns listed in
references/ai-tells.md and measures rhythm, so a reviewer knows where to look.
A clean report does not prove a text reads well; a hit is a place to read
closely, not an automatic error.

Usage:
  python3 -I check_text.py FILE [FILE ...]   # '-' reads stdin
  python3 -I check_text.py --json FILE       # machine-readable output
  python3 -I check_text.py --brief FILE ...  # one summary line per file

A header block that starts with 'SOURCE:' and ends with a line '---' is
skipped automatically (the test-file format).
"""
import json
import re
import statistics
import sys

I = re.IGNORECASE
M = re.MULTILINE

# category: (severity, description, [patterns])
# strong = worth fixing on one sighting; weak = fix only in clusters.
CATEGORIES = {
    "chat_leftovers": ("strong", "chatbot wrapper left in the text", [
        r"\bI hope (?:this|that) helps\b",
        r"^\s*(?:Certainly|Absolutely|Of course|Sure thing)[!,.]",
        r"\bGreat question\b",
        r"\bYou'?re absolutely right\b",
        r"\blet me know if\b",
        r"\bWould you like (?:me )?to\b",
        r"\bfeel free to\b",
        r"\bhere(?:'s| is) (?:a|an|the) (?:quick |brief |detailed )?(?:breakdown|overview|summary|rundown)\b",
        r"\bas of my (?:last )?knowledge\b",
        r"\bas an AI\b",
    ]),
    "placeholders": ("strong", "template placeholder", [
        r"\[(?:Your|Insert|Name|Date|Company|Topic)[^\]]*\]",
        r"\b20\d\d-XX-XX\b",
        r"\bINSERT_[A-Z_]+\b",
    ]),
    "stock_framing": ("strong", "stock opener or wrap-up", [
        r"\bIn conclusion\b",
        r"\bIn summary\b",
        r"\bTo sum (?:it )?up\b",
        r"^\s*Overall,",
        r"(?:^|[.!?]\s+)Ultimately,",
        r"\bIn today'?s (?:fast-paced |modern |digital |ever-changing )?world\b",
        r"\bIn this (?:section|article|essay|post|guide),? (?:we|I) (?:will|'ll)\b",
        r"\bLet'?s (?:dive|delve|explore|take a (?:closer )?look|break (?:it|this) down)\b",
        r"\bwhen it comes to\b",
    ]),
    "significance": ("strong", "inflated significance", [
        r"\b(?:stands?|stood|serves?|served) as (?:a |an )?(?:testament|reminder|beacon|symbol|cornerstone|landmark)\b",
        r"\bis a testament to\b",
        r"\b(?:plays?|played|playing) an? (?:pivotal|crucial|vital|key|significant|central|instrumental|major|critical) role\b",
        r"\bsetting the stage for\b",
        r"\b(?:paved|paving|paves) the way\b",
        r"\b(?:shaped|shaping|shapes) (?:the )?(?:conversations?|discussions?|discourse)\b",
        r"\bleft an? (?:indelible|lasting|enduring) (?:mark|legacy|impact)\b",
        r"\bcannot be overstated\b",
        r"\bmark(?:s|ed|ing)? an? (?:pivotal|significant|major|key|crucial) (?:moment|turning point|shift|milestone)\b",
        r"\b(?:a|the) (?:pivotal|defining|watershed) moment\b",
        r"\benduring (?:legacy|significance|relevance)\b",
    ]),
    "ing_tail": ("strong", "interpretive -ing tail tacked onto a fact", [
        r",\s+(?:thereby\s+|thus\s+)?(?:highlighting|underscoring|emphasi[sz]ing|reflecting|showcasing|demonstrating|illustrating|signall?ing|symboli[sz]ing|cementing|solidifying|reinforcing|fostering|underlining|revealing|marking|contributing to|paving)\b[^.!?\n]*[.!?]",
    ]),
    "negative_parallel": ("strong", "negative parallelism (not X, but Y)", [
        r"\bnot (?:just|only|merely|simply) [^.!?;\n]{1,80}?,? but(?: also)?\b",
        r"\b(?:it|this|that)(?:'s| is| was) not (?:just |only |merely |simply |about )?[^.!?;\n]{1,60}?[,;—–]\s*(?:it|this|that)(?:'s| is| was)\b",
        r"\b(?:it|this|that) (?:isn't|wasn't) (?:just |only |merely |simply |about )?[^.!?;\n]{1,60}?[.;,—–]\s*(?:It|it|This|this|That|that)(?:'s| is| was)\b",
        r"\bno [^.!?;,\n]{1,30}, no [^.!?;,\n]{1,30}(?:,|\s—|\s-) just\b",
        r"\b(?:did|does|do|was|is|were|are)(?: not|n't) (?:simply|merely|just|only) [^.!?;\n]{1,80}?[;,—–]\s*(?:it|they|he|she|this|that|instead)\b",
        r"\b(?:is|was|are|were)(?: not|n't) [^.!?;\n]{1,80}?;\s*(?:it|they|this|that)(?:'s| is| was| are| were)\b",
    ]),
    "hedges": ("strong", "filler hedge or disclaimer", [
        r"\bit(?:'s| is) (?:important|crucial|essential|vital) to (?:note|remember|mention|recogni[sz]e|understand|consider)\b",
        r"\bit(?:'s| is) worth (?:noting|mentioning|remembering)\b",
        r"\bdoes not (?:by itself |alone |necessarily )?establish\b",
        r"\bshould not be confused with\b",
        r"\bwhile (?:specific |exact )?details (?:are|remain) (?:limited|scarce)\b",
        r"\bbased on (?:the )?available (?:information|evidence|data)\b",
        r"\bnot (?:widely|publicly) (?:documented|available)\b",
    ]),
    "forced_casual": ("strong", "forced casualness (over-correction)", [
        r"\bHere'?s the (?:thing|kicker|catch)\b",
        r"\bLet'?s be (?:real|honest)\b",
        r"(?:^|[.!?]\s+)Honestly\?",
        r"\bSpoiler(?: alert)?:",
        r"\bSo,? what gives\?",
    ]),
    "answered_question": ("strong", "rhetorical question answered at once", [
        r"(?:^|[.!?]\s+)(?:The|And the) (?:result|answer|catch|twist|reason|problem|kicker|takeaway)\?\s+\S",
        r"(?:^|[.!?]\s+)(?:Why|How|What)(?: does| is| do| did| was)? (?:this|that|it) matter\?",
    ]),
    "claude_words": ("weak", "2026 Claude-flavoured wording", [
        r"\bload-bearing\b",
        r"\bquietly\b",
        r"\bplainly\b",
        r"\bgenuinely\b",
        r"\btruly\b",
        r"(?:^|[.!?]\s+)That matters\.",
        r"\bThat'?s not nothing\b",
    ]),
    "era_words": ("weak", "AI-era vocabulary", [
        r"\b(?:delv(?:e|es|ed|ing)|intricac(?:y|ies)|intricate|tapestr(?:y|ies)|testament|underscor(?:e|es|ed|ing)|pivotal|crucial(?:ly)?|showcas(?:e|es|ed|ing)|landscape|realm|foster(?:s|ed|ing)?|align(?:s|ed)? with|enhanc(?:e|es|ed|ing|ement)|highlight(?:s|ed|ing)?|emphasi[sz](?:e|es|ed|ing)|leverag(?:e|es|ed|ing)|multifaceted|prioriti[sz](?:e|es|ed|ing)|nuanced|robust|seamless(?:ly)?|holistic|myriad|plethora|embark(?:s|ed|ing)?|beacon|vibrant|bustling|nestled|renowned|groundbreaking|transformative|meticulous(?:ly)?|paramount|invaluable|profound(?:ly)?|unwavering|elevat(?:e|es|ed|ing)|empower(?:s|ed|ing)?|harness(?:es|ed|ing)?|streamlin(?:e|es|ed|ing)|cutting-edge|game-chang(?:er|ing)|ever-evolving|valuable insights?|key takeaways?)\b",
    ]),
    "copula_swap": ("weak", "'serves as' instead of 'is'", [
        r"\b(?:serves?|served|serving|stands?|stood|functions?|functioned|acts?|acted) as (?:a|an|the)\b",
        r"\bboasts?\b",
    ]),
    "vague_connection": ("weak", "vague connection instead of the real relation", [
        r"\b(?:is|are|was|were|be|been) (?:closely |strongly |often |deeply )?(?:associated|linked|connected|tied) (?:with|to)\b",
        r"\bin connection with\b",
    ]),
    "rather_than": ("weak", "'rather than' contrast (2026 habit)", [
        r"\brather than\b",
    ]),
    "vague_attribution": ("weak", "unnamed authority", [
        r"\b(?:experts|scholars|historians|researchers|critics|observers|economists|scientists|studies|research) (?:say|argue|suggest|note|agree|believe|show|have (?:argued|noted|suggested|shown))\b",
    ]),
    "decor_transitions": ("weak", "decorative transition at sentence start", [
        r"(?:^|[.!?]\s+)(?:Moreover|Furthermore|Additionally|In addition|Notably|Importantly|Crucially|Indeed),",
    ]),
    "triads": ("weak", "list of three (fine when there really are three)", [
        r"\b[\w'-]+(?: [\w'-]+)?, [\w'-]+(?: [\w'-]+)?,? (?:and|or) [\w'-]+(?: [\w'-]+)?(?=[.,;:!?])",
    ]),
}

FORMAT_CHECKS = {
    "title_case_heading": "heading in Title Case (use sentence case)",
    "bold_inline_header": "bullet that starts with a bold label",
    "emoji": "emoji in text",
}

EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")
ABBREV = r"(?:e\.g|i\.e|etc|vs|Mr|Mrs|Ms|Dr|St|Jr|Sr|U\.S|U\.K|No|approx|ca|cf|Fig|al)\."
SMALL_WORDS = {"a", "an", "the", "and", "or", "but", "of", "in", "on", "at", "to",
               "for", "by", "with", "from", "as", "is", "vs", "nor", "per"}


def strip_header(text):
    if text.lstrip().startswith("SOURCE:"):
        parts = re.split(r"^---\s*$", text, maxsplit=1, flags=M)
        if len(parts) == 2:
            return parts[1].lstrip("\n")
    return text


def paragraphs_of(text):
    paras = []
    line_no = 1
    stripped = text.strip()
    # No blank lines but several lines: treat each line as a paragraph.
    if not re.search(r"\n\s*\n", stripped) and stripped.count("\n") >= 1:
        blocks, sep = text.split("\n"), 1
    else:
        blocks, sep = re.split(r"\n\s*\n", text), 2
    for block in blocks:
        start = line_no
        line_no += block.count("\n") + sep
        if block.strip():
            paras.append((start, block.strip()))
    return paras


def is_heading(line):
    s = line.lstrip()
    return s.startswith("#") and len(s.split()) <= 15


def close_short_line(line):
    # A short line with no closing punctuation (a formula, a label) is its own unit.
    s = line.rstrip()
    if s and len(s.split()) <= 12 and not re.search(r"[.!?:;,]$", s):
        return s + "."
    return line


def sentences_of(text):
    body = "\n".join(close_short_line(re.sub(r"^\s*#+\s*", "", l)) for l in text.splitlines()
                     if not is_heading(l))
    body = re.sub(ABBREV, lambda m: m.group(0).replace(".", "․"), body, flags=I)
    body = re.sub(r"\s*\n\s*[-*•]\s+", ". ", body)
    parts = re.split(r"(?<=[.!?])[\"'”’)]*\s+(?=[\"'“‘(]?[A-Z0-9])", body)
    sents = []
    for p in parts:
        p = " ".join(p.split())
        if len(re.findall(r"[A-Za-z0-9]", p)) >= 2:
            sents.append(p.replace("․", "."))
    return sents


def words_in(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", s)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def snippet(text, start, end, pad=30):
    a = max(0, start - pad)
    b = min(len(text), end + pad)
    s = " ".join(text[a:b].split())
    return ("..." if a else "") + s + ("..." if b < len(text) else "")


def analyse(text):
    text = strip_header(text)
    words = words_in(text)
    n_words = len(words)
    per_k = (1000.0 / n_words) if n_words else 0.0
    paras = paragraphs_of(text)

    hits = []
    for cat, (sev, desc, pats) in CATEGORIES.items():
        for pat in pats:
            for m in re.finditer(pat, text, I | M):
                hits.append({"category": cat, "severity": sev, "line": line_of(text, m.start()),
                             "pos": m.start(), "match": m.group(0).strip()[:80],
                             "context": snippet(text, m.start(), m.end())})

    # formatting
    for m in re.finditer(r"^\s{0,3}#{1,6}\s+(.+)$", text, M):
        ws = [w for w in re.findall(r"[A-Za-z][A-Za-z'-]*", m.group(1))]
        content = [w for w in ws[1:] if w.lower() not in SMALL_WORDS]
        if len(content) >= 2 and all(w[0].isupper() for w in content):
            hits.append({"category": "title_case_heading", "severity": "weak", "line": line_of(text, m.start()),
                         "pos": m.start(), "match": m.group(1)[:80], "context": m.group(0).strip()})
    for m in re.finditer(r"^\s*(?:[-*•]|\d+[.)])\s+\*\*[^*\n]{1,60}\*\*\s*:?", text, M):
        hits.append({"category": "bold_inline_header", "severity": "weak", "line": line_of(text, m.start()),
                     "pos": m.start(), "match": m.group(0).strip()[:80], "context": m.group(0).strip()})
    for m in EMOJI_RE.finditer(text):
        hits.append({"category": "emoji", "severity": "weak", "line": line_of(text, m.start()),
                     "pos": m.start(), "match": m.group(0), "context": snippet(text, m.start(), m.end())})

    # de-duplicate overlapping hits of the same category
    hits.sort(key=lambda h: (h["pos"], h["category"]))
    seen = set()
    uniq = []
    for h in hits:
        key = (h["category"], h["pos"])
        if key not in seen:
            seen.add(key)
            uniq.append(h)
    hits = uniq

    # repeated weak words across the text
    word_counts = {}
    for h in hits:
        if h["category"] in ("era_words", "claude_words"):
            w = h["match"].lower()
            word_counts[w] = word_counts.get(w, 0) + 1
    repeated = {w: c for w, c in word_counts.items() if c >= 2}

    # paragraph clusters
    para_reports = []
    offsets = []
    cursor = 0
    for start_line, block in paras:
        idx = text.find(block, cursor)
        offsets.append((idx, idx + len(block), start_line, block))
        cursor = idx + len(block)
    for idx, end, start_line, block in offsets:
        inside = [h for h in hits if idx <= h["pos"] < end]
        strong = sorted({h["category"] for h in inside if h["severity"] == "strong"})
        weak = sorted({h["category"] for h in inside if h["severity"] == "weak"})
        flagged = bool(strong) or len(weak) >= 3
        para_reports.append({"line": start_line, "words": len(words_in(block)),
                             "strong": strong, "weak": weak, "flagged": flagged})

    # rhythm
    sents = sentences_of(text)
    lens = [len(words_in(s)) for s in sents]
    rhythm = {"sentences": len(lens)}
    if lens:
        mean = statistics.mean(lens)
        sd = statistics.pstdev(lens) if len(lens) > 1 else 0.0
        rhythm.update({
            "mean_len": round(mean, 1),
            "sd_len": round(sd, 1),
            "cv": round(sd / mean, 2) if mean else 0.0,
            "share_8_20": round(sum(1 for l in lens if 8 <= l <= 20) / len(lens), 2),
            "share_fragments": round(sum(1 for l in lens if l <= 3) / len(lens), 2),
            "longest": max(lens), "shortest": min(lens),
        })
    prose_paras = [p for p in paras if not p[1].lstrip().startswith(("#", "-", "*", "•"))]
    one_sent = sum(1 for _, b in prose_paras if len(sentences_of(b)) == 1)
    rhythm["paragraphs"] = len(paras)
    rhythm["one_sentence_paragraphs"] = one_sent

    em = len(re.findall("—", text)) + len(re.findall(r"\s--\s", text))
    en_spaced = len(re.findall(r"\s–\s", text)) + len(re.findall(r"\w\s-\s\w", text))
    punct = {
        "em_dash": em,
        "spaced_en_or_hyphen_dash": en_spaced,
        "semicolon": text.count(";"),
        "colon": len(re.findall(r":(?!\d)", "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#")))),
        "parentheses": text.count("("),
        "question": text.count("?"),
        "exclamation": text.count("!"),
    }
    punct_per_k = {k: round(v * per_k, 1) for k, v in punct.items()}

    warnings = []
    if punct_per_k["em_dash"] + punct_per_k["spaced_en_or_hyphen_dash"] > 5:
        warnings.append("dashes heavy: over 5 per 1,000 words (a Claude habit); keep only the ones that are the clearest mark")
    if n_words >= 250 and punct["semicolon"] + punct["colon"] + punct["parentheses"] + em + en_spaced == 0:
        warnings.append("punctuation monotony: only commas and full stops in a long text (a 2026 over-correction tell)")
    if lens and len(lens) >= 8 and rhythm["cv"] < 0.35:
        warnings.append("even rhythm: sentence lengths vary little (cv %.2f; heuristic line 0.35)" % rhythm["cv"])
    if lens and len(lens) >= 8 and rhythm["share_8_20"] >= 0.8:
        warnings.append("most sentences are 8-20 words (%d%%)" % round(rhythm["share_8_20"] * 100))
    if lens and len(lens) >= 8 and rhythm["share_fragments"] > 0.12:
        warnings.append("choppy: %d%% of sentences are 3 words or fewer (over-correction tell)" % round(rhythm["share_fragments"] * 100))
    if len(prose_paras) >= 5 and one_sent / len(prose_paras) > 0.4:
        warnings.append("staccato layout: most paragraphs are a single sentence")
    for w, c in sorted(repeated.items(), key=lambda x: -x[1]):
        warnings.append("repeated AI-era word: '%s' x%d" % (w, c))

    strong_hits = [h for h in hits if h["severity"] == "strong"]
    weak_hits = [h for h in hits if h["severity"] == "weak"]
    return {
        "words": n_words,
        "strong_hits": len(strong_hits),
        "weak_hits": len(weak_hits),
        "weak_per_1000": round(len(weak_hits) * per_k, 1),
        "flagged_paragraphs": sum(1 for p in para_reports if p["flagged"]),
        "paragraph_count": len(para_reports),
        "hits": hits,
        "paragraphs": para_reports,
        "rhythm": rhythm,
        "punctuation": punct,
        "punctuation_per_1000": punct_per_k,
        "warnings": warnings,
    }


def describe(cat):
    if cat in CATEGORIES:
        return CATEGORIES[cat][1]
    return FORMAT_CHECKS.get(cat, cat)


def report(name, r):
    out = []
    out.append("== %s ==" % name)
    out.append("words %d | strong hits %d | weak hits %d (%.1f per 1,000) | flagged paragraphs %d of %d"
               % (r["words"], r["strong_hits"], r["weak_hits"], r["weak_per_1000"],
                  r["flagged_paragraphs"], r["paragraph_count"]))
    rh = r["rhythm"]
    if rh.get("sentences"):
        out.append("rhythm: %d sentences, mean %.1f words, sd %.1f, cv %.2f, %d%% in 8-20, %d%% fragments, range %d-%d"
                   % (rh["sentences"], rh["mean_len"], rh["sd_len"], rh["cv"], round(rh["share_8_20"] * 100),
                      round(rh["share_fragments"] * 100), rh["shortest"], rh["longest"]))
    p = r["punctuation_per_1000"]
    out.append("punctuation per 1,000 words: em dash %.1f, spaced dash %.1f, semicolon %.1f, colon %.1f, parentheses %.1f, ? %.1f, ! %.1f"
               % (p["em_dash"], p["spaced_en_or_hyphen_dash"], p["semicolon"], p["colon"], p["parentheses"],
                  p["question"], p["exclamation"]))
    if r["warnings"]:
        out.append("warnings:")
        out.extend("  - " + w for w in r["warnings"])
    strong = [h for h in r["hits"] if h["severity"] == "strong"]
    if strong:
        out.append("strong hits (fix each one, unless it corrects a real misconception):")
        for h in strong:
            out.append("  L%d [%s] %s" % (h["line"], describe(h["category"]), h["context"]))
    weak = [h for h in r["hits"] if h["severity"] == "weak"]
    if weak:
        out.append("weak hits (act only where they cluster):")
        for h in weak:
            out.append("  L%d [%s] \"%s\"" % (h["line"], describe(h["category"]), h["match"]))
    flagged = [pr for pr in r["paragraphs"] if pr["flagged"]]
    if flagged:
        out.append("flagged paragraphs (any strong hit, or 3+ different weak tells):")
        for pr in flagged:
            out.append("  paragraph at L%d (%d words): strong=%s weak=%s"
                       % (pr["line"], pr["words"], ",".join(pr["strong"]) or "-", ",".join(pr["weak"]) or "-"))
    out.append("reminder: this counts patterns; it does not judge quality or authorship. Read the text too.")
    return "\n".join(out)


def main(argv):
    as_json = "--json" in argv
    brief = "--brief" in argv
    files = [a for a in argv if a not in ("--json", "--brief")]
    if not files:
        print(__doc__)
        return 2
    results = {}
    for f in files:
        if f == "-":
            text = sys.stdin.read()
        else:
            with open(f, encoding="utf-8") as fh:
                text = fh.read()
        results[f] = analyse(text)
    if as_json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    elif brief:
        for f, r in results.items():
            rh = r["rhythm"]
            print("%-60s words %4d  strong %2d  weak/1k %5.1f  flagged %d/%d  cv %.2f  emdash/1k %.1f  warnings %d"
                  % (f[-60:], r["words"], r["strong_hits"], r["weak_per_1000"], r["flagged_paragraphs"],
                     r["paragraph_count"], rh.get("cv", 0.0), r["punctuation_per_1000"]["em_dash"], len(r["warnings"])))
    else:
        print("\n\n".join(report(f, r) for f, r in results.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
