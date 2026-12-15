#!/usr/bin/env python3
"""Independent verification of the analysis outputs and the submitted manuscript.

Run from the repository root after executing Notebooks 01-03:

    python verify_outputs.py

Checks
  A. Analytic file: N, complete data, value ranges, and every composite recomputed from its items.
  B. Every focal coefficient, SE, p and q in Analyses 1-3 and every simple slope, re-estimated here
     with code that does not share anything with Notebook 03.
  C. Every formatted cell in the manuscript tables equals the correctly rounded raw value.
  D. If submission/Manuscript_anonymized.docx exists: every number printed in the manuscript tables
     appears in the document, and the sample sizes in the text match the data.

Exits with status 1 if any check fails. Read-only: writes nothing.
"""
from __future__ import annotations

import html
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "output"
TAB = OUT / "tables" / "03_analysis"
MS = OUT / "tables" / "manuscript"
DOCX = ROOT / "submission" / "Manuscript_anonymized.docx"
MINUS = "−"

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, bool(ok), detail))


def fmt3(x: float) -> str:
    return f"{x:.3f}".replace("-", MINUS)


def fmtp(p: float) -> str:
    if p < .001:
        return "< .001"
    s = f"{p:.3f}"
    return "> .999" if s == "1.000" else s.replace("0.", ".", 1)


# ---------------------------------------------------------------- A. analytic file
df = pd.read_csv(OUT / "processed_for_analysis_core.csv")
UT16 = [1, 2, 4, 7, 8, 9, 10, 11, 13, 16, 17, 21, 23, 24, 25, 26]
check("A1 N = 1,568", len(df) == 1568, str(len(df)))
check("A2 pid unique", df["pid"].is_unique)
check("A3 role values", set(df["role_binary"]) == {"clinician", "patient"})
primary = ["TENS_autonomy", "TENS_competence", "TENS_relatedness", "GAAIS_pos", "GAAIS_neg",
           "Accept_avatar", "Accept_chatbot", "Accept_tele", "age", "gender"]
check("A4 no missing primary values", df[primary].notna().all().all())
for c in ["TENS_autonomy", "TENS_competence", "TENS_relatedness"]:
    check(f"A5 {c} within 1-7", df[c].between(1, 7).all())
for c in ["GAAIS_pos", "GAAIS_neg", "Accept_avatar", "Accept_chatbot", "Accept_tele"]:
    check(f"A5 {c} within 1-5", df[c].between(1, 5).all())
recompute = {
    "TENS_autonomy": [f"tens_{i}" for i in (1, 2, 3)],
    "TENS_competence": [f"tens_{i}" for i in (4, 5, 6)],
    "TENS_relatedness": ["tens_7", "tens_8"],
    "GAAIS_pos": [f"gaais_{i}" for i in (1, 2, 3, 4)],
    "GAAIS_neg": [f"gaais_{i}" for i in (5, 6, 7, 8)],
    **{f"Accept_{f}": [f"acc_{f}_{n:02d}" for n in UT16] for f in ("avatar", "chatbot", "tele")},
}
for score, items in recompute.items():
    check(f"A6 {score} = mean of its items", np.allclose(df[score], df[items].mean(axis=1)))
# item direction: within each country, every scored item correlates positively with its scale rest
for country, g in df.groupby("Country"):
    worst = min(g[it].corr(g[items].drop(columns=it).sum(axis=1))
                for items in recompute.values() for it in items)
    check(f"A7 {country}: all scored items positively related to their scale", worst > 0, f"min {worst:.3f}")

# ---------------------------------------------------------------- B. models
d = df.rename(columns={"TENS_autonomy": "aut", "TENS_competence": "com", "TENS_relatedness": "rel"})
d["usa"] = (d["Country"] == "USA").astype(int)
d["pat"] = (d["role_binary"] == "patient").astype(int)
d["man"] = (d["gender"] == "Man").astype(int)
d["oth"] = (d["gender"] == "Another gender identity").astype(int)
for v in ["aut", "com", "rel", "age", "GAAIS_pos", "GAAIS_neg"]:
    d[v + "_c"] = d[v] - d[v].mean()
cov = "age_c + GAAIS_pos_c + GAAIS_neg_c + man + oth"
OUTC = {"Avatar-based AI therapist": "Accept_avatar", "AI chatbot": "Accept_chatbot", "Teletherapy": "Accept_tele"}
NEED = {"Autonomy": "aut", "Competence": "com", "Relatedness": "rel"}


def est(formula):
    return smf.ols(formula, d).fit(cov_type="HC3", use_t=True)


def compare(label, mine: pd.DataFrame, file: str):
    theirs = pd.read_csv(TAB / file)
    m = theirs.merge(mine, on=[c for c in ("Outcome", "Predictor", "Group") if c in mine.columns], suffixes=("", "_v"))
    ok = len(m) == len(mine)
    for col in ("B", "SE", "p", "q"):
        if col + "_v" in m:
            ok &= np.allclose(m[col], m[col + "_v"], atol=1e-8)
    check(label, ok, file)


