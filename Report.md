# Self-Determination Needs and Acceptance of AI-Based Mental Health Interventions: A Cross-Cultural Study in China and the United States

**Zichen Zhao¹†, Katie Aafjes-van Doorn²†*, Antonia Yuxin Hua³, Vera Békés⁴,⁵**

<sub>¹ Quantitative Methods in the Social Sciences, Graduate School of Arts and Sciences, Columbia University, New York, NY 10027, United States</sub><br>
<sub>² Arts and Sciences, New York University Shanghai, 567 West Yangsi Road, Pudong New Area, Shanghai 200124, China</sub><br>
<sub>³ Department of Psychology, University of Illinois Urbana-Champaign, Champaign, IL 61820, United States</sub><br>
<sub>⁴ [Department], McGill University, Montreal, QC H3A 0G4, Canada</sub><br>
<sub>⁵ [Department], Yeshiva University, New York, NY 10033, United States</sub><br>
<sub>† These authors contributed equally to this work and share first authorship.</sub><br>

<sub>*Corresponding author: Katie Aafjes-van Doorn, Arts and Sciences, New York University Shanghai, 567 West Yangsi Road, Pudong New Area, Shanghai 200124, China. Email: kav9239@nyu.edu</sub>

> Full analytic report (non-anonymised). It has the same text, tables and figures as the journal submission files in `submission/`, with tables and figures placed in the text and the details masked for double-anonymised review restored. Every number is read from `data/output/tables/` written by `03_Hypotheses_Testing.ipynb` and checked by `verify_outputs.py`. Supplementary tables S1–S17 are in `data/output/supplementary_tables.xlsx`.

## Highlights

- Relatedness experienced with technology was linked to acceptance of all three formats
- Competence was positively associated only with acceptance of teletherapy
- Relatedness was more strongly linked to chatbot and teletherapy acceptance in China
- Clinical role did not moderate any need–acceptance association

## Abstract

Artificial intelligence (AI) is increasingly used in mental health care, yet little is known about the psychological factors associated with its acceptance. Drawing on self-determination theory, we examined whether experiences of autonomy, competence and relatedness in everyday use of AI-based technologies were associated with acceptance of an avatar-based AI therapist, an AI chatbot and human-delivered teletherapy, and whether these associations differed by country and clinical role. Survey data from 1,568 clinicians and patients in China (*n* = 485) and the United States (*n* = 1,083) were analysed with regression models adjusting for country, age, gender and positive and negative general attitudes toward AI. Relatedness was the most consistent correlate: participants who felt that technology connected them with others reported greater acceptance of all three formats. Competence was associated with greater acceptance of teletherapy only, and autonomy was not associated with acceptance of any format. Country moderated three associations. Relatedness was more strongly associated with acceptance of the AI chatbot and of teletherapy in China than in the United States, where its association with teletherapy acceptance was not significant, and competence was negatively associated with AI chatbot acceptance in the United States only. Clinical role did not moderate any association after correction for multiple testing. The relational side of people's experience with technology, more than their sense of control or capability, appears to be associated with openness to technology-mediated mental health care, particularly in China. Experimental studies should test whether relationally supportive design increases acceptance.

**Keywords:** Self-determination theory; Artificial intelligence; Chatbots; Teletherapy; Technology acceptance; Cross-cultural comparison

## 1. Introduction

Digital mental health interventions (DMHIs) expand the ways people can access psychological support, but their value depends partly on whether prospective users accept and engage with them. Since the COVID-19 pandemic, teletherapy via videoconferencing has been widely implemented as a complement to in-person care [1, 2]. Advances in artificial intelligence (AI) have added conversational and embodied formats. Chatbot-based DMHIs are text- or voice-based conversational agents that provide psychoeducation, symptom support or structured therapeutic exercises, whereas avatar-based DMHIs interact with users through an embodied, visually represented agent [3, 4, 5]. These formats may differ not only in delivery but also in how users experience interpersonal presence, ease of use and emotional fit.

AI-powered mental health tools have attracted growing research attention [4, 6, 7]. Trials suggest that conversational agents can produce short-term symptom relief in some groups [5, 8], but an intervention can only be effective if it is accepted and used. Using an AI agent for mental health raises questions of trust and psychological safety [9]: users may worry about the transparency of algorithms or data usage, or doubt that a non-human “therapist” can understand them. Acceptance of AI-based mental health interventions among US clinicians, patients and members of the general community, including the US participants of the present study, has been described elsewhere [10]. Understanding which user experiences accompany acceptance is also a design question: it indicates which aspects of human–AI interaction may matter when AI-based services are developed and introduced into mental health care.

The sociotechnical context also matters. China and the United States are often described as leaders in AI development and deployment [11]. Although “AI arms race” narratives oversimplify global interdependencies [12], the two countries differ in AI governance and in their public-facing technology ecosystems, which makes them informative contexts for asking whether the factors associated with acceptance of AI-based mental health tools operate similarly across settings.

Research on technology acceptance in health care has often drawn on the Unified Theory of Acceptance and Use of Technology (UTAUT), which emphasises performance expectancy, effort expectancy, social influence and facilitating conditions [13], and on related technology acceptance models that also point to professional role, workflow fit and trust [14]. These models focus on instrumental appraisals of a technology, and much of the evidence comes from Western, and especially US, samples. Acceptance may also depend on how people experience technology in relation to their basic psychological needs.

Self-determination theory (SDT) proposes three basic psychological needs: autonomy, a sense of volition and self-direction; competence, a sense of effectiveness; and relatedness, a sense of connection and belonging [15, 16]. Need satisfaction is consistently associated with health-related motivation and behaviour [17]. Digital technologies can support or frustrate each need: technology use may feel volitional or intrusive, may strengthen or undermine a sense of capability, and may help users feel connected to important others or not [18]. Peters et al. [18] developed the Technology Effects on Need Satisfaction (TENS) measures to capture these experiences, including a life-level measure (TENS-Life) of how technology use affects need satisfaction in everyday life.

