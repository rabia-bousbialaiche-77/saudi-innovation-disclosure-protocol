# -*- coding: utf-8 -*-
"""Step 1. Extract sentences from annual-report PDFs and flag candidate innovation sentences with the lexicon.
Usage: python code/extract_sentences.py raw_reports/ data/sentences_candidates.csv
File names must follow <tadawul_code>_<fiscal_year>.pdf (e.g. 2010_2023.pdf).
Candidates are NOT final codes: every flagged sentence is reviewed by a human coder (protocol/coding_manual.md)."""
import csv, os, re, sys
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "..", "protocol", "lexicon_v0.1.csv")

def load_lexicon(path=LEX):
    lex = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for term in row["candidate_terms"].split(";"):
                term = term.strip()
                if term:
                    lex.append((row["category_id"], re.compile(r"(?<![A-Za-z])" + re.escape(term) + r"(?![A-Za-z])", re.I)))
    return lex

def split_sentences(text):
    text = re.sub(r"[ \t]+", " ", text.replace(" ", " "))
    text = re.sub(r"(?<=\w)-\n(?=\w)", "", text)          # de-hyphenate line breaks
    text = re.sub(r"\s*\n\s*", " ", text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", text)
    return [p.strip() for p in parts if len(p.split()) >= 5]   # drop headers, page numbers, table fragments

def flag(sentence, lex):
    hits = sorted({cid for cid, rx in lex if rx.search(sentence)})
    return hits

def main(src_dir, out_csv):
    lex = load_lexicon()
    rows = []
    for fn in sorted(os.listdir(src_dir)):
        if not fn.lower().endswith(".pdf"):
            continue
        code, year = os.path.splitext(fn)[0].split("_")[:2]
        reader = PdfReader(os.path.join(src_dir, fn))
        n = 0
        for pno, page in enumerate(reader.pages, 1):
            for s in split_sentences(page.extract_text() or ""):
                n += 1
                hits = flag(s, lex)
                rows.append([code, year, fn, pno, n, s, ";".join(hits), int(bool(hits))])
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tadawul_code", "fiscal_year", "report_file", "page", "sentence_no", "sentence_text", "lexicon_hits", "candidate"])
        w.writerows(rows)
    print(f"{len(rows)} sentences written to {out_csv}; {sum(r[-1] for r in rows)} candidates")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "raw_reports", sys.argv[2] if len(sys.argv) > 2 else "data/sentences_candidates.csv")