rows1, rows2, rows3, sl2, sl3 = [], [], [], [], []
for o, y in OUTC.items():
    r1 = est(f"{y} ~ aut_c + com_c + rel_c + usa + {cov}")
    r2 = est(f"{y} ~ aut_c + com_c + rel_c + usa + aut_c:usa + com_c:usa + rel_c:usa + {cov}")
    r3 = est(f"{y} ~ aut_c + com_c + rel_c + pat + aut_c:pat + com_c:pat + rel_c:pat + usa + {cov}")
    for lab, v in NEED.items():
        rows1.append(dict(Outcome=o, Predictor=lab, B=r1.params[f"{v}_c"], SE=r1.bse[f"{v}_c"], p=r1.pvalues[f"{v}_c"]))
        for res, mod, rows, sl, grp in [(r2, "usa", rows2, sl2, ("China", "USA")), (r3, "pat", rows3, sl3, ("clinician", "patient"))]:
            t = f"{v}_c:{mod}"
            rows.append(dict(Outcome=o, Predictor=lab, B=res.params[t], SE=res.bse[t], p=res.pvalues[t]))
            names = list(res.params.index)
            for gi, g in enumerate(grp):
                L = np.zeros(len(names))
                L[names.index(f"{v}_c")] = 1
                if gi:
                    L[names.index(t)] = 1
                tt = res.t_test(L)
                sl.append(dict(Outcome=o, Predictor=lab, Group=g, B=float(np.squeeze(tt.effect)),
                               SE=float(np.squeeze(tt.sd)), p=float(np.squeeze(tt.pvalue))))
for rows in (rows1, rows2, rows3):
    p = [r["p"] for r in rows]
    for r, q in zip(rows, multipletests(p, method="fdr_bh")[1]):
        r["q"] = q
compare("B1 Analysis 1 (country-adjusted)", pd.DataFrame(rows1), "analysis1_country_adjusted.csv")
compare("B2 Analysis 2 interactions", pd.DataFrame(rows2), "analysis2_country_moderation.csv")
compare("B3 Analysis 2 simple slopes", pd.DataFrame(sl2), "analysis2_simple_slopes.csv")
compare("B4 Analysis 3 interactions", pd.DataFrame(rows3), "analysis3_role_moderation.csv")
compare("B5 Analysis 3 simple slopes", pd.DataFrame(sl3), "analysis3_simple_slopes.csv")

# ---------------------------------------------------------------- C. formatting of manuscript tables
for tab, raw, slopes, groups in [
    ("Table3_analysis1.csv", "analysis1_country_adjusted.csv", None, None),
    ("Table4_analysis2_country.csv", "analysis2_country_moderation.csv", "analysis2_simple_slopes.csv",
     [("China", "China"), ("USA", "United States")]),
    ("Table5_analysis3_role.csv", "analysis3_role_moderation.csv", "analysis3_simple_slopes.csv",
     [("clinician", "clinicians"), ("patient", "patients")]),
]:
    t = pd.read_csv(MS / tab, dtype=str)
    r = pd.read_csv(TAB / raw)
    s = pd.read_csv(TAB / slopes) if slopes else None
    ok = len(t) == len(r)
    for (_, a), (_, b) in zip(t.iterrows(), r.iterrows()):
        ok &= a["B"] == fmt3(b.B) and a["SE"] == fmt3(b.SE)
        ok &= a["95% CI"] == f"[{fmt3(b.CI_low)}, {fmt3(b.CI_high)}]"
        ok &= a["p"] == fmtp(b.p) and a["q"] == fmtp(b.q)
        if s is not None:
            for g, gl in groups:
                x = s[(s.Outcome == b.Outcome) & (s.Predictor == b.Predictor) & (s.Group == g)].iloc[0]
                ok &= a[f"Slope, {gl}"] == f"{fmt3(x.B)} [{fmt3(x.CI_low)}, {fmt3(x.CI_high)}]"
                ok &= a[f"p, {gl}"] == fmtp(x.p)
    check(f"C {tab} cells equal rounded raw values", ok)

# ---------------------------------------------------------------- D. manuscript document
if DOCX.exists():
    with zipfile.ZipFile(DOCX) as z:
        xml = z.read("word/document.xml").decode("utf8")
    text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</w:p>", "\n", xml)))
    missing = []
    for tab in sorted(MS.glob("Table*.csv")):
        for v in pd.read_csv(tab, dtype=str).fillna("").to_numpy().ravel():
            v = v.strip()
            if re.search(r"\d", v) and v not in text:
                missing.append(f"{tab.name}: {v}")
    check("D1 every number in the manuscript tables appears in the document", not missing, "; ".join(missing[:5]))
    n_cn, n_us = int((df.Country == "China").sum()), int((df.Country == "USA").sum())
    check("D2 sample sizes in text", all(s in text for s in (f"{len(df):,}", f"{n_cn}", f"{n_us:,}")))
else:
    check("D  manuscript document present", True, "skipped: submission/Manuscript_anonymized.docx not found")

# ---------------------------------------------------------------- report
width = max(len(n) for n, _, _ in results)
for name, ok, detail in results:
    print(f"{'PASS' if ok else 'FAIL'}  {name:<{width}}  {detail}")
n_fail = sum(not ok for _, ok, _ in results)
print(f"\n{len(results) - n_fail} passed, {n_fail} failed")
sys.exit(1 if n_fail else 0)