Bergdahl et al. [19] applied TENS-Life to attitudes toward AI in six European countries and in a Finnish longitudinal sample. Competence and relatedness were positively associated with positive attitudes toward AI in every country, autonomy only in Finland, and all three needs were negatively associated with negative attitudes toward AI; over time, increases in autonomy and relatedness were followed by more positive and less negative attitudes. Whether such technology-related need experiences are also associated with acceptance of specific AI-based mental health interventions, beyond general attitudes toward AI, is not known, nor whether the associations are similar in China and the United States. The cultural literature suggests they may not be: cultural orientations differ in the weight placed on relationality and interdependence versus independence and self-reliance [20, 21], and the role of such values in technology acceptance varies across national contexts [22]. The associations between need experiences and acceptance might therefore differ between China and the United States.

In this study, autonomy, competence and relatedness were assessed in relation to participants' experiences with AI-based technologies in general. We examined their associations with acceptance of two AI-delivered formats, an avatar-based AI therapist and an AI chatbot, and of human-delivered teletherapy. Teletherapy was included as a benchmark: it is technology-mediated but delivered by a human clinician, so comparing it with the AI formats shows whether need experiences with technology relate to acceptance of technology-mediated care generally or of AI-delivered care specifically.

We addressed three research questions. RQ1: Are technology-related autonomy, competence and relatedness associated with acceptance of each format after accounting for country, age, gender and positive and negative general attitudes toward AI? RQ2: Does country moderate these associations? RQ3: Does clinical role (clinician vs. patient) moderate them? Consistent with SDT and with Bergdahl et al. [19], we expected greater need satisfaction to be associated with greater acceptance (Hypothesis 1). RQ2 and RQ3 were exploratory, and no directional hypotheses were specified.

## 2. Method

### 2.1. Participants and procedure

