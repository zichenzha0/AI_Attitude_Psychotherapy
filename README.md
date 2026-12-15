# Self-Determination Needs and Acceptance of AI-Based Mental Health Interventions

Analysis code for a cross-sectional survey of clinicians and patients in China and the United States. The study asks whether experiences of autonomy, competence and relatedness in everyday use of AI-based technologies (TENS-Life) are associated with acceptance (UTAUT-AI-DMHI) of an avatar-based AI therapist, an AI chatbot and human-delivered teletherapy, and whether these associations differ by country and clinical role.

**Authors.** Zichen Zhao† (Quantitative Methods in the Social Sciences, Columbia University), Katie Aafjes-van Doorn†\* (New York University Shanghai), Antonia Yuxin Hua (University of Illinois Urbana-Champaign), Vera Békés (McGill University; Yeshiva University). † Shared first authorship. \* Corresponding author: kav9239@nyu.edu.

**Target journal.** *Telematics and Informatics* (Elsevier), double-anonymised review. Submission files are in `submission/`; `Report.md` is the non-anonymised full report.

**Data collection and ethics.** China: January–April 2025, Tencent Wenjuan. United States: 15 July 2024 – 13 January 2025, Prolific, as part of a larger preregistered survey (OSF: [qz48m](https://osf.io/qz48m)). The survey was reviewed and deemed exempt by Yeshiva University's Institutional Review Board (#1-1758995-1); all participants gave informed consent before beginning the survey. The Chinese scales were forward- and back-translated by two bilingual mental health researchers, with discrepancies resolved by consensus.

**Funding.** US data collection was supported by the Dr. Nancy Hollander Research Fund (awarded to V.B.). Chinese data collection received no external funding.

**Data availability.** Participant data are not version-controlled. The de-identified analytic data set and the analysis code are available from the corresponding author on reasonable request.

## Repository layout

```
01_Exploratory_Data_Analysis.ipynb   harmonization and scoring of both raw deliveries
02_Data_Processing.ipynb             analytic sample and participant flow
03_Hypotheses_Testing.ipynb          all analyses, manuscript tables and figures
verify_outputs.py                    independent re-estimation and manuscript cross-check
Report.md                            full analytic report (paper form)
submission/                          journal submission files:
  Manuscript_anonymized.docx           anonymised manuscript (no author names, affiliations, funding or IRB name)
  Title_page.docx                      authors, affiliations, corresponding author, acknowledgements,
                                       funding, competing interest, CRediT
  Highlights.docx, Figure_1/2.(pdf|png)
data/                                not version-controlled (participant data; see .gitignore)
  china/  CN_all.csv, CN_client.csv, CN_therapist.csv        raw Chinese delivery
  usa/    USA_all.csv                                        raw US delivery
  raw/    SPSS files, cleaning syntax, scoring workbook       source documentation
  harmonized/harmonized_all.csv                               written by Notebook 01
  output/processed_for_analysis_core.csv                      written by Notebook 02 (analytic file)
  output/tables/{01_harmonization,02_sample,03_analysis,manuscript}/
  output/figures/03_analysis/Figure_1.(png|pdf), Figure_2.(png|pdf)
  output/supplementary_tables.xlsx                            supplementary tables S1-S17 (sheet 'Contents' has the captions)
  _archive_pre_2026-11-03/                                    outputs of the previous pipeline, kept for reference
```

## Reproducing the results

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace 01_Exploratory_Data_Analysis.ipynb
jupyter nbconvert --to notebook --execute --inplace 02_Data_Processing.ipynb
jupyter nbconvert --to notebook --execute --inplace 03_Hypotheses_Testing.ipynb
python verify_outputs.py
```

Each notebook runs in seconds. `verify_outputs.py` re-estimates every focal coefficient, standard error, p, q and simple slope with independent code, checks that each manuscript table cell is the correctly rounded value, and, if the manuscript file is present, that every table value appears in it. It exits non-zero on any failure.

## Measures and scoring

| Score | Items | Scale | Rule |
|---|---|---|---|
| Autonomy | TENS-Life 1–3 (negatively worded) | 1–7 | 8 − x, mean |
| Competence | TENS-Life 4–6 (negatively worded) | 1–7 | 8 − x, mean |
| Relatedness | TENS-Life 7–8 | 1–7 | mean (item 9 not administered to US clinicians and patients) |
| GAAIS positive / negative | 1–4 / 5–8 | 1–5 | mean of each subscale |
| Acceptance (avatar, chatbot, teletherapy) | UTAUT-AI-DMHI items 1, 2, 4, 7, 8, 9, 10, 11, 13, 16, 17, 21, 23, 24, 25, 26 | 1–5 | items 16, 17, 21, 23, 24 scored 6 − x; mean of 16 |

All composites require every item. Nothing is imputed. UTAUT-AI-DMHI item 15 is not among the 17 delivered items and is not scored (confirmed against the item lists in Notebook 01).

Coding differences between the two deliveries (the reversal conventions are verified against the delivered reversed columns by assertions; the demographic codes follow the SPSS value labels, and the code asserts that no unexpected codes occur):

* TENS-Life items 1–6: stored raw in both files (named `…r` in the Chinese file); reversed once.
* Acceptance items: in the Chinese file `UTAUT_*{n}r` is the raw item and `UTAUT_*{n}` the reversed copy; in the US file `UTAUTr_*_{n}` is the reversed copy. The `r` suffix means opposite things in the two files.
* Gender: China 1 = man, 2 = woman; US 1 = woman, 2 = man. Harmonized to woman / man / another gender identity.
* Age: China stores an option code (age = code + 17). The US item had no options for 21 and 32 years, so US codes 21 and 32 correspond to 22 and 33 years.
* Education: mapped to six common categories.

**Acceptance item 20 is excluded.** Its Chinese translation ("I would miss the AI virtual therapist's humanness") reverses the meaning of the English item ("I would miss the humanness in an AI therapist"); after reverse-scoring it correlates negatively with the rest of the scale in all three Chinese formats and positively in all three US formats. The 17-item composites are kept for a sensitivity analysis.

## Analytic sample

Clinicians and patients with complete data on every study item (TENS-Life 1–8, GAAIS 1–8, all 17 acceptance items for each format), age and gender. N = 1,568: China 485 (269 clinicians, 216 patients), United States 1,083 (657 clinicians, 426 patients). US community participants (n = 642) belong to a different study. See `data/output/tables/02_sample/participant_flow.csv`.

## Models

OLS with HC3 standard errors and t-based inference, one model per outcome, the three needs entered simultaneously, continuous predictors mean-centred, adjusted for age, gender and GAAIS positive and negative.

* Analysis 1: needs + country + covariates.
* Analysis 2: needs × country (all three products in one model), China = reference.
* Analysis 3: needs × role (all three products in one model) + country, clinician = reference.
* Benjamini–Hochberg FDR within each family of nine focal tests. Simple slopes are linear combinations of the interaction model, so slope differences equal the interaction coefficients.
* Sensitivity: Analysis 1 without country; China 2- vs 3-item relatedness; pooled prorated relatedness; 17-item acceptance; excluding the 33 Chinese participants who failed the attention-check item (the US survey had none).
* Data screening: the Chinese delivery contains only questionnaires completed in more than 600 s; 18 US participants with complete study data did not reach the end of the full survey (later sections are not used).