Data came from two cross-sectional online surveys of clinicians and patients conducted in China and the United States as part of a broader study of acceptance of technology-mediated mental health interventions, preregistered on the Open Science Framework (https://osf.io/qz48m). US participants were recruited through Prolific and Chinese participants through Tencent Wenjuan, a China-based survey platform; participants were reimbursed at the platforms' standard rates. Data collection took place from January to April 2025 in China and from 15 July 2024 to 13 January 2025 in the United States. The survey was reviewed and deemed exempt by Yeshiva University’s Institutional Review Board (#1-1758995-1). All participants provided informed consent before beginning the survey.

The Chinese data set contained 485 participants (269 clinicians and 216 patients), all of whom had completed the questionnaire in more than 600 seconds, the screening criterion applied by the Chinese team. The US data set contained 1,857 participants, of whom 642 were members of the general community who were neither clinicians nor patients and were not part of this study. Of the 1,215 US clinicians and patients, 132 were excluded because at least one study variable was missing. The analytic sample therefore included every clinician and patient with complete data on all study variables: 1,568 participants (485 in China and 1,083 in the United States; 926 clinicians and 642 patients). No values were imputed. Completion of the full survey was not required, because later survey sections were not used; 18 US participants with complete study data had not reached the end of the survey. The Chinese survey included one attention-check item; the US survey did not. Sample characteristics are shown in Table 1.

**Table 1.** *Sample characteristics by country and clinical role.*

| Characteristic | China, clinicians | China, patients | China, total | United States, clinicians | United States, patients | United States, total | Total |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| n | 269 | 216 | 485 | 657 | 426 | 1,083 | 1,568 |
| Age, M (SD) | 28.9 (7.5) | 29.9 (8.3) | 29.4 (7.9) | 36.8 (11.0) | 38.3 (11.0) | 37.4 (11.0) | 34.9 (10.8) |
| Gender, n (%) |  |  |  |  |  |  |  |
|   Woman | 143 (53.2) | 108 (50.0) | 251 (51.8) | 376 (57.2) | 245 (57.5) | 621 (57.3) | 872 (55.6) |
|   Man | 123 (45.7) | 105 (48.6) | 228 (47.0) | 267 (40.6) | 153 (35.9) | 420 (38.8) | 648 (41.3) |
|   Another gender identity | 3 (1.1) | 3 (1.4) | 6 (1.2) | 14 (2.1) | 28 (6.6) | 42 (3.9) | 48 (3.1) |
| Education, n (%) |  |  |  |  |  |  |  |
|   High school or less | 23 (8.6) | 23 (10.6) | 46 (9.5) | 21 (3.2) | 112 (26.3) | 133 (12.3) | 179 (11.4) |
|   Associate degree | 50 (18.6) | 47 (21.8) | 97 (20.0) | 43 (6.5) | 58 (13.6) | 101 (9.3) | 198 (12.6) |
|   Bachelor's degree | 148 (55.0) | 115 (53.2) | 263 (54.2) | 210 (32.0) | 152 (35.7) | 362 (33.4) | 625 (39.9) |
|   Master's degree | 42 (15.6) | 27 (12.5) | 69 (14.2) | 302 (46.0) | 77 (18.1) | 379 (35.0) | 448 (28.6) |
|   Doctoral or professional degree | 6 (2.2) | 4 (1.9) | 10 (2.1) | 71 (10.8) | 18 (4.2) | 89 (8.2) | 99 (6.3) |
|   Other | 0 (0.0) | 0 (0.0) | 0 (0.0) | 10 (1.5) | 9 (2.1) | 19 (1.8) | 19 (1.2) |

<sub>*Note.* Gender was self-reported; “another gender identity” combines non-binary and other responses. Education categories were harmonised across the two surveys. Percentages are within columns.</sub>

The Chinese versions of the scales were forward- and back-translated by two bilingual researchers specializing in mental health, and discrepancies were resolved by consensus.

### 2.2. Measures

*Technology-related psychological needs.* Need satisfaction was measured with the nine-item version of TENS-Life [18] used by Bergdahl et al. [19], with three items per need (one of the four original autonomy items is omitted in this version). Participants were instructed: “Reflect on your experience using AI-based technologies (e.g., ChatGPT, automated notes, scheduling apps, virtual assistants, smart watches) and rate your agreement with the following statements.” Items were rated from 1 (totally disagree) to 7 (totally agree). The three autonomy items describe technology use as intrusive or controlling (e.g., “The new technologies intrude in my life”), and the three competence items describe technology use as undermining confidence (e.g., “Using the new technologies has lowered my confidence”). These items are negatively worded and were reverse-scored (8 − x), so higher scores indicate greater autonomy and competence satisfaction. The relatedness items describe technology use as fostering connection (e.g., “Using the new technologies has helped me feel close and connected with other people who are important to me”). Because of a survey administration error, the third relatedness item was not shown to US clinicians and patients, so relatedness was scored as the mean of the two items available for all participants. Cronbach's α was .82 for autonomy (China .67, United States .82), .92 for competence (.87, .92) and .89 for relatedness (.74, .91).

*Acceptance.* Acceptance of each format was measured with the UTAUT-AI-DMHI [23], an adaptation of UTAUT for AI-based and digital mental health interventions for which initial validation evidence has been reported. The questionnaire contained 26 items for each format; the 17 items retained for the UTAUT-AI-DMHI were scored. Items were rated from 1 (strongly disagree) to 5 (strongly agree); negatively worded items were reverse-scored (6 − x). One item could not be used. The English item 20 reads “As a client, I would miss the humanness in a/an [AI therapist]”, implying that the AI lacks humanness, whereas the Chinese version reads “As a client, I would miss the AI virtual therapist's humanness”, attributing humanness to the AI. After reverse-scoring, item 20 correlated negatively with the remaining items in all three Chinese formats (corrected item–rest r from −.34 to −.24) but positively in the US formats (.45 to .52; Supplementary Table S11). Because the item did not measure the same content in the two languages, acceptance was scored as the mean of the remaining 16 items in both countries, so that higher scores indicate greater acceptance (range 1–5). Cronbach's α was .81 (China) and .90 (United States) for the avatar-based AI therapist, .81 and .88 for the AI chatbot, and .78 and .84 for teletherapy (Supplementary Table S3). Results with the original 17-item scores are reported as a sensitivity analysis.

*General attitudes toward AI.* The four-item positive and four-item negative subscales of the General Attitudes towards Artificial Intelligence Scale (GAAIS) [24] were rated from 1 (strongly disagree) to 5 (strongly agree) and scored separately, as in Bergdahl et al. [19], because positive and negative attitudes toward AI can coexist rather than forming one continuum. Higher scores indicate stronger positive or negative attitudes. α was .87 for the positive subscale (China .84, United States .88) and .85 for the negative subscale (.91, .82).

*Demographic characteristics.* Participants reported their age, gender (woman, man, another gender identity) and highest level of education. Chinese clinicians and patients completed separate versions of the survey. US clinicians and patients were identified with the study team's screening variables; the few participants who met both sets of criteria were classified as clinicians.

### 2.3. Statistical analysis

Analyses were conducted in Python 3.10.12 with pandas 2.3.3, statsmodels 0.15.0 [25] and SciPy 1.15.3 [26]. China and the United States were compared on demographic characteristics with Welch t tests and χ² tests (without continuity correction), and on the study variables with Welch t tests and Cohen's d, with Benjamini–Hochberg correction across the eight study variables. Correlations among the study variables were computed separately within each country, because pooled correlations would combine within-country associations with the large between-country differences in means.

For each acceptance outcome we estimated ordinary least squares regression models with HC3 heteroskedasticity-consistent standard errors, t-based tests and 95% confidence intervals. Autonomy, competence and relatedness were entered simultaneously. All models adjusted for age, gender (woman as the reference category) and the positive and negative GAAIS subscales, so that need associations were estimated over and above general attitudes toward AI. Continuous predictors were mean-centred. For RQ1, country was included as a covariate, because the two samples differed substantially in both the needs and acceptance and pooled estimates would otherwise mix within- and between-country associations. For RQ2, the three needs, country (China as reference) and all three need × country products were entered in one model per outcome. For RQ3, the three needs, clinical role (clinician as reference) and all three need × role products were entered in one model per outcome, adjusting additionally for country.

Within each analysis, the nine focal tests (three needs × three outcomes) were corrected with the Benjamini–Hochberg false discovery rate procedure [27]; we report p and q values and interpret associations with *q* < .05. Simple slopes in each group were estimated as linear combinations of the coefficients of the interaction model, with 95% confidence intervals [28, 29], so that the difference between two group slopes equals the interaction coefficient; simple slopes were not adjusted for multiple testing and were used to describe interactions that were significant after correction. Variance inflation factors for the need terms did not exceed 2.49 in the RQ1 models; in the interaction models they reached 10.15 (RQ2) and 4.35 (RQ3), reflecting the overlap between each need's reference-group slope and its product term rather than collinearity among the needs (Supplementary Table S12). Full coefficient tables for all models are given in Supplementary Tables S13–S15.

Five sensitivity analyses were conducted: the RQ1 models without the country covariate; within China, where all three relatedness items were available, the two-item compared with the three-item relatedness score; in the pooled sample, a prorated relatedness score (the mean of each participant's available relatedness items); the RQ1 and RQ2 models with the original 17-item acceptance scores; and the RQ1 and RQ2 models excluding the Chinese participants who failed the attention-check item.

## 3. Results

### 3.1. Sample characteristics and descriptive statistics

Chinese participants were younger than US participants (*M* = 29.4 vs. 37.4 years, Welch *t*(1268.8) = −16.40, *p* < .001), and the samples differed in gender, χ²(2) = 15.00, *p* < .001, and education, χ²(5) = 148.07, *p* < .001; the proportion of clinicians did not differ significantly, χ²(1) = 3.75, *p* = .053 (Table 1; Supplementary Table S1).

Table 2 shows descriptive statistics by country and the within-country correlations. US participants reported greater technology-related autonomy (*d* = −0.98) and competence (*d* = −0.93), and Chinese participants greater relatedness (*d* = 0.64). Chinese participants reported more positive (*d* = 0.22) and more negative (*d* = 0.26) general attitudes toward AI, greater acceptance of the avatar-based AI therapist (*d* = 0.81) and the AI chatbot (*d* = 1.01), and lower acceptance of teletherapy (*d* = −0.86); all differences had *q* < .001. Internal consistency was acceptable to excellent for all scales except autonomy in the Chinese sample (α = .67).

**Table 2.** *Descriptive statistics by country and within-country correlations among study variables.*

| Variable | China M (SD) | United States M (SD) | d | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1. Autonomy | 3.60 (1.18) | 5.04 (1.58) | −0.98 | — | .72** | −.35** | .01 | −.17** | −.20** | −.16** | .25** |
| 2. Competence | 4.09 (1.50) | 5.53 (1.57) | −0.93 | .57** | — | −.26** | .05 | −.24** | −.15** | −.13** | .29** |
| 3. Relatedness | 4.72 (1.25) | 3.61 (1.91) | 0.64 | −.39** | −.19** | — | .42** | −.26** | .46** | .43** | .02 |
| 4. GAAIS positive | 3.98 (0.79) | 3.79 (0.86) | 0.22 | −.20** | .11* | .36** | — | −.48** | .42** | .40** | .21** |
| 5. GAAIS negative | 2.84 (1.12) | 2.58 (1.00) | 0.26 | −.36** | −.58** | .06 | −.03 | — | −.38** | −.36** | −.13** |
| 6. Avatar acceptance | 3.30 (0.51) | 2.73 (0.77) | 0.81 | −.18** | .09 | .53** | .46** | −.11* | — | .85** | −.05 |
| 7. Chatbot acceptance | 3.32 (0.50) | 2.65 (0.73) | 1.01 | −.15** | .14** | .52** | .46** | −.15** | .84** | — | −.05 |
| 8. Teletherapy acceptance | 3.33 (0.47) | 3.82 (0.61) | −0.86 | −.14** | .11* | .50** | .46** | −.14** | .78** | .76** | — |

<sub>*Note.* China *n* = 485, United States *n* = 1,083. *d* = Cohen's *d* for China minus United States (pooled SD). Correlations below the diagonal are for China and above the diagonal for the United States. Autonomy, competence and relatedness range 1–7; GAAIS subscales and acceptance range 1–5. Acceptance scores are 16-item means. \* *p* < .05. \*\* *p* < .01.</sub>

### 3.2. RQ1: Associations between psychological needs and acceptance

Table 3 and Fig. 1 show the RQ1 models (R² = .45, .44 and .27 for the avatar-based AI therapist, AI chatbot and teletherapy). Relatedness was positively associated with acceptance of all three formats: the avatar-based AI therapist (*B* = 0.117, 95% CI [0.094, 0.140], *p* < .001, *q* < .001), the AI chatbot (*B* = 0.107, 95% CI [0.085, 0.130], *p* < .001, *q* < .001) and teletherapy (*B* = 0.036, 95% CI [0.016, 0.056], *p* < .001, *q* = .001). Competence was positively associated with acceptance of teletherapy (*B* = 0.076, 95% CI [0.049, 0.102], *p* < .001, *q* < .001) but not with acceptance of the avatar-based AI therapist (*q* = .156) or the AI chatbot (*q* = .201). Autonomy was not associated with acceptance of any format after correction (all *q* ≥ .093). Hypothesis 1 was therefore supported for relatedness, partly supported for competence and not supported for autonomy.

**Table 3.** *Associations of psychological needs with acceptance (RQ1).*

| Outcome | Predictor | B | SE | 95% CI | p | q |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Avatar-based AI therapist | Autonomy | −0.030 | 0.015 | [−0.060, 0.000] | .052 | .093 |
|  | Competence | −0.021 | 0.014 | [−0.048, 0.006] | .121 | .156 |
|  | Relatedness | 0.117 | 0.012 | [0.094, 0.140] | < .001 | < .001 |
| AI chatbot | Autonomy | −0.018 | 0.015 | [−0.048, 0.011] | .223 | .223 |
|  | Competence | −0.019 | 0.014 | [−0.046, 0.009] | .179 | .201 |
|  | Relatedness | 0.107 | 0.011 | [0.085, 0.130] | < .001 | < .001 |
| Teletherapy | Autonomy | 0.023 | 0.014 | [−0.004, 0.050] | .091 | .136 |
|  | Competence | 0.076 | 0.013 | [0.049, 0.102] | < .001 | < .001 |
|  | Relatedness | 0.036 | 0.010 | [0.016, 0.056] | < .001 | .001 |

<sub>*Note.* *N* = 1,568. Ordinary least squares regression with HC3 standard errors; one model per outcome with the three needs entered simultaneously, adjusting for country, age, gender and the positive and negative GAAIS subscales. Continuous predictors were mean-centred. *B* = unstandardised coefficient; CI = confidence interval; *q* = Benjamini–Hochberg false-discovery-rate-adjusted p across the nine tests.</sub>

![Figure 1](data/output/figures/03_analysis/Figure_1.png)

**Fig. 1.** Associations of technology-related autonomy, competence and relatedness with acceptance of each format (RQ1). Points are unstandardised regression coefficients with 95% confidence intervals (HC3), from models adjusting for the other two needs, country, age, gender and the positive and negative GAAIS subscales. *N* = 1,568.

Without the country covariate (sensitivity analysis), autonomy and competence were negatively associated with acceptance of both AI formats and positively associated with acceptance of teletherapy (all *q* < .05; Supplementary Table S7). These associations did not persist once country was taken into account, which is consistent with their reflecting the between-country differences shown in Table 2 (higher autonomy and competence, lower AI acceptance and higher teletherapy acceptance in the United States) rather than associations within the samples.

### 3.3. RQ2: Moderation by country

Three of the nine need × country interactions were significant after correction (Table 4, Fig. 2). The relatedness × country interaction was significant for teletherapy (*B* = −0.158, 95% CI [−0.203, −0.113], *p* < .001, *q* < .001) and for the AI chatbot (*B* = −0.061, 95% CI [−0.107, −0.015], *p* = .009, *q* = .026) but not for the avatar-based AI therapist (*B* = −0.045, 95% CI [−0.093, 0.002], *p* = .063, *q* = .142). Relatedness was positively associated with acceptance of teletherapy in China (*B* = 0.169, 95% CI [0.127, 0.211], *p* < .001) but not in the United States (*B* = 0.011, 95% CI [−0.011, 0.032], *p* = .322). For the AI chatbot, relatedness was positively associated with acceptance in both countries, more strongly in China (*B* = 0.160, 95% CI [0.119, 0.201]) than in the United States (*B* = 0.099, 95% CI [0.074, 0.123]; both *p* < .001).

**Table 4.** *Moderation of need–acceptance associations by country (RQ2).*

| Outcome | Predictor | B | SE | 95% CI | p | q | Slope, China | p, China | Slope, United States | p, United States |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Avatar-based AI therapist | Autonomy × country | 0.011 | 0.032 | [−0.052, 0.075] | .722 | .722 | −0.033 [−0.084, 0.018] | .202 | −0.022 [−0.059, 0.015] | .250 |
|  | Competence × country | −0.039 | 0.025 | [−0.088, 0.010] | .117 | .211 | 0.003 [−0.034, 0.040] | .856 | −0.036 [−0.071, −0.001] | .044 |
|  | Relatedness × country | −0.045 | 0.024 | [−0.093, 0.002] | .063 | .142 | 0.156 [0.113, 0.198] | < .001 | 0.110 [0.085, 0.135] | < .001 |
| AI chatbot | Autonomy × country | 0.027 | 0.030 | [−0.032, 0.086] | .369 | .433 | −0.030 [−0.078, 0.017] | .213 | −0.003 [−0.039, 0.032] | .864 |
|  | Competence × country | −0.068 | 0.025 | [−0.116, −0.020] | .006 | .026 | 0.025 [−0.013, 0.062] | .199 | −0.043 [−0.077, −0.010] | .012 |
|  | Relatedness × country | −0.061 | 0.023 | [−0.107, −0.015] | .009 | .026 | 0.160 [0.119, 0.201] | < .001 | 0.099 [0.074, 0.123] | < .001 |
| Teletherapy | Autonomy × country | 0.041 | 0.030 | [−0.018, 0.101] | .172 | .258 | −0.009 [−0.059, 0.041] | .724 | 0.033 [0.000, 0.065] | .050 |
|  | Competence × country | 0.021 | 0.024 | [−0.026, 0.069] | .385 | .433 | 0.057 [0.020, 0.093] | .002 | 0.078 [0.045, 0.111] | < .001 |
|  | Relatedness × country | −0.158 | 0.023 | [−0.203, −0.113] | < .001 | < .001 | 0.169 [0.127, 0.211] | < .001 | 0.011 [−0.011, 0.032] | .322 |

<sub>*Note.* *N* = 1,568. One model per outcome including the three needs, country (China = reference) and the three need × country products, adjusting for age, gender and the GAAIS subscales. Interaction *B* = United States slope minus China slope. Slopes are conditional need associations within each country from the same model, with 95% CIs. q values are false-discovery-rate-adjusted across the nine interaction tests.</sub>

![Figure 2](data/output/figures/03_analysis/Figure_2.png)

**Fig. 2.** Conditional associations of each need with acceptance in China (circles) and the United States (squares), derived from the country-moderation models (RQ2). Points are simple slopes with 95% confidence intervals (HC3). Relatedness × country interactions were significant for the AI chatbot and teletherapy, and the competence × country interaction for the AI chatbot (*q* < .05).

The competence × country interaction was significant for the AI chatbot (*B* = −0.068, 95% CI [−0.116, −0.020], *p* = .006, *q* = .026). Competence was negatively associated with AI chatbot acceptance in the United States (*B* = −0.043, 95% CI [−0.077, −0.010], *p* = .012) and not associated with it in China (*B* = 0.025, 95% CI [−0.013, 0.062], *p* = .199). A similar but non-significant pattern was seen for the avatar-based AI therapist (interaction *q* = .211; United States slope *B* = −0.036, 95% CI [−0.071, −0.001]). No autonomy × country interaction was significant (all *q* ≥ .258).

### 3.4. RQ3: Moderation by clinical role

No need × role interaction was significant after correction (Table 5). The smallest p value was for autonomy × role on acceptance of the avatar-based AI therapist (*B* = 0.077, 95% CI [0.017, 0.137], *p* = .012, *q* = .111). There was therefore no evidence that clinical role moderated the associations between psychological needs and acceptance; conditional slopes for clinicians and patients are given in Supplementary Table S16.

**Table 5.** *Moderation of need–acceptance associations by clinical role (RQ3).*

| Outcome | Predictor | B | SE | 95% CI | p | q | Slope, clinicians | p, clinicians | Slope, patients | p, patients |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Avatar-based AI therapist | Autonomy × role | 0.077 | 0.031 | [0.017, 0.137] | .012 | .111 | −0.064 [−0.103, −0.025] | .001 | 0.013 [−0.034, 0.060] | .594 |
|  | Competence × role | 0.014 | 0.026 | [−0.037, 0.065] | .593 | .673 | −0.024 [−0.059, 0.011] | .182 | −0.010 [−0.050, 0.030] | .625 |
|  | Relatedness × role | 0.011 | 0.020 | [−0.029, 0.050] | .598 | .673 | 0.113 [0.084, 0.142] | < .001 | 0.123 [0.092, 0.154] | < .001 |
| AI chatbot | Autonomy × role | 0.054 | 0.030 | [−0.004, 0.113] | .069 | .208 | −0.042 [−0.082, −0.003] | .037 | 0.012 [−0.032, 0.056] | .586 |
|  | Competence × role | 0.036 | 0.026 | [−0.015, 0.086] | .164 | .369 | −0.031 [−0.067, 0.005] | .090 | 0.005 [−0.034, 0.043] | .815 |
|  | Relatedness × role | 0.015 | 0.020 | [−0.024, 0.053] | .454 | .673 | 0.101 [0.073, 0.129] | < .001 | 0.116 [0.085, 0.146] | < .001 |
| Teletherapy | Autonomy × role | 0.056 | 0.028 | [0.001, 0.111] | .048 | .208 | −0.007 [−0.040, 0.026] | .676 | 0.049 [0.004, 0.094] | .033 |
|  | Competence × role | −0.027 | 0.025 | [−0.076, 0.022] | .280 | .504 | 0.090 [0.058, 0.121] | < .001 | 0.063 [0.022, 0.103] | .002 |
|  | Relatedness × role | −0.005 | 0.019 | [−0.042, 0.032] | .784 | .784 | 0.039 [0.015, 0.062] | .001 | 0.034 [0.003, 0.065] | .033 |

<sub>*Note.* *N* = 1,568. One model per outcome including the three needs, clinical role (clinician = reference) and the three need × role products, adjusting for country, age, gender and the GAAIS subscales. Interaction *B* = patient slope minus clinician slope. Slopes are conditional need associations within each role from the same model, with 95% CIs. q values are false-discovery-rate-adjusted across the nine interaction tests.</sub>

### 3.5. Sensitivity analyses

In China, the two-item and three-item relatedness scores correlated *r* = .963 (*n* = 485), and their coefficients were nearly identical (e.g., avatar-based AI therapist: *B* = 0.174 vs. 0.179). In the pooled sample, the prorated relatedness score gave the same results as the two-item score (e.g., *B* = 0.117 vs. 0.117). With the original 17-item acceptance scores, the RQ1 results were unchanged, and the relatedness × country interaction for teletherapy and the competence × country interaction for the AI chatbot remained significant; the relatedness × country interaction for the AI chatbot was in the same direction but did not survive correction (*B* = −0.044, 95% CI [−0.086, −0.001], *p* = .043, *q* = .129). Excluding the 33 Chinese participants who failed the attention-check item (*N* = 1,535) did not change which associations or interactions were significant. Results of all sensitivity analyses are given in Supplementary Tables S7–S10.

## 4. Discussion

This study examined whether autonomy, competence and relatedness experienced in everyday use of AI-based technologies were associated with acceptance of two AI-delivered mental health formats and of human-delivered teletherapy among clinicians and patients in China and the United States. Relatedness was the most consistent correlate of acceptance, over and above general attitudes toward AI. Competence was associated with acceptance of teletherapy only, and autonomy was not associated with acceptance of any format. Country moderated the relatedness associations for teletherapy and the AI chatbot and the competence association for the AI chatbot, whereas clinical role moderated none.

### 4.1. Relatedness and acceptance of AI-delivered care

Participants who reported that AI-based technologies helped them feel connected to important others or to a broader community expressed greater acceptance of an avatar-based AI therapist and an AI chatbot, after adjustment for general attitudes toward AI. This is consistent with Bergdahl et al. [19], who found that technology-related relatedness was associated with more positive attitudes toward AI in six European countries and preceded increases in positive attitudes over time. The present findings extend that work from general attitudes to acceptance of specific AI-delivered mental health interventions, and to clinicians and patients in China and the United States.

The relatedness items describe connection with other people through technology. People who already experience technology as a medium for establishing or maintaining relationships may be more ready to treat an AI agent as a social partner. People apply social rules to interactive technologies with little prompting [30], and users of a fully automated mental health chatbot have reported bonds with it, within days of first use, of a strength similar to those reported in human-delivered therapy [31]. Because the alliance is associated with outcomes in teletherapy [32] and therapists experience relational qualities differently across formats [33], the expectation that some form of relationship is possible may be a precondition for accepting AI in a therapeutic role.

The relatedness association was not specific to AI. It was also present for teletherapy, but only in China; in the United States, relatedness was unrelated to teletherapy acceptance. A plausible reading is that, for US participants, teletherapy is an established way of reaching a human clinician, so their acceptance of it may depend less on how socially connecting they find technology in general. For Chinese participants, among whom acceptance of teletherapy was lower and acceptance of the AI formats higher than in the United States, teletherapy may be appraised more like other new digital formats, so the same relational experiences may inform acceptance of all three. These interpretations are post hoc.

### 4.2. Competence and autonomy

Competence was associated with greater acceptance of teletherapy in both countries but not with acceptance of the AI formats overall. A settled sense of capability with everyday technology may make it easier to use a digital channel to reach a human clinician, while being less relevant to whether one would hand the clinical role itself to an AI system. In the United States, competence was even negatively associated with acceptance of the AI chatbot. One possibility is that people who feel capable with technology are more aware of the limitations of current chatbots; another is that the association reflects other characteristics of US participants with high competence scores that were not measured here. This finding was not predicted and should be tested in future work.

Autonomy was not associated with acceptance of any format once country was taken into account. In models without country, both autonomy and competence appeared to be negatively associated with acceptance of the AI formats and positively with teletherapy acceptance, but this pattern was consistent with differences between the two samples: US participants scored higher on autonomy and competence, lower on AI acceptance and higher on teletherapy acceptance. Multi-country studies of technology acceptance therefore need to separate within- from between-country associations before interpreting pooled estimates. The lower internal consistency of the autonomy items in China (α = .67) may also have attenuated associations involving autonomy.

### 4.3. Country and clinical role

Two of the three moderation effects involved relatedness, which was more strongly associated with acceptance in China. This is consistent with accounts of greater emphasis on interdependence and relational connection in Chinese than in US cultural contexts [20, 21], although country here also stands for differences in health systems, AI ecosystems and recruitment platforms, and no cultural values were measured. Autonomy and competence were not more strongly associated with acceptance in the United States: autonomy was unrelated to acceptance in both countries, and competence was, if anything, negatively associated with AI chatbot acceptance among US participants. Clinical role did not significantly moderate any association. This null result does not show that clinicians and patients are alike, and the role-specific slopes in Supplementary Table S16 suggest questions for larger, preregistered tests.

### 4.4. Implications

The findings suggest that acceptance of AI-based mental health care is associated not only with general attitudes toward AI but also with how people experience technology in relation to connection with others. Implementation efforts might therefore emphasise the relational aspects of AI-based tools, for example how they connect users with human support, and may need to do so differently across countries. Experimental studies could compare otherwise equivalent versions of an AI-based tool that differ in relational language, opportunities for human contact, user choice or onboarding support, and test whether such features change intervention-specific need satisfaction and, in turn, acceptance and use. Because sustained engagement is a central challenge for DMHIs [34, 35], such studies should include behavioural outcomes such as uptake, adherence and dropout.

For technology design, the results suggest that the relational qualities of a system, such as whether it supports users' connections with other people, may matter for acceptance alongside the functional and usability features emphasised in acceptance models. The findings also have a societal dimension. AI-based mental health tools are often presented as a way to widen access to care. If acceptance is higher among people who already experience technology as connecting them with others, those who experience it as isolating may be less willing to use such tools, so uptake should be monitored across user groups and human-delivered alternatives should remain available.

### 4.5. Limitations

First, the data are cross-sectional, self-reported and drawn from online convenience samples, which precludes causal inference and generalisation to either national population; data-quality screening also differed between the countries (a completion-time criterion and an attention-check item were available only for the Chinese sample), although excluding Chinese participants who failed the attention check did not change the results. Second, psychological needs were assessed in relation to AI-based technologies in general, not in relation to the three formats evaluated; intervention-specific need satisfaction may relate to acceptance differently. Third, cross-country measurement equivalence was not formally tested [36]. The mistranslated acceptance item, the lower reliability of the autonomy items in China, and the different correlation between the two GAAIS subscales in the two countries (Table 2) indicate that some constructs may not function identically across languages; country differences in means should therefore be interpreted with caution. Fourth, one relatedness item was not administered to US participants, so relatedness was measured with two items, although the two- and three-item scores were nearly interchangeable in the Chinese sample.

## 5. Conclusion

Among clinicians and patients in China and the United States, the extent to which people experienced AI-based technologies as connecting them with others was the most consistent correlate of their acceptance of technology-mediated mental health care, particularly in China. Competence was positively associated with acceptance of human-delivered teletherapy only, and autonomy with acceptance of none. Future experimental research should test whether features that support relatedness can increase acceptance, uptake and sustained use of AI-based mental health interventions.

## Data availability

The de-identified analytic data set and the analysis code are available from the corresponding author on reasonable request.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the authors used Claude (Anthropic) to review analysis code, check reported values against the analysis output and edit the manuscript for language and clarity. After using these tools, the authors reviewed and edited the content as needed and take full responsibility for the content of the published article.

## Acknowledgements

None.

## Funding

Data collection in the United States was supported by the Dr. Nancy Hollander Research Fund (awarded to V.B.). Data collection in China received no external funding. The funder had no role in study design; in the collection, analysis and interpretation of data; in the writing of the report; or in the decision to submit the article for publication.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## CRediT authorship contribution statement

[To be confirmed by all authors before submission]

Zichen Zhao: Methodology, Software, Formal analysis, Data curation, Validation, Visualization, Writing – original draft, Writing – review & editing.

Katie Aafjes-van Doorn: Conceptualization, Investigation, Resources, Supervision, Project administration, Writing – review & editing.

Antonia Yuxin Hua: Investigation, Writing – original draft, Writing – review & editing.

Vera Békés: Conceptualization, Investigation, Methodology, Funding acquisition, Writing – review & editing.

## References

1. V. Békés, K. Aafjes-van Doorn, Psychotherapists' attitudes toward online therapy during the COVID-19 pandemic, J. Psychother. Integr. 30 (2020) 238–247. https://doi.org/10.1037/int0000214
2. T.R. Wind, M. Rijkeboer, G. Andersson, H. Riper, The COVID-19 pandemic: The 'black swan' for mental health care and a turning point for e-health, Internet Interv. 20 (2020) 100317. https://doi.org/10.1016/j.invent.2020.100317
3. I.C. Rehm, E. Foenander, K. Wallace, J.-A.M. Abbott, M. Kyrios, N. Thomas, What role can avatars play in e-mental health interventions? Exploring new models of client–therapist interaction, Front. Psychiatry 7 (2016) 186. https://doi.org/10.3389/fpsyt.2016.00186
4. A.N. Vaidyam, H. Wisniewski, J.D. Halamka, M.S. Kashavan, J.B. Torous, Chatbots and conversational agents in mental health: A review of the psychiatric landscape, Can. J. Psychiatry 64 (2019) 456–464. https://doi.org/10.1177/0706743719828977
5. Y. He, L. Yang, C. Qian, T. Li, Z. Su, Q. Zhang, X. Hou, Conversational agent interventions for mental health problems: Systematic review and meta-analysis of randomized controlled trials, J. Med. Internet Res. 25 (2023) e43862. https://doi.org/10.2196/43862
6. A.A. Abd-Alrazaq, A. Rababeh, M. Alajlani, B.M. Bewick, M. Househ, Effectiveness and safety of using chatbots to improve mental health: Systematic review and meta-analysis, J. Med. Internet Res. 22 (2020) e16021. https://doi.org/10.2196/16021
7. L. Laranjo, A.G. Dunn, H.L. Tong, A.B. Kocaballi, J. Chen, R. Bashir, D. Surian, B. Gallego, F. Magrabi, A.Y.S. Lau, E. Coiera, Conversational agents in healthcare: A systematic review, J. Am. Med. Inform. Assoc. 25 (2018) 1248–1258. https://doi.org/10.1093/jamia/ocy072
8. K.K. Fitzpatrick, A. Darcy, M. Vierhile, Delivering cognitive behavior therapy to young adults with symptoms of depression and anxiety using a fully automated conversational agent (Woebot): A randomized controlled trial, JMIR Ment. Health 4 (2017) e19. https://doi.org/10.2196/mental.7785
9. J. Torous, L.W. Roberts, Needed innovation in digital health and smartphone applications for mental health: Transparency and trust, JAMA Psychiatry 74 (2017) 437–438. https://doi.org/10.1001/jamapsychiatry.2017.0262
10. V. Békés, K. Aafjes-van Doorn, Who wants to have an AI therapist? Acceptance of using artificial intelligence for mental health interventions among clinicians, patients and the general community, Clin. Psychol. Psychother. 33 (2026) e70220. https://doi.org/10.1002/cpp.70220
11. K.-F. Lee, AI superpowers: China, Silicon Valley, and the new world order, Houghton Mifflin Harcourt, Boston, MA, 2018.
12. R. Zwetsloot, H. Toner, J. Ding, Beyond the AI arms race: America, China, and the dangers of zero-sum thinking, Foreign Affairs, 16 November 2018. https://www.foreignaffairs.com/reviews/review-essay/2018-11-16/beyond-ai-arms-race (accessed 3 November 2026).
13. V. Venkatesh, M.G. Morris, G.B. Davis, F.D. Davis, User acceptance of information technology: Toward a unified view, MIS Q. 27 (2003) 425–478. https://doi.org/10.2307/30036540
14. R.J. Holden, B.-T. Karsh, The technology acceptance model: Its past and its future in health care, J. Biomed. Inform. 43 (2010) 159–172. https://doi.org/10.1016/j.jbi.2009.07.002
15. E.L. Deci, R.M. Ryan, The "what" and "why" of goal pursuits: Human needs and the self-determination of behavior, Psychol. Inq. 11 (2000) 227–268. https://doi.org/10.1207/S15327965PLI1104_01
16. R.M. Ryan, E.L. Deci, Self-determination theory: Basic psychological needs in motivation, development, and wellness, Guilford Press, New York, NY, 2017. https://doi.org/10.1521/978.14625/28806
17. J.Y.Y. Ng, N. Ntoumanis, C. Thøgersen-Ntoumani, E.L. Deci, R.M. Ryan, J.L. Duda, G.C. Williams, Self-determination theory applied to health contexts: A meta-analysis, Perspect. Psychol. Sci. 7 (2012) 325–340. https://doi.org/10.1177/1745691612447309
18. D. Peters, R.A. Calvo, R.M. Ryan, Designing for motivation, engagement and wellbeing in digital experience, Front. Psychol. 9 (2018) 797. https://doi.org/10.3389/fpsyg.2018.00797
19. J. Bergdahl, R. Latikka, M. Celuch, I. Savolainen, E. Soares Mantere, N. Savela, A. Oksanen, Self-determination and attitudes toward artificial intelligence: Cross-national and longitudinal perspectives, Telemat. Inform. 82 (2023) 102013. https://doi.org/10.1016/j.tele.2023.102013
20. H.R. Markus, S. Kitayama, Culture and the self: Implications for cognition, emotion, and motivation, Psychol. Rev. 98 (1991) 224–253. https://doi.org/10.1037/0033-295X.98.2.224
21. G. Hofstede, Culture's consequences: Comparing values, behaviors, institutions and organizations across nations, 2nd ed., Sage Publications, Thousand Oaks, CA, 2001.
22. M. Srite, E. Karahanna, The role of espoused national cultural values in technology acceptance, MIS Q. 30 (2006) 679–704. https://doi.org/10.2307/25148745
23. V. Békés, B. Bőthe, K. Aafjes-van Doorn, Acceptance of using artificial intelligence and digital technology for mental health interventions: The development and initial validation of the UTAUT-AI-DMHI, Clin. Psychol. Psychother. 32 (2025) e70085. https://doi.org/10.1002/cpp.70085
24. A. Schepman, P. Rodway, Initial validation of the general attitudes towards Artificial Intelligence Scale, Comput. Hum. Behav. Rep. 1 (2020) 100014. https://doi.org/10.1016/j.chbr.2020.100014
25. S. Seabold, J. Perktold, Statsmodels: Econometric and statistical modeling with Python, in: Proc. 9th Python Sci. Conf., 2010, pp. 92–96. https://doi.org/10.25080/Majora-92bf1922-011
26. P. Virtanen, R. Gommers, T.E. Oliphant, M. Haberland, T. Reddy, D. Cournapeau, et al., SciPy 1.0: Fundamental algorithms for scientific computing in Python, Nat. Methods 17 (2020) 261–272. https://doi.org/10.1038/s41592-019-0686-2
27. Y. Benjamini, Y. Hochberg, Controlling the false discovery rate: A practical and powerful approach to multiple testing, J. R. Stat. Soc. Ser. B (Methodol.) 57 (1995) 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
28. L.S. Aiken, S.G. West, Multiple regression: Testing and interpreting interactions, Sage Publications, Newbury Park, CA, 1991.
29. J. Jaccard, R. Turrisi, Interaction effects in multiple regression, 2nd ed., Sage Publications, Thousand Oaks, CA, 2003.
30. C. Nass, Y. Moon, Machines and mindlessness: Social responses to computers, J. Soc. Issues 56 (2000) 81–103. https://doi.org/10.1111/0022-4537.00153
31. A. Darcy, J. Daniels, D. Salinger, P. Wicks, A. Robinson, Evidence of human-level bonds established with a digital conversational agent: Cross-sectional, retrospective observational study, JMIR Form. Res. 5 (2021) e27868. https://doi.org/10.2196/27868
32. K. Aafjes-van Doorn, D.S. Spina, S.J. Horne, V. Békés, The association between quality of therapeutic alliance and treatment outcomes in teletherapy: A systematic review and meta-analysis, Clin. Psychol. Rev. 110 (2024) 102430. https://doi.org/10.1016/j.cpr.2024.102430
33. K. Aafjes-van Doorn, V. Békés, X. Luo, C.J. Hopwood, Therapists' perception of the working alliance, real relationship and therapeutic presence in in-person therapy versus tele-therapy, Psychother. Res. 34 (2024) 574–588. https://doi.org/10.1080/10503307.2023.2193299
34. J. Borghouts, E. Eikey, G. Mark, C. De Leon, S.M. Schueller, M. Schneider, N. Stadnick, K. Zheng, D. Mukamel, D.H. Sorkin, Barriers to and facilitators of user engagement with digital mental health interventions: Systematic review, J. Med. Internet Res. 23 (2021) e24387. https://doi.org/10.2196/24387
35. O. Perski, A. Blandford, R. West, S. Michie, Conceptualising engagement with digital behaviour change interventions: A systematic review using principles from critical interpretive synthesis, Transl. Behav. Med. 7 (2017) 254–267. https://doi.org/10.1007/s13142-016-0453-1
36. R.J. Vandenberg, C.E. Lance, A review and synthesis of the measurement invariance literature: Suggestions, practices, and recommendations for organizational research, Organ. Res. Methods 3 (2000) 4–70. https://doi.org/10.1177/109442810031002
