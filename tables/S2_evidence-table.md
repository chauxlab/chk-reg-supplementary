# S2. Evidence table

Structured extraction for the 73 studies analyzed in the review (one entry per study). `E-xxx` is the study identifier used in the manuscript; `Ref.` is its number in the reference list. Inference levels (1–4) follow the definitions in Section 1 and Table 1 of the manuscript. Statements that something was not found, shown or examined refer to the text examined during extraction. The same content is provided as a CSV file (`S2_evidence-table.csv`).

## E-001 (Ref. 71)

Niebel, D.; Fröhlich, A.; Zarbl, R.; Fietz, S.; de Vos, L.; Vogt, T.J.; Dietrich, J.; Sirokay, J.; Kuster, P.; Saavedra, G.; Ramírez Valladolid, S.; Hoffmann, F.; Strieth, S.; Landsberg, J.; Dietrich, D. DNA methylation regulates TIGIT expression within the melanoma microenvironment, is prognostic for overall survival, and predicts progression-free survival in patients treated with anti-PD-1 immunotherapy. Clin Epigenetics 2022, 14, 50. https://doi.org/10.1186/s13148-022-01270-2

DOI: 10.1186/s13148-022-01270-2 · PMID: 35410311

- **Design:** retrospective cohort analysis with public and own data; minimal pharmacological perturbation in one line
- **Context:** melanoma; TIGIT
- **Population / model:** TCGA N=470; UKB without ICB N=94; UKB with ICB N=43; Liu N=128; scRNA-seq (Tirosh); 59 melanoma lines; 28 leukocyte samples; A375 line with decitabine
- **Cohort / independence:** TCGA-SKCM; UKB-nonICB; UKB-ICB; Liu2019; Tirosh-scRNA (Bonn group: the same group published methylation of CTLA4, LAG3, PD-1 and PD-L1; not independent of those series)
- **Methods:** methylation (CpG; Spearman ρ versus mRNA); expression; scRNA-seq; IHC (H-score); decitabine treatment
- **Finding:** TIGIT CpG methylation correlates inversely with its mRNA (ρ = −0.76 for CpG5) and, according to the authors, is associated with survival and with PFS on anti-PD-1.
- **Inference level:** Level 1 associative, with a limited functional element of level 2 (global perturbation in one line, without locus-specific causality)
- **Validation:** multiple but small cohorts (UKB-ICB N=43); cutoffs optimized in the same data; no independent prospective cohort
- **Limitations:** small cohorts; decitabine acts on global methylation, without targeted editing of the TIGIT locus; no correlation with tumor protein; mixture of tumor and immune cells in the tissue; the association with PFS during ICB does not show prediction of differential benefit (no comparator group without ICB for PFS); Liu is an external analysis of mRNA and PFS, not validation of the methylation assay; inconsistent n (469/470; 121/128); no number of replicates in A375; the authors ask for further independent validation (p. 13); a coauthor of this study declares industry ties, patents and royalties (pp. 13-14)
- **Our interpretation:** Evidence of correlation in tissue with a nonspecific perturbation; it does not show causality at the locus.

## E-002 (Ref. 79)

Shi, X.; Day, A.; Bergom, H.E.; Tape, S.; Baca, S.C.; Sychev, Z.E.; Larson, G.; Bozicevich, A.; Drake, J.M.; Zorko, N.; Wang, J.; Ryan, C.J.; Antonarakis, E.S.; Hwang, J. Integrative molecular analyses define correlates of high B7-H3 expression in metastatic castrate-resistant prostate cancer. NPJ Precis Oncol 2022, 6, 80. https://doi.org/10.1038/s41698-022-00323-2

DOI: 10.1038/s41698-022-00323-2 · PMID: 36323882

- **Design:** bioinformatic analysis of public cohorts and reanalysis of published ChIP-seq/HiChIP; no own perturbation experiments on CD276
- **Context:** metastatic castration-resistant prostate cancer; B7-H3 (CD276); AR/HOXB13/FOXA1 axis
- **Population / model:** MSKCC 2010 (131 primary, 19 metastatic); SU2C/PCF n=208; SUWC n=101; GTEx n=245; 369 lines (DepMap); 10 LuCaP PDXs; 1 patient with paired scRNA-seq (112 and 83 cells); ChIP-seq GSE130408: 23 primary tumors and 15 mCRPC PDXs
- **Cohort / independence:** MSKCC2010; SU2C-PCF; SUWC; GTEx; LuCaP-PDX (Pomerantz 2019, reused data); He-scRNA (1 patient)
- **Methods:** RNA-seq; gene network correlation with an own algorithm (UMAP); GSEA; reanalysis of ChIP-seq (H3K27ac, AR, FOXA1, HOXB13) and H3K27ac HiChIP in LNCaP
- **Finding:** CD276 is higher in mCRPC than in benign prostate (median TPM 115 and 87 versus 60, p<0.0001); no correlation with PSMA; in the gene network, B7-H3 clusters with AR, FOXA1 and HOXB13 and not with PD-L1; H3K27ac is higher at the promoter and at distal enhancers of CD276 in mCRPC, with binding of AR, FOXA1 and HOXB13 at putative enhancers.
- **Inference level:** Level 1 (associations in tissues and public cohorts, reanalysis of ChIP-seq) and level 1 in patients (exploratory) (one patient with paired pre/post enzalutamide biopsies; no cohort or validated biomarker); no levels 2 or 3
- **Validation:** no own experimental validation of the role of the enhancers (no editing or reporter); public cohorts
- **Limitations:** the analysis did not address neuroendocrine/small cell tumors (authors); one patient for the enzalutamide change; r=0.52 with p=0.06; ChIP-seq of PDXs (xenografts) versus resected primary tumors; gene networks are correlative; the pre/post enzalutamide case is from a single patient; no survival or response to ICI; no reporters, editing or functional perturbation
- **Our interpretation:** It is an association with chromatin marks and AR binding in reused data; it does not show that the enhancers control CD276. Useful as an example of level 1 for B7-H3.

## E-003 (Ref. 81)

Zhao, P.; Sun, L.; Zhao, C.; Malik, S. PD1 is transcriptionally regulated by LEF1 in mature T cells. Immunobiology 2023, 228, 152708. https://doi.org/10.1016/j.imbio.2023.152708

DOI: 10.1016/j.imbio.2023.152708 · PMID: 37523793

- **Design:** experimental in vivo (mouse) and in vitro
- **Context:** T lymphocytes (CD4, CD8, Treg); regulation of PD-1 in the lymphocyte, not in the tumor cell; B16F10 melanoma only as an implantation model
- **Population / model:** ERT2-Cre-LEF1flox/flox mice with tamoxifen; mice treated with concanavalin A; spleen cells; human MOLT4 line (shRNA); 293T (reporter); B16F10 in mouse
- **Cohort / independence:** not applicable (experimental model)
- **Methods:** Western blot; IHC; flow cytometry; RT-qPCR; shRNA/CRISPR; luciferase assay with mutated PD1 promoter; ChIP-qPCR; public ChIP-seq (Factorbook)
- **Finding:** LEF1 deletion lowers PD-1 in T lymphocytes; ConA activation raises LEF1 and PD-1; LEF1 knockdown in MOLT4 lowers PD1; mutation of the ATCAAAG motif lowers promoter activity; ChIP-qPCR and public ChIP-seq would indicate LEF1 binding.
- **Inference level:** Level 2 (silencing in MOLT4 and mutated reporter, with a ChIP limitation) and partial level 3 (inducible deletion in mouse and tumor assays, without PD-1 in TILs of the deficient group); no levels 1 or 4
- **Validation:** single human line (MOLT4); the ChIP is described with mouse embryonic stem cells in Methods while the inference is for human and mouse T cells (inconsistency to verify); data available only on request
- **Limitations:** ConA broadly activates T cells, so the rise in PD-1 is not specific to LEF1 (our reading); global LEF1 deletion with alterations of T cell development; no rescue; small effect in Treg (~7%); n of mice not specified; the Discussion admits results in conflict with previous ConA studies; ChIP described in mouse embryonic stem cells and not in MOLT4 or mature T cells; no tumor PD-1 in the deficient group; evidence on PD1 in T cells, not tumor PD-L1
- **Our interpretation:** Plausible experimental evidence of limited quality; direct binding is not rigorously established and the model is lymphocytic. Used in the review as context only: it suggests a role for LEF1 and does not show direct binding to the promoter; it does not study epigenetic regulation or the tumor cell.

## E-004 (Ref. 38)

Xu, Y.; Wu, Y.; Zhang, S.; Ma, P.; Jin, X.; Wang, Z.; Yao, M.; Zhang, E.; Tao, B.; Qin, Y.; Chen, H.; Liu, A.; Chen, M.; Xiao, M.; Lu, C.; Mao, R.; Fan, Y. A Tumor-Specific Super-Enhancer Drives Immune Evasion by Guiding Synchronous Expression of PD-L1 and PD-L2. Cell Rep 2019, 29, 3435-3447.e4. https://doi.org/10.1016/j.celrep.2019.10.093

DOI: 10.1016/j.celrep.2019.10.093 · PMID: 31825827

- **Design:** experimental in vitro (CRISPR, BET inhibitors) plus public data mining; exploratory
- **Context:** breast cancer (SUM-159, MDA-MB-231 with high expression; MCF7 low); pan-cancer correlation only in public databases
- **Population / model:** 220 cell lines (CCLE) and 5,377 tumors (TCGA) for the PD-L1/PD-L2 correlation; 3 breast lines; 13 lines with public H3K27ac; donor CD8 T lymphocytes; public ATAC-seq of breast tumors (n not indicated in the text)
- **Cohort / independence:** Nantong-SE (Mao/Fan group; SUM-159/MDA-MB-231); same system and group as E-008 and E-009: not independent evidence
- **Methods:** JQ1 and I-BET-762; public ChIP-seq (H3K27ac, BRD4, MED1) and ROSE algorithm; deletion with two sgRNA pairs (chr9:5,496,361-5,504,556); RNA-seq; qPCR, WB, cytometry; coculture with CD8 (CCK-8, IFNγ, granzyme B); ATAC-expression correlation
- **Finding:** Deletion of the putative super-enhancer PD-L1L2-SE between CD274 and CD273 markedly lowers PD-L1 and PD-L2 in SUM-159 and sensitizes to killing by T lymphocytes; its activation (H3K27ac, ATAC) is associated with PD-L1/PD-L2.
- **Inference level:** functional/causal (level 2) for the cis element in one breast line, with in vitro functional support; associative (level 1) in patient tissue (ATAC-expression correlation). No level 3.
- **Validation:** deletion replicated with a second sgRNA pair (rules out an off-target effect); no validation in other lines with deletion or in other tumors; the correlation in patients comes from public data
- **Limitations:** Deletion only in SUM-159; clonality of the edited lines: not reported; no in vivo experiments; 'tumor-specific' rests on T lymphocytes and breast lines, without normal tissue (immortalized lines); pan-cancer 'synchrony' is expression correlation in public databases; the activation mechanism is declared unknown; IFNγ slightly lowered the mRNA; ATAC-expression correlation without numerical value in the text; individual clones not documented; no primary normal breast tissue; TCGA and SUM-159 not independent; no coefficients in the ATAC-expression correlation (Fig. 7D); figures not visually inspected
- **Our interpretation:** It is the best causal example of a cis element of CD274/PDCD1LG2, but in one breast line and from a single laboratory. That the deletion does not completely eliminate the effect of JQ1 suggests several elements. Generalization to 'cancer' is not shown by the text. A correction exists (10.1016/j.celrep.2020.108000; the version examined is the one 'corrected online' of 20/07/2020); the correction is one of attribution (Fig. 7A reused from another group).

## E-005 (Ref. 72)

Sasidharan Nair, V.; Toor, S.M.; Taha, R.Z.; Shaath, H.; Elkord, E. DNA methylation and repressive histones in the promoters of PD-1, CTLA-4, TIM-3, LAG-3, TIGIT, PD-L1, and galectin-9 genes in human colorectal cancer. Clin Epigenetics 2018, 10, 104. https://doi.org/10.1186/s13148-018-0539-3

DOI: 10.1186/s13148-018-0539-3 · PMID: 30081950

- **Design:** observational, tumor tissue versus paired adjacent normal tissue; exploratory
- **Context:** colorectal cancer; stages I-IVB; no prior treatment; ages 36-67
- **Population / model:** 14 patients (qPCR and bisulfite); ChIP in 5 patients; frozen tissue
- **Cohort / independence:** Doha-CRC14 (patients from a previous study of the group: ref. 28 of the article); Elkord group: same methodology as E-006, not independent
- **Methods:** qPCR relative to β-actin; bisulfite sequencing (10 clones per sample); H3K9me3 and H3K27me3 ChIP-qPCR on enzymatically dissociated cells; paired t or Wilcoxon
- **Finding:** PD-1, CTLA-4, TIM-3, TIGIT, PD-L1 and galectin-9 increase in tumor; only CTLA-4 and TIGIT are hypomethylated; H3K9me3 falls at PD-1 and TIGIT, H3K27me3 at CTLA-4 and both at TIM-3.
- **Inference level:** Level 1 associative: whole tissue, n = 14 (ChIP n = 5), without perturbation or independent validation; the marks may participate but the design does not show causality
- **Validation:** no independent cohort; ChIP with 5 patients; no per-patient methylation-expression correlation in the text
- **Limitations:** n = 14 (ChIP n = 5); no adjustment for multiple comparisons described; expression and methylation were measured in whole tissue; the authors recall that the tumor has more T cell infiltrate than normal tissue (own reference), so overexpression of lymphocyte receptors may reflect infiltration; no perturbation; the text attributes regulation to the marks without showing causality; the methylation and expression figures come from figures (approximate), the p values are thresholds; cellular composition (more T infiltrate in tumor) was not controlled; PD-L1 raises its expression without change in methylation; diagnostic proposal without assessed accuracy
- **Our interpretation:** Evidence of correlation in small and mixed tissue; confounding by cellular composition (T infiltrate) is a limitation of our own, not discussed by the authors. Useful to show that TIGIT behaves differently by tumor and that PD-L1 does not vary with methylation (demethylated in normal and tumor).

## E-006 (Ref. 73)

Sasidharan Nair, V.; El Salhat, H.; Taha, R.Z.; John, A.; Ali, B.R.; Elkord, E. DNA methylation and repressive H3K9 and H3K27 trimethylation in the promoter regions of PD-1, CTLA-4, TIM-3, LAG-3, TIGIT, and PD-L1 genes in human primary breast cancer. Clin Epigenetics 2018, 10, 78. https://doi.org/10.1186/s13148-018-0512-1

DOI: 10.1186/s13148-018-0512-1 · PMID: 29983831

- **Design:** observational, tumor versus paired normal tissue; exploratory
- **Context:** primary breast cancer, untreated; mixed hormone receptors and HER2
- **Population / model:** 8 patients (qPCR and bisulfite); ChIP in only 2 patients
- **Cohort / independence:** AlAin-BC8 (Elkord group; same methodology as E-005): not independent
- **Methods:** qPCR; bisulfite with cloning; H3K9me3 and H3K27me3 ChIP-qPCR (only PD-1, CTLA-4, TIM-3, LAG-3); paired t or Wilcoxon
- **Finding:** PD-1, CTLA-4, TIM-3 and LAG-3 increase in tumor; PD-1, CTLA-4 and TIM-3 become hypomethylated; PD-L1 is completely demethylated and TIGIT hypermethylated, with no difference between tumor and normal.
- **Inference level:** Level 1 associative, without independent validation; whole tissue, mixed clinical profiles and no analysis of cellular composition limit attribution to epigenetic regulation of one cell type
- **Validation:** none; no independent cohort
- **Limitations:** n = 8 and ChIP with 2 patients (conclusions on histones very fragile); mixed subtypes; whole tissue (infiltrate); the text concludes regulation 'by methylation' with 8 patients; no perturbation; for LAG-3 methylation was already high in both tissues; the Abstract generalizes the ChIP to TIM-3 (both marks) and Results specify only H3K27me3; ChIP without TIGIT or PD-L1; no analysis by subtype; the authors conclude regulation by methylation with eight pairs without perturbation
- **Our interpretation:** A 'null result' case for TIGIT in breast (consistent with low expression). The histone part rests on 2 patients and is not solid evidence.

## E-007 (Ref. 74)

Ma, J. Bioinformatics-guided analysis uncovers TIGIT as an epigenetically regulated immunomodulator affecting immunotherapeutic sensitivity of gastric cancer. Cancer Biomark 2022, 33, 349-358. https://doi.org/10.3233/CBM-210159

DOI: 10.3233/CBM-210159 · PMID: 34511485

- **Design:** retrospective bioinformatic analysis of public data; exploratory
- **Context:** gastric adenocarcinoma; response to immunotherapy was assessed in urothelial carcinoma and melanoma
- **Population / model:** TCGA-STAD n = 375; GSE15459 n = 200; GSE62254 n = 300; IMvigor210 (urothelial, anti-PD-L1); GSE35640 (melanoma, MAGE-3 antigen immunotherapy)
- **Cohort / independence:** TCGA-STAD; GSE15459; GSE62254; IMvigor210; GSE35640 (reused public data)
- **Methods:** MethylMix (negative methylation-expression correlation); xCell; ssGSEA; Kaplan-Meier with cutoff at the median; Wilcoxon
- **Finding:** Of 49 immunomodulators with data, 4 (TIGIT, CD40, IDO1, VTCN1) are classified as methylation-regulated; high TIGIT expression is associated with immune signatures, better survival and higher response in cohorts of other tumors.
- **Inference level:** Level 1 associative, exclusively bioinformatic, without experimental perturbation; the mechanistic and predictive proposal is cited as a hypothesis
- **Validation:** the TIGIT-immune cell association was replicated in two expression cohorts; methylation was not validated; response to immunotherapy was assessed in other tumors
- **Limitations:** A single author; there is no gastric cohort with immunotherapy (admitted); GSE35640 uses MAGE-3 antigen immunotherapy, not a checkpoint inhibitor; urothelial and melanoma extrapolated to gastric; the methylation-expression correlation is not quantified in the text; no adjustment for cellular composition; the gastric survival signal does not reach p < 0.05 (p = 0.071) although the text claims a difference; no HR published; no analytic n for IMvigor210 or GSE35640; 78/79 immunomodulators discrepancy; attribution to T and NK lymphocytes is external interpretation, not a result of this study
- **Our interpretation:** Our reading: TIGIT is expressed mainly in T and NK lymphocytes; in whole tissue, an inverse correlation with methylation may reflect the proportion of lymphocytes, and the higher methylation of TIGIT would appear less associated with 'regulation'. A point not discussed by the author. It is only a hypothesis. Used in the review as context only: a descriptive comparative hypothesis for gastric cancer; it does not show regulation of TIGIT by methylation (bioinformatic analysis, methylation not validated, response to immunotherapy from other tumors); gastric survival was not significant (p = 0.071).

## E-008 (Ref. 39)

Shi, C.; Chen, L.; Pi, H.; Cui, H.; Fan, C.; Tan, F.; Qu, X.; Sun, R.; Zhao, F.; Song, Y.; Wu, Y.; Chen, M.; Ni, W.; Qu, L.; Mao, R.; Fan, Y. Identifying a locus in super-enhancer and its resident NFE2L1/MAFG as transcriptional factors that drive PD-L1 expression and immune evasion. Oncogenesis 2023, 12, 56. https://doi.org/10.1038/s41389-023-00500-3

DOI: 10.1038/s41389-023-00500-3 · PMID: 37985752

- **Design:** experimental in vitro; exploratory
- **Context:** breast cancer (SUM-159, MDA-MB-231; MCF-7 as contrast)
- **Population / model:** 3 breast lines; donor T lymphocytes; correlation in breast lines from a public database
- **Cohort / independence:** Nantong-SE (same group and system as E-004 and E-009): not independent
- **Methods:** CRISPR screen with 22 sgRNAs in 850 bp; deletions (TGT versus +T) with sequencing; TF prediction (AnimalTFDB); KO of NFE2L2, NFE2L1, MAFG, MAFF, MAFK; ML385; LPS and HCl; ChIP-PCR (H3K27ac, BRD4); 3C; coculture with T cells
- **Finding:** Locus 22 of the PD-L1L2-SE, with NFE2L1 and MAFG, is necessary for constitutive and LPS-induced PD-L1; NFE2L2 is not (its loss raises it); locus 22 and MAFG sustain BRD4 binding and the promoter-SE loop without changing H3K27ac.
- **Inference level:** Level 2 (genetic and functional perturbations in cell lines); no levels 1, 3 or 4
- **Validation:** three independent NRF2 KOs, two sgRNAs for MAFG and NFE2L1; MAFG-PD-L1 correlation in lines from a public database; no validation in tissue or in vivo
- **Limitations:** NFE2:MAF binding to locus 22 is predicted by a program; the ChIP shown is of H3K27ac and BRD4, not of MAFG; ML385 inhibits several bZIP proteins (admitted); only SUM-159 and MDA-MB-231; the relevance of intratumoral LPS is not measured in tumors; several experiments with two replicates; MAFG-PD-L1 correlation in lines (not tissue): does not count as level 1; a single line of evidence with E-004 and E-009
- **Our interpretation:** It shows that the locus matters more than the H3K27ac mark (which does not change). It is a mechanism shown in one breast line; together with E-004 and E-009 it counts as a single line of evidence.

## E-009 (Ref. 40)

Ma, P.; Jin, X.; Fan, Z.; Wang, Z.; Yue, S.; Wu, C.; Chen, S.; Wu, Y.; Chen, M.; Gu, D.; Zhang, S.; Mao, R.; Fan, Y. Super-enhancer receives signals from the extracellular matrix to induce PD-L1-mediated immune evasion via integrin/BRAF/TAK1/ERK/ETV4 signaling. Cancer Biol Med 2021, 19, 669-84. https://doi.org/10.20892/j.issn.2095-3941.2021.0137

DOI: 10.20892/j.issn.2095-3941.2021.0137 · PMID: 34623791

- **Design:** experimental in vitro; exploratory
- **Context:** breast cancer (SUM-159, MDA-MB-231; MCF7 as contrast)
- **Population / model:** 3 breast lines; donor T lymphocytes (approval of the Nantong committee)
- **Cohort / independence:** Nantong-SE (same group and system as E-004 and E-008): not independent
- **Methods:** deletions of C1, C2, C3 and ETV4 KO by CRISPR; TF prediction (AnimalTFDB); inhibitors of ERK, p38, JNK, NFκB, TAK1, BRAF, AKT, integrin and others; qPCR, WB, cytometry; PD-1-Fc binding; coculture with T cells
- **Finding:** Region C1 (~3 kb) is the core of the SE; ETV4 is predicted as the best-scoring TF of C1 and its KO lowers PD-L1/PD-L2; inhibition of integrin αvβ3, TAK1, BRAF or ERK lowers ETV4 and PD-L1/PD-L2 and sensitizes T lymphocytes.
- **Inference level:** Level 2 (genetic and pharmacological perturbations in cell lines); no levels 1, 3 or 4
- **Validation:** none independent; no KO of other TFs
- **Limitations:** ETV4 binding to C1 is predicted and not shown by ChIP in the text; the conclusion 'ETV4 opened the PD-L1L2-SE' has no accessibility assay or H3K27ac/BRD4 after ETV4 KO; MCF7 expresses ETV4 and not PD-L1 (the authors acknowledge it: ETV4 is not enough); no in vivo; inhibitors with unassessed specificity; replicates per panel not specified; same group and system as E-004 and E-008 (a single line of evidence)
- **Our interpretation:** The pathway described does not connect with the TFs of E-008: they are two models of the same cis element. They are complementary hypotheses from a single laboratory.

## E-010 (Ref. 41)

Fu, Y.; Liu, C.J.; Kobayashi, D.K.; Johanns, T.M.; Bowman-Kirigin, J.A.; Schaettler, M.O.; Mao, D.D.; Bender, D.; Kelley, D.G.; Uppaluri, R.; Bi, W.L.; Dunn, I.F.; Tao, Y.; Luo, J.; Kim, A.H.; Dunn, G.P. GATA2 Regulates Constitutive PD-L1 and PD-L2 Expression in Brain Tumors. Sci Rep 2020, 10, 9027. https://doi.org/10.1038/s41598-020-65915-z

DOI: 10.1038/s41598-020-65915-z · PMID: 32493985

- **Design:** experimental in vitro with public data (CCLE, TCGA); exploratory
- **Context:** glioma and meningioma (lines, GBM BTICs); prognosis in GBM and low-grade glioma (LGG)
- **Population / model:** CCLE 967 lines (52 glioma); IOMM-Lee and CH-157 (meningioma), AM38, LN340, LN464 and other lines; 5 TERT-mutated BTICs (n = 2 replicates); TCGA GBM and LGG ; mouse GL261
- **Cohort / independence:** not applicable for the model; TCGA-GBM and TCGA-LGG (public data)
- **Methods:** luciferase reporters (episomal, pGL3-Promoter) with CD274 and PDCD1LG2 elements in high- and low-expressing lines; truncations; GATA2/GATA3 overexpression; shRNA against GATA2; ELISPOT; univariate and multivariable Cox
- **Finding:** An intragenic CD274 element (Pr3) and a proximal PDCD1LG2 element (Pr1) activate a reporter in high-expressing lines; GATA2 increases PD-L1 and PD-L2 and is necessary for PD-L2, but was not shown to be necessary for PD-L1; high PD-L2 is associated with higher risk in LGG.
- **Inference level:** Level 2 (reporters, overexpression and knockdown) + level 1 (prognostic association of PD-L2 in TCGA, exploratory); no levels 3 or 4
- **Validation:** none independent; the authors call for confirmation at the protein level
- **Limitations:** GATA2 binding is predicted (PROMO/UCSC) and not shown by ChIP; truncations are not targeted mutations of the site; reporters are episomal; meningioma and glioma lines are mixed; GATA2 knockdown does not reduce PD-L1; “GATA2 directly regulates” (Discussion) exceeds the data; no GATA2–survival relationship; N of TCGA-LGG not reported; ex vivo TIL assay; “directly regulates” is not established; TCGA without independent validation
- **Our interpretation:** Complements E-004 with another cis element and another TF in another tumor; the region was mapped outside the SE of E-004 (Pr3 lies between exons 2 and 3): they cannot be called the same element. Lines are not equivalent to tumors.

## E-011 (Ref. 28)

Xiao, G.; Jin, L.L.; Liu, C.Q.; Wang, Y.C.; Meng, Y.M.; Zhou, Z.G.; Chen, J.; Yu, X.J.; Zhang, Y.J.; Xu, J.; Zheng, L. EZH2 negatively regulates PD-L1 expression in hepatocellular carcinoma. J Immunother Cancer 2019, 7, 300. https://doi.org/10.1186/s40425-019-0784-9

DOI: 10.1186/s40425-019-0784-9 · PMID: 31727135

- **Design:** experimental in vitro plus retrospective tissue cohort; exploratory
- **Context:** resected hepatocellular carcinoma (2006–2010); PLC/PRF/5, Huh7 and Hep3B lines; donor monocytes
- **Population / model:** 386 patients with TMA (Sun Yat-sen University Cancer Center); 24 transcriptome samples (12 immune-activated, 12 immune-suppressed); 3 lines; TCGA-HCC for methylation
- **Cohort / independence:** SYSUCC-HCC386 (same cohort as their previous study, ref. 32 of the article)
- **Methods:** EZH2 IHC (H-score, cutoff at 35 chosen by lowest p) and multiplex immunofluorescence; EZH2 and IRF1 siRNA/shRNA; GSK126 and DZNep; IFNγ; H3K27me3 ChIP-qPCR at CD274 and IRF1; reporters with truncations; bisulfite; Cox
- **Finding:** EZH2 represses IFNγ-induced PD-L1 in hepatoma cells: its silencing or inhibition increases it, H3K27me3 decreases at CD274 and IRF1, and IRF1 mediates the effect; DNA methylation does not participate.
- **Inference level:** Level 1 associative in tissue; level 2 by perturbations (silencing, re-expression, GSK126, DZNep) and ChIP in lines; level 1 in patients (prognosis) (OS and RFS in 386 resected patients), not predictive of response to checkpoint inhibitors; no level 3. Limitations: optimized cutoff without validation, coding of the combined variable not reported, tissue association dependent on the immune context
- **Validation:** three lines; H3K27me3 ChIP only in Hep3B-shEZH2 (n = 3); EZH2 cutoff optimized in the same cohort, without a validation cohort (acknowledged by the authors)
- **Limitations:** Cutoff by minimum p (optimization bias); the “combination” variable of the Cox model is not defined here; IFNγ dependence limits the effect to inflamed environments; no in vivo work; DZNep is nonspecific (acknowledged); contradicts other work with positive EZH2–PD-L1 in lung. SYSUCC-HCC386 and the transcriptomic data of ref. 32 do not count as independent confirmation; neither does TCGA; DZNep inhibits other SAM-dependent enzymes; therapeutic utility in patients not evaluated.
- **Our interpretation:** A useful case of context-dependent direction: inhibiting EZH2 can increase PD-L1 in hepatoma. The HR of the combination is small and the cutoff is optimized; it is an exploratory association. No conflicts of interest declared; Chinese public funding (p. 13).

## E-012 (Ref. 19)

Goltz, D.; Gevensleben, H.; Dietrich, J.; Schroeck, F.; de Vos, L.; Droege, F.; Kristiansen, G.; Schroeck, A.; Landsberg, J.; Bootz, F.; Dietrich, D. PDCD1 (PD-1) promoter methylation predicts outcome in head and neck squamous cell carcinoma patients. Oncotarget 2017, 8, 41011-41020. https://doi.org/10.18632/oncotarget.17354

DOI: 10.18632/oncotarget.17354 · PMID: 28487502

- **Design:** retrospective observational; discovery and validation cohorts with public data
- **Context:** head and neck squamous cell carcinoma; surgical resection
- **Population / model:** 120 patients (Univ. Bonn, discovery); 527 TCGA cases (validation; n = 514 with infiltrate data)
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group)
- **Methods:** PDCD1 promoter methylation; in TCGA, methylation array; cutoff at the lower tertile (21.4% discovery; 23.06% validation); OS censored at 5 years; univariate and multivariable Cox; Spearman correlation with infiltrate (estimated by third parties, Li et al.).
- **Finding:** High PDCD1 methylation is associated with shorter overall survival in both cohorts and is an independent factor in the multivariable model; it is strongly associated with HPV status.
- **Inference level:** Level 1 associative, prognostic, with replication in an independent cohort by another technology, without validation of a fixed threshold, without assessment of response to ICB and with possible residual confounding by HPV and cell composition
- **Validation:** public validation cohort (TCGA) with the same direction; cutoff defined by tertiles in each cohort (not fixed a priori across cohorts)
- **Limitations:** The authors themselves acknowledge that PDCD1 methylation seems to reflect the lymphocyte compartment (PD-1 is mainly expressed on immune cells), so it is confounded with cell composition; no PD-1 expression measurement; no patients treated with immunotherapy; HPV is strongly associated, and separating the intrinsic effect from viral status is addressed only in the multivariable model; the multivariable model does not include HPV, age or smoking (independence from HPV is not shown); HPV status unknown in 41/120 and 411/527; different cutoffs per cohort; n varies between analyses without explanation (521/525/514); a coauthor of this study declares a pending patent on PDCD1 methylation as a prognostic and predictive biomarker (p. 9)
- **Our interpretation:** This is an associative prognostic finding: promoter methylation in whole tissue mixes that of the tumor and of lymphocytes, and the authors admit it. It does not by itself allow saying that methylation regulates PD-1. The direction is opposite to that in glioma.

## E-013 (Ref. 21)

Fröhlich, A.; Sirokay, J.; Fietz, S.; Vogt, T.J.; Dietrich, J.; Zarbl, R.; Florin, M.; Kuster, P.; Saavedra, G.; Valladolid, S.R.; Hoffmann, F.; Flatz, L.; Ring, S.S.; Golletz, C.; Pietsch, T.; Strieth, S.; Brossart, P.; Gielen, G.H.; Kristiansen, G.; Bootz, F.; Landsberg, J.; Dietrich, D. Molecular, clinicopathological, and immune correlates of LAG3 promoter DNA methylation in melanoma. EBioMedicine 2020, 59, 102962. https://doi.org/10.1016/j.ebiom.2020.102962

DOI: 10.1016/j.ebiom.2020.102962 · PMID: 32861198

- **Design:** observational with an in vitro experiment; exploratory
- **Context:** melanoma; TCGA-SKCM, untreated validation cohort and ICB-treated cohort
- **Population / model:** 470 TCGA samples; 120 Bonn patients (UHB); 118 patients on ICB (Bonn and St. Gallen; 57.6% anti-PD-1, 20.3% anti-CTLA-4, 21.2% combination); isolated leukocytes and 16 melanoma and 23 melanocyte lines (GEO); A375 line
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group)
- **Methods:** 450K array (TCGA, 16 CpGs); qMSP of CpGs 4 and 8 (UHB and ICB); RNA-seq and CIBERSORT signatures; A375 with 5-azacytidine 10 µM (3 doses in 72 h) and IFNγ 1000 U/ml, 9 replicates (6 + 3 independent); Spearman, Cox, Kaplan-Meier with optimized cutoff
- **Finding:** Methylation of LAG3 promoter CpGs correlates inversely with its mRNA and with lymphocyte infiltrate; 5-azacytidine increases LAG3 in A375, and hypomethylation is associated with better survival (TCGA) and a trend toward better PFS with ICB.
- **Inference level:** Level 1 associative in patients and level 2 functional in vitro (one line, nonspecific hypomethylating agent); no level 3
- **Validation:** UHB cohort for infiltrate correlations; ICB cohort for PFS; no anti-LAG3-treated cohort
- **Limitations:** Optimized cutoff in the Kaplan-Meier curves (bias); the continuous Cox model in the ICB cohort does not reach significance; most patients received anti-PD-1 or anti-CTLA-4, not anti-LAG3, so “predicts response to anti-LAG3” was not tested; the per-CpG pattern is opposite by region (CTCF and gene body), and no conclusion is reached on which CpG to use; the authors themselves acknowledge the limitation of using healthy-donor leukocytes as reference and of being unable to attribute cell type; a single cell clone; 5-aza acts on the whole genome; no patient received anti-LAG3; possible editorial error in the 95% CI of CpG 4; a single line (A375); a coauthor of this study declares patents on checkpoint methylation
- **Our interpretation:** It shows well that the region matters (promoter versus CTCF site) and that the IFNγ effect depends on methylation state in one line. The predictive finding is weak: nonsignificant Cox and optimized cutoff. Confounding by infiltrate is evident (promoter methylation is low in isolated leukocytes).

## E-014 (Ref. 22)

Klümper, N.; Ralser, D.J.; Bawden, E.G.; Landsberg, J.; Zarbl, R.; Kristiansen, G.; Toma, M.; Ritter, M.; Hölzel, M.; Ellinger, J.; Dietrich, D. LAG3 (LAG-3, CD223) DNA methylation correlates with LAG3 expression by tumor and immune cells, immune cell infiltration, and overall survival in clear cell renal cell carcinoma. J Immunother Cancer 2020, 8, e000552. https://doi.org/10.1136/jitc-2020-000552

DOI: 10.1136/jitc-2020-000552 · PMID: 32234847

- **Design:** observational with validation cohort; exploratory
- **Context:** clear cell renal cell carcinoma (KIRC); adjacent normal tissue; PBMC; lines
- **Population / model:** 533 TCGA patients and 160 adjacent normal tissues (318 with mRNA and OS in Table 1); UHB cohort (n = 118); PBMC (n = 25), 12 KIRC lines
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group)
- **Methods:** 450K array (16 CpGs); qMSP of CpGs 4 and 8 in UHB; IHC for LAG3 and CD45/CD8/CD4; Spearman, Cox, Kaplan-Meier with cutoff at the median
- **Finding:** LAG3 methylation correlates inversely with mRNA in KIRC and in lines, with tumor protein (UHB) and with infiltrate; promoter hypomethylation is associated with worse overall survival.
- **Inference level:** Level 1 associative, with prognostic validation in UHB, without functional perturbation or predictive clinical evidence of response to anti-LAG3
- **Validation:** UHB cohort independent of TCGA but from the same group; correlations confirmed, although with 118 cases
- **Limitations:** Tumor LAG3 expression by IHC is low and in a minority (27%); attribution of the protein to tumor cells versus infiltrate: not discriminated with a double marker, and we did not check this point further; cutoff at the median, but in the text the authors highlight individual CpGs; whole tissue with mixed cell composition; the prognostic direction depends on the CpG (promoter: hypomethylation with worse OS; CpGs 13–15: hypermethylation with worse OS); CI of CpG 4 in UHB apparently inconsistent with its HR; methylation in whole tissue (tumor, stroma, infiltrate), healthy-donor PBMC as reference (pp. 6 and 11); a coauthor of this study declares patents on methylation biomarkers licensed to Qiagen, consulting and institutional funding from Qiagen (p. 12)
- **Our interpretation:** The reversal of the prognostic direction relative to melanoma reinforces that the meaning of LAG3 is context-dependent. LAG3 expression in kidney tumor cells is infrequent and weak.

## E-015 (Ref. 23)

Hoffmann, F.; Franzen, A.; de Vos, L.; Wuest, L.; Kulcsár, Z.; Fietz, S.; Maas, A.P.; Hollick, S.; Diop, M.Y.; Gabrielpillai, J.; Vogt, T.; Kuster, P.; Zarbl, R.; Dietrich, J.; Kristiansen, G.; Brossart, P.; Landsberg, J.; Strieth, S.; Dietrich, D. CTLA4 DNA methylation is associated with CTLA-4 expression and predicts response to immunotherapy in head and neck squamous cell carcinoma. Clin Epigenetics 2023, 15, 112. https://doi.org/10.1186/s13148-023-01525-6

DOI: 10.1186/s13148-023-01525-6 · PMID: 37415208

- **Design:** observational plus in vitro experiment; exploratory
- **Context:** head and neck squamous cell carcinoma; one cohort without ICB and another with ICB (stage IV)
- **Population / model:** 138 patients without ICB (UKB, 2011–2018; CTLA-4 IHC in 113); 29 patients with ICB (2015–2020; 27 nivolumab, 1 cemiplimab, 1 nivolumab + ipilimumab; RECIST response in 26: 15 PD, 7 SD, 4 PR); 5 HNSCC lines
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group)
- **Methods:** qMSP of CpGs already used in melanoma and kidney; IHC (clone BSB-88, H-score); decitabine 10 µM every 24 h for 7 days; qRT-PCR, cytometry and IHC; Spearman, Cox, Kaplan-Meier with cutoff optimized by p
- **Finding:** Low CTLA4 methylation is associated with response and longer PFS on anti-PD-1 in 29 patients and with more immune infiltrate; it does not correlate with protein in tumors; decitabine induces CTLA-4 mRNA and protein in the lines.
- **Inference level:** Level 1 clinical (patients) and level 2 experimental (lines with decitabine), without independent validation or demonstration of locus-specific causality
- **Validation:** no validation cohort independent of the group for the prediction; CpGs were restricted to those used earlier by the same group
- **Limitations:** n = 29 (26 with response), acknowledged by the authors; cutoff optimized by p value (bias); 27 of 29 received nivolumab (1 cemiplimab, 1 nivolumab + ipilimumab): the association essentially corresponds to anti-PD-1, not anti-CTLA-4; absence of a methylation–protein correlation in tumor; decitabine acts on the whole genome and activates endogenous retroviruses (acknowledged by the authors); in the lines, baseline hypomethylation was not enough to express CTLA-4; mean methylation in the group without irAE with very wide SD; inconsistent irAE count (7 with event + 21 without event + 2 unknown = 30 versus 29); infiltrate correlations without correction for multiple comparisons; methylation by QMS (relative); a coauthor of this study declares patents licensed to Qiagen and royalties (p. 12)
- **Our interpretation:** Prediction with n = 29, an optimized cutoff and an anti-PD-1 drug is a hypothesis. The most solid part of the work is the negative finding: there is no correlation with protein in tumors and baseline hypomethylation does not activate CTLA-4 in the lines.

## E-016 (Ref. 24)

Fietz, S.; Zarbl, R.; Niebel, D.; Posch, C.; Brossart, P.; Gielen, G.H.; Strieth, S.; Pietsch, T.; Kristiansen, G.; Bootz, F.; Landsberg, J.; Dietrich, D. CTLA4 promoter methylation predicts response and progression-free survival in stage IV melanoma treated with anti-CTLA-4 immunotherapy (ipilimumab). Cancer Immunol Immunother 2021, 70, 1781-1788. https://doi.org/10.1007/s00262-020-02777-4

DOI: 10.1007/s00262-020-02777-4 · PMID: 33196890

- **Design:** retrospective observational; exploratory
- **Context:** stage IV melanoma treated with ipilimumab monotherapy
- **Population / model:** 30 patients (3 CR, 3 PR, 3 SD, 21 PD; 70% treatment-naive; median survival follow-up 3 months)
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group). According to the authors (Fietz 2021, Discussion, para. 1), this is a “homogeneous independent cohort of N = 30” used to validate earlier results (their ref. 16 is Goltz 2018); a clinical cohort independent of E-061 according to the authors, from the same group
- **Methods:** qMSP of CTLA4 and IHC for CTLA-4 (H-score) in pretreatment samples; cutoff at the median (10.9%); Kaplan-Meier; Spearman
- **Finding:** CTLA4 methylation is higher in progressors than in responders and is associated with PFS; the protein does not predict response.
- **Inference level:** Level 1 associative, with exploratory predictive value for ipilimumab, without multivariable adjustment or external validation of the threshold
- **Validation:** no validation cohort; cutoff at the median (they avoid the optimized one)
- **Limitations:** The authors point out: small n, clinical and molecular heterogeneity (cutaneous and noncutaneous, BRAF, sample origin) and few CpGs analyzed. In addition: the standard deviation of the progressors (29.9) exceeds the mean (23.7), i.e., a very skewed distribution; there are 6 responders; median follow-up of 3 months; no multivariable adjustment in the text examined; the 3 complete responders had brain metastases; text/Table 1 discrepancy in the SD group (24.4% versus 24.6%); overall comparison among the three groups not significant (p = 0.052); univariate Cox only; independence from Goltz 2018 is declared by the authors and cannot be verified; a coauthor of this study declares patents on checkpoint methylation licensed to Qiagen and royalties (p. 8)
- **Our interpretation:** A preliminary signal: n = 30, 6 responders and a highly asymmetric distribution. The cutoff at the median is more prudent than an optimized one, but does not replace validation.

## E-017 (Ref. 20)

Röver, L.K.; Gevensleben, H.; Dietrich, J.; Bootz, F.; Landsberg, J.; Goltz, D.; Dietrich, D. PD-1 (PDCD1) Promoter Methylation Is a Prognostic Factor in Patients With Diffuse Lower-Grade Gliomas Harboring Isocitrate Dehydrogenase (IDH) Mutations. EBioMedicine 2018, 28, 97-104. https://doi.org/10.1016/j.ebiom.2018.01.016

DOI: 10.1016/j.ebiom.2018.01.016 · PMID: 29396294

- **Design:** observational with public data; exploratory
- **Context:** IDH-mutant diffuse low-grade glioma
- **Population / model:** 419 TCGA patients (40.3% with 1p/19q codeletion)
- **Cohort / independence:** Bonn group (University of Bonn group; same qMSP/450K methodology): not independent of E-001 or of the group's other studies (155, G26, G53, G84, G99, G296); TCGA reused (belongs to the Bonn group); TCGA-LGG
- **Methods:** 450K array (preselected CpGs); TCGA mRNA; ANOVA, Kruskal-Wallis, Spearman; Cox stratified by methylation subtype (LGm1-3); Kaplan-Meier
- **Finding:** Methylation is inversely related to mRNA for PD-L1, PD-L2 and CTLA4; PDCD1 methylation is associated with better survival (HR 0.51), the opposite of HNSCC.
- **Inference level:** Level 1 associative, prognostic, without independent validation or ICB response data; prognostic direction opposite to E-012, which supports dependence on tumor context
- **Validation:** no independent cohort; TCGA only
- **Limitations:** The authors acknowledge that they cannot assign methylation and expression to cell types and that follow-up is short (median OS of 8 years in the codeletion subgroup). In addition: very small methylation differences (which they interpret as relevant because of the demethylated fraction); PD-1 is mainly expressed in lymphocytes, so the signal could reflect cell composition and was confounded with TERT/ATRX; no external validation; no immunotherapy treatment data; the multivariable model does not adjust for TERT, ATRX, MGMT or infiltrate; infiltrates estimated computationally; the 8-year median OS comes from earlier literature and follow-up is insufficient; a coauthor of this study declares patents on checkpoint methylation
- **Our interpretation:** The same mark (PDCD1 methylation) has the opposite prognostic sign in glioma and in HNSCC; this argues against generalizing. Absolute methylation differences are minimal and confounded with molecular alterations and cell composition.

## E-018 (Ref. 82)

Lofiego, M.F.; Tufano, R.; Bello, E.; Solmonese, L.; Marzani, F.; Piazzini, F.; Celesti, F.; Caruso, F.P.; Noviello, T.M.R.; Mortarini, R.; Anichini, A.; Ceccarelli, M.; Calabrò, L.; Maio, M.; Coral, S.; Di Giacomo, A.M.; Covre, A.; EPigenetic Immune-oncology Consortium Airc (EPICA) investigators DNA methylation status classifies pleural mesothelioma cells according to their immune profile: implication for precision epigenetic therapy. J Exp Clin Cancer Res 2025, 44, 58. https://doi.org/10.1186/s13046-025-03310-0

DOI: 10.1186/s13046-025-03310-0 · PMID: 39966970

- **Design:** experimental in vitro with integration of methylation and transcriptome; exploratory
- **Context:** pleural mesothelioma; lines (10 from pleural effusion, Siena; 4 from ATCC)
- **Population / model:** 14 lines (5 epithelioid, 9 non-epithelioid); TCGA-MESO (87 tumors) as support
- **Cohort / independence:** the study's own lines (14; Siena and ATCC); TCGA-MESO reused
- **Methods:** EPIC 850K; CIMP index with ~7,850 most variable probes and cutoff at the median; Clariom S; guadecitabine 1 µM every 12 h × 2 days with harvest at day 5; IPA; qPCR of ISGs and HERVs; WB of ISG15 (2 + 2 lines); immunoassays of IFNγ, IL-2, IP-10, IL-6
- **Finding:** The CIMP index separates the lines into 7 hypermethylated and 7 hypomethylated, independently of histology; the hypermethylated ones have a compromised immune profile; guadecitabine reverses it and activates antigen-presentation and cGAS-STING pathways.
- **Inference level:** Level 1 (TCGA, association) and level 2 (lines with guadecitabine); no level 3; TCGA survival exploratory, not significant (level 1 in patients; does not reach level 4) nor predictive of ICI response
- **Validation:** no cohort of ICI-treated patients; TCGA-MESO only as a correlate; WB with 4 lines
- **Limitations:** A culture-line study, without microenvironment or lymphocytes (the “immune profile” is inferred from tumor-cell gene expression); the CIMP/LOW cutoff is the median (7 and 7 by construction); the hypomethylating agent acts on the whole genome and the treatment changes thousands of genes (the effect of a single promoter's methylation is not isolated); checkpoint expression itself is not measured; clinical response to ICI is not evaluated. The authors declare interests in an epigenetic-therapy company (Epigen Therapeutics); TCGA survival not significant (p = 0.065) and exploratory; infiltration by deconvolution (association); no ICI-treated patients
- **Our interpretation:** This is level 2 evidence on the global effect of a hypomethylating agent, not on a specific checkpoint. The inference to ICI response is the authors' and was not tested. Conflict of interest declared.

## E-019 (Ref. 16)

Chatterjee, A.; Rodger, E.J.; Ahn, A.; Stockwell, P.A.; Parry, M.; Motwani, J.; Gallagher, S.J.; Shklovskaya, E.; Tiffen, J.; Eccles, M.R.; Hersey, P. Marked Global DNA Hypomethylation Is Associated with Constitutive PD-L1 Expression in Melanoma. iScience 2018, 4, 312-325. https://doi.org/10.1016/j.isci.2018.05.021

DOI: 10.1016/j.isci.2018.05.021 · PMID: 30240750

- **Design:** experimental in vitro with multi-omic integration and TCGA analysis; exploratory
- **Context:** melanoma; cell lines and TCGA-SKCM
- **Population / model:** 12 lines (6 constitutive PD-L1 and 6 IFNγ-inducible); TCGA-SKCM (TIL-negative: 180 PD-L1− and 54 PD-L1+)
- **Cohort / independence:** the study's own lines (12; collaboration between the University of Otago, New Zealand, and the Melanoma Immunology and Oncology Group of the Centenary Institute, University of Sydney); there are two pairs of pre- and post-treatment lines from the same patients (CM145 and CM143), so the 12 lines are not necessarily independent observations (pp. 31 and 38); TCGA-SKCM reused
- **Methods:** RRBS; RNA-seq; qPCR of 9 HERVs; WB; decitabine (100 nM to higher doses) and vitamin C; interferon blockade; Spearman correlation with DNMT3A and UHRF2
- **Finding:** Lines with constitutive PD-L1 are globally hypomethylated (median 0.47 versus 0.63), mainly in intergenic regions and repeats; decitabine increases surface PD-L1 in 11 of the 12 lines (the article's text says all 12; Fig. 6D shows a marginal reduction in NZM40), more in the inducible ones.
- **Inference level:** Level 1 associative (between lines and in TCGA) and level 2 by global pharmacological perturbation (decitabine), without showing causality specific to DNMT3A or to CD274 promoter methylation
- **Validation:** only 12 lines; the global methylation pattern was not reproduced in TCGA (450K); no causal role of DNMT3A demonstrated
- **Limitations:** n = 6 versus 6 lines, with background differences between lines; decitabine acts on the whole genome and activates viral mimicry, so the PD-L1 increase does not show that baseline hypomethylation is the cause; the authors themselves say that how hypomethylation regulates PD-L1 remains unclear and that the role of DNMT3A needs further study; DNMT3A/UHRF2 correlations are not consistently reflected in protein (UHRF2 by WB does not correlate); the comparison with tumors uses only TIL-negative TCGA cases
- **Our interpretation:** A useful counterexample to the model “methylated CD274 promoter, PD-L1 off”: here the promoter is already demethylated and the difference is global. The line model is not reproduced in TCGA, so it should not be read as a mechanism in patients.

## E-020 (Ref. 80)

Seo, Y.R.; Kim, H.B.; Jung, H.; Kim, E.G.; Huh, S.; Yi, E.C.; Kim, K.M. Unveiling transcriptional mechanisms of B7-H3 in breast cancer stem cells through proteomic approaches. iScience 2025, 28, 112218. https://doi.org/10.1016/j.isci.2025.112218

DOI: 10.1016/j.isci.2025.112218 · PMID: 40230524

- **Design:** experimental in vitro (DNA-affinity proteomics plus functional validation); exploratory
- **Context:** cancer stem cells (CSC) derived from MDA-MB-453 (breast); expression replicated in HCT116 and PANC-1; knockdowns also in HCT116 and HeLa
- **Population / model:** cell lines; CSC versus non-CSC (NCSC) of MDA-MB-453; HEK293 for overexpression
- **Cohort / independence:** the study's own lines (Korean group; no patient data)
- **Methods:** luciferase reporter with 6 promoter fragments (100–1000 bp); DAP-MS with 500- and 1000-bp biotinylated probes versus random DNA (q < 0.05); siRNA of 6 candidates; pull-down with DNA and with FLAG proteins in HEK293; spheres, migration; nitazoxanide 125–250 µM
- **Finding:** The −300 to −500 bp region of the B7-H3 promoter is more active in CSC; DAP-MS identifies 47 proteins and silencing of DDB1, XRCC5, PARP1, RPA1 and RPA3 lowers B7-H3 (DDB2 does not); nitazoxanide, which targets DDB1, reduces B7-H3 and spheres.
- **Inference level:** Level 2 only (siRNA, B7-H3 knockout and nitazoxanide in cells); no levels 1, 3 or 4; promoter regulation is functional and preliminary
- **Validation:** candidates corroborated with knockdown in HCT116 and HeLa; no ChIP (acknowledged), no clinical cohort
- **Limitations:** The authors acknowledge: DAP-MS may capture nonspecific binding and requires ChIP-seq; in vitro models only. In addition: PARP1, XRCC5, RPA1/3 and DDB1 are DNA-repair proteins, not classic transcription factors, and their direct binding to the promoter in vivo is not proven; nitazoxanide is not specific for DDB1 (attribution of the effect to DDB1: not determined); a single CSC clone (MDA-MB-453, an HER2/AR line) and comparison with NCSC, not with tissue; no ChIP or promoter occupancy in chromatin; immunoblots without densitometry; q and p threshold discrepancies between text, Methods and legends
- **Our interpretation:** Preliminary functional evidence with indirect binding (DAP-MS). The candidates are DNA-repair proteins; without ChIP they cannot be called direct transcriptional regulators of CD276.

## E-021 (Ref. 30)

Rao, X.; Qi, X.; Chen, Z.; Wang, J.; Chai, X.; Lin, L. DOT1L promotes immune evasion in lung adenocarcinoma through H3K79me2-mediated epigenetic activation of immune checkpoints. Front Immunol 2026, 17, 1719299. https://doi.org/10.3389/fimmu.2026.1719299

DOI: 10.3389/fimmu.2026.1719299 · PMID: 41836439

- **Design:** mixed: public data (TCGA, single cell) plus in vitro and in vivo experiments and 40 cases; exploratory
- **Context:** lung adenocarcinoma (LUAD); A549, H1975 and PC9 lines; murine model with Lewis cells
- **Population / model:** TCGA-LUAD (171 by DOT1L tertile; metastasis 344 versus 25); 35 NSCLC and 18 normal lungs in single cell; 40 LUAD with adjacent tissue (Guangzhou); C57BL/6 mice (12 per group)
- **Cohort / independence:** the study's own lines and 40 cases; TCGA reused
- **Methods:** ssGSEA and Kruskal-Wallis with BH; KM Plotter; H3K79me2 ChIP-seq in A549 (one sample; no replicate described); SGC0946 0.5–2 nM for 48 h; coculture with PBMC; lung metastasis model by tail vein with LLC-luc (SGC0946 20 and 40 mg/kg, anti-PD-1 as comparator); IHC; Pearson
- **Finding:** High DOT1L is associated with worse OS and less cytotoxic infiltrate in TCGA; H3K79me2 is enriched at the JAK1, STAT3, RELA, LAG3 and CD276 promoters; SGC0946 lowers STAT3/JAK1/RELA, PD-L1, LAG3 and CD276 and improves survival in the mouse model.
- **Inference level:** Level 1 associative in 40 tissues; level 2 by pharmacological inhibition and chromatin in lines; level 3 by pharmacological intervention in mouse, without genetic loss of function; level 1 in patients only as a secondary prognostic analysis in public KM Plotter data (reused, not independent, not evaluated in the 40 own patients)
- **Validation:** 40 cases from one center; ChIP-seq only in A549; H1975 ChIP-qPCR in the supplement (not examined)
- **Limitations:** The authors point out: no DOT1L models with stable silencing (inhibitor only); the correlations with LAG3 and PD-1 probably reflect immune infiltrate and not direct regulation in tumor cells; STAT3 variation in vitro/in vivo; A549 with low baseline PD-L1. In addition: the in vivo model uses Lewis cells (murine lung carcinoma, not a human adenocarcinoma with a defined profile), immunocompetent but with a tail-vein metastasis route; the inhibitor was used at nanomolar concentrations in vitro; no multiplicity correction in IHC; study without sample-size calculation; text–figure discrepancies (Figs. 1A, 6B and 7J); animal denominator not explained (100 stated, 48 detailed); no independent replicate; H1975 ChIP-qPCR (Fig. S10) not examined; no stable DOT1L-loss model
- **Our interpretation:** The DOT1L–checkpoint link is largely indirect (via JAK1/STAT3) and partly correlative. The authors themselves doubt that LAG3 and PD-1 are regulated directly. Published in 2026; no replication exists. No conflicts declared; Chinese public funding (p. 14).

## E-022 (Ref. 10)

Li, X.; Wang, Z.; Huang, J.; Luo, H.; Zhu, S.; Yi, H.; Zheng, L.; Hu, B.; Yu, L.; Li, L.; Xie, J.; Zhu, N. Specific zinc finger-induced methylation of PD-L1 promoter inhibits its expression. FEBS Open Bio 2019, 9, 1063-1070. https://doi.org/10.1002/2211-5463.12568

DOI: 10.1002/2211-5463.12568 · PMID: 31090214

- **Design:** experimental in vitro (epigenome engineering); exploratory
- **Context:** prostate cancer, DU145 line
- **Population / model:** one cell line (DU145); HEK293T to verify construct expression
- **Cohort / independence:** the study's own lines (Fudan)
- **Methods:** zinc-finger fusion with Dnmt3aC, Dnmt1C or the Dnmt3aC-1C chimera in adenovirus; WB, cytometry, qRT-PCR at 24, 48 and 72 h; MSP and bisulfite sequencing of a 100-bp fragment with 15 CpGs; IL-4R as off-target control; Student's t
- **Finding:** The Dnmt3aC-1C chimera fused to the zinc finger increases CD274 promoter methylation and lowers PD-L1 in DU145 more effectively than each domain separately.
- **Inference level:** Level 2, with limited causal attribution because of the absence of catalytically inactive and zinc-finger-alone controls
- **Validation:** no replication in other lines; off-target control only at the IL-4R promoter; no construct with an inactive zinc finger
- **Limitations:** A single line; no control with the zinc finger alone or with a catalytically inactive domain is described (not identified in the text examined): the effect could be due to zinc-finger binding; methylation rises from 18.7% to 84% in a 100-bp fragment with 15 CpGs, without a per-CpG map transcribed; the text cites the promoter as “hypomethylated in tumor” from a promoter database, without own data; immune function is not measured, although it is invoked; methylation may also reflect DNMT action at other sites (genomic off-target effects not evaluated); there are no controls with an isolated zinc finger or with catalytically inactive domains, so transcriptional repression by promoter occupancy cannot be excluded; the IL-4R off-target control is described in Methods (primers in Table 1) without published results; there is no per-CpG methylation map (only aggregate percentages of the 100-bp fragment with 15 CpGs); the mRNA reduction in Fig. 3C (≈ 48% at 72 h) is smaller than stated in the text (50–60%); no exact p values
- **Our interpretation:** It is one of the few causal demonstrations that methylating the CD274 promoter lowers PD-L1, but in one line, without enzymatically inactive controls and without a measured immune effect. It should not be generalized to other tumors or to natural methylation.

## E-023 (Ref. 18)

Huang, K.C.; Chiang, S.F.; Chen, W.T.; Chen, T.W.; Hu, C.H.; Yang, P.C.; Ke, T.W.; Chao, K.S.C. Decitabine Augments Chemotherapy-Induced PD-L1 Upregulation for PD-L1 Blockade in Colorectal Cancer. Cancers (Basel) 2020, 12, 462. https://doi.org/10.3390/cancers12020462

DOI: 10.3390/cancers12020462 · PMID: 32079180

- **Design:** experimental in vitro and in vivo plus a paired series of 19 patients; exploratory
- **Context:** colorectal cancer (SW480, HCT116, LoVo; murine CT26); 19 cases with metastasis (stage IV) treated with neoadjuvant FOLFOX
- **Population / model:** 3 human lines, CT26 in BALB/c mice (n = 6 per group for efficacy; n = 2 for RNA-seq); 19 patients with a prior biopsy and a later specimen (2006–2014)
- **Cohort / independence:** the study's own lines and 19 cases (China Medical University, Taiwan; cases from their previous series)
- **Methods:** drugs for 24 h (OXP 10 µM, 5-FU, irinotecan); 5-azacytidine and SGI-1027; DNMT1/DNMT3a overexpression and shRNA; IFNγ 10–40 ng/ml; IHC with H-score; RNA-seq and GSEA in tumors; decitabine 10–20 µg per mouse, oxaliplatin 2.5–6 mg/kg, anti-PD-L1 100 µg
- **Finding:** Hypomethylating drugs and DNMT1 loss raise PD-L1 and potentiate the rise caused by oxaliplatin and IFNγ; in the mouse, decitabine plus oxaliplatin, with anti-PD-L1, reduces the tumor and prolongs survival; DNMT1 overexpression lowers PD-L1.
- **Inference level:** functional (level 2) in lines; partially causal (level 3) in a murine drug model; associative (level 1) in patients (19 pairs); no level 4
- **Validation:** a single murine line (CT26) for efficacy; no clinical ICI cohort
- **Limitations:** The authors indicate that it remains to be tested whether PD-L1 promoter methylation influences survival under PD-L1 blockade. In addition: the effect of decitabine on PD-L1 is global and does not show that its promoter is the cause; CD274 promoter methylation is not measured (not identified in the text examined); n = 6 per group and n = 2 in RNA-seq; the 19-case series only shows the change with chemotherapy and does not relate it to clinical response; the improved efficacy with anti-PD-L1 is in CT26, an MSS tumor model with limited ICI response but different from the human
- **Our interpretation:** It shows that removing methylation (decitabine, DNMT1 down) raises PD-L1 and cooperates with IFNγ, in CRC and in mouse. The result strengthens the hypothesis, but it is due to the genomic effect of the drug and does not isolate the CD274 promoter.

## E-024 (Ref. 29)

Huang, J.; Yin, Q.; Wang, Y.; Zhou, X.; Guo, Y.; Tang, Y.; Cheng, R.; Yu, X.; Zhang, J.; Huang, C.; Huang, Z.; Zhang, J.; Guo, Z.; Huo, X.; Sun, Y.; Li, Y.; Wang, H.; Yang, J.; Xue, L. EZH2 Inhibition Enhances PD-L1 Protein Stability Through USP22-Mediated Deubiquitination in Colorectal Cancer. Adv Sci (Weinh) 2024, 11, e2308045. https://doi.org/10.1002/advs.202308045

DOI: 10.1002/advs.202308045 · PMID: 38520088

- **Design:** experimental in vitro and in vivo plus analysis of public databases; exploratory
- **Context:** colorectal cancer (HCT116, LS180, SW480, MC38; primary patient cells)
- **Population / model:** human lines and murine MC38; C57BL/6J mice; primary cells derived from human tumors; TCGA-COAD
- **Cohort / independence:** the study's own lines (Peking University Third Hospital); TCGA-COAD reused
- **Methods:** tazemetostat (EPZ-6438) 40 µM and IFNγ 40 ng/ml; RNA-seq and GSEA; qPCR, WB, K48 ubiquitination; H3K27me3 ChIP-qPCR; shUSP22; subcutaneous MC38 with tazemetostat 100 mg/kg and anti-PD-1; multiplex IF; Kaplan-Meier and TIMER2
- **Finding:** Inhibiting EZH2 raises PD-L1 by stabilizing its protein: USP22 rises (H3K27me3 at its promoter) and USP22 deubiquitinates PD-L1; in the mouse, tazemetostat with anti-PD-1 reduces the tumor more than either alone.
- **Inference level:** Level 1 by associations in human samples; level 2 by perturbation in lines; level 3 by MC38 with drug and shUSP22 (n = 5 per group); level 1 in patients (exploratory prognosis) (OS, PFI and DFI in TCGA-COAD, reused, not independent nor predictive of response to EZH2 inhibitors or anti-PD-1)
- **Validation:** three human lines plus MC38; primary patient cells with qPCR and WB; no clinical cohort treated with EZH2 inhibitors
- **Limitations:** The authors acknowledge: EZH2 and USP22 do not explain all PD-L1 expression; the H3K27me3 mark at the USP22 promoter is moderate and other mechanisms may exist; a USP22 knockout model is lacking; clinical cohorts are lacking. In addition: high dose in vitro (40 µM); IFNγ in almost all experiments; the in vivo “synergy” with shUSP22 and n per group not reported here; a single murine model with five animals per group; no USP22 knockout; ambiguous USP22 cutoff; no exact p values in 5D-E; does not show direct derepression of CD274
- **Our interpretation:** A useful case: an epigenetic inhibitor raises PD-L1 by a posttranslational mechanism (USP22), not by promoter derepression. It is laboratory evidence in CRC; prediction by USP22 is a hypothesis.

## E-025 (Ref. 42)

Ning, H.; Yang, Q.; Ren, Y.; Qiu, L. Systematic regulation of immune checkpoint molecules by redox regulators CNC-bZIP transcription factors. Discov Oncol 2024, 15, 685. https://doi.org/10.1007/s12672-024-01574-0

DOI: 10.1007/s12672-024-01574-0 · PMID: 39565431

- **Design:** mixed: pan-cancer expression analysis in TCGA plus reporter assays in HEK293T; exploratory
- **Context:** pan-cancer in TCGA; assays in HEK293T (nontumor, embryonic kidney)
- **Population / model:** pan-cancer TCGA data; HEK293T
- **Cohort / independence:** the study's own lines; TCGA reused
- **Methods:** expression correlation between CNC-bZIP and checkpoints in TCGA; search for ARE elements in promoters; NFE2L1 and NFE2L2 overexpression with qPCR and WB; luciferase with the CD274 promoter and enhancer and the CD47 promoter; Student's t
- **Finding:** CD47 and CD274 correlate with CNC-bZIP in many tumors; NFE2L1/2 overexpression raises their mRNAs and activates the reporters; for CD274 it acts via the enhancer and not the classic ARE-containing promoter.
- **Inference level:** Level 1 (expression associations in TCGA tumors) + level 2 (overexpression and reporters in HEK293T); no levels 3 or 4
- **Validation:** no replication in tumor lines; no validation of direct binding
- **Limitations:** The authors indicate that the regulation is cell-specific and in vivo and in vitro studies are lacking. In addition: HEK293T is neither tumor tissue nor does it express the PD-L1 context; overexpression without loss of function or ChIP, so “direct regulation” is inferred only from the reporter; the pan-cancer tissue correlation is confounded with infiltrate and purity (not adjusted, not determined); the systematic conclusions about “all” checkpoints are tested only with CD47 and CD274; the discussion assumes that tumor ROS activates CNC-bZIP, without measuring it; correlations without per-tumor coefficients or a complete list; the abstract's prognosis lacks endpoint, cutoff, HR or detailed survival (it does not count as confirmation); supplement not accessible
- **Our interpretation:** Weak level 1–2 evidence: overexpression in HEK293T and correlation in TCGA. Useful only to point to NFE2L1/2 as candidates (with the CD274 enhancer), not as a mechanism proven in tumors.

## E-026 (Ref. 43)

Wang, J.; Ge, J.; Wang, Y.; Xiong, F.; Guo, J.; Jiang, X.; Zhang, L.; Deng, X.; Gong, Z.; Zhang, S.; Yan, Q.; He, Y.; Li, X.; Shi, L.; Guo, C.; Wang, F.; Li, Z.; Zhou, M.; Xiang, B.; Li, Y.; Xiong, W.; Zeng, Z. EBV miRNAs BART11 and BART17-3p promote immune escape through the enhancer-mediated transcription of PD-L1. Nat Commun 2022, 13, 866. https://doi.org/10.1038/s41467-022-28479-2

DOI: 10.1038/s41467-022-28479-2 · PMID: 35165282

- **Design:** mixed: patient tissue, cell lines and xenografts; exploratory
- **Context:** NPC and gastric adenocarcinoma with and without EBV; HONE1, AGS, C666-1 and SNU-719 lines (EBV-positive: C666-1, SNU-719, HONE1-EBV and AGS-EBV)
- **Population / model:** qRT-PCR in 82 NPC (42 EBV+, 40 EBV−) and 31 normal epithelia; IHC in 52 NPC (39 EBV+, 13 EBV−) with 36 normal and in 40 GC (25 EBV+, 15 EBV−) with 20 normal; nude mice (n = 8 per group); TCGA and GEO as support
- **Cohort / independence:** tissues from two hospitals of Central South University (2016–2019); the study's own lines
- **Methods:** EBV RNA ISH; mimics and inhibitors of miR-BART11 and miR-BART17-3p; 3'UTR luciferase and enhancers B and E (FOXP1 site mutants); RIP, ChIP (FOXP1, PBRM1, H3K27ac, H3K4me1), 3C, EMSA, Co-IP, LC-MS/MS; T-cell coculture; xenografts with adoptive T cells and atezolizumab
- **Finding:** Two EBV miRNAs (BART11 and BART17-3p) raise PD-L1: BART11 represses FOXP1 and BART17-3p represses PBRM1; both factors, together with the PBAF complex, repress a CD274 enhancer; without them the enhancer–promoter interaction and PD-L1 increase.
- **Inference level:** Level 1 in tissues (small cohorts from two hospitals); level 2 with gain and loss of function, ChIP, 3C and reporters; partial level 3 in nude-mouse xenografts with adoptive T-cell transfer (without an intact murine immune system); no level 4 or ICI-treated clinical cohort
- **Validation:** two tumors, several lines; no clinical ICI cohort; nude mice with transferred human T cells
- **Limitations:** The authors indicate that they could not determine the PBRM1 binding sites and that regulation in antigen-presenting cells was not studied; IFNγ is hardly expressed in NPC. In addition: the FOXP1 binding site is predicted (JASPAR) and supported by EMSA and mutants; nude-mouse model, without its own immune system; tissue PD-L1 measured in small cohorts (EBV− NPC: 13 by IHC); EBV miRNAs are mixed with effects of the whole virus (infected lines are used); no independent replicate; the effect of atezolizumab is one of attenuation and not abolition
- **Our interpretation:** One of the few studies with gain and loss of function, ChIP, 3C and mouse for a CD274 enhancer; it remains from a single group and in EBV+ models. It should not be extrapolated to tumors without EBV. Funding NSFC 82072564; no conflicts of interest declared.

## E-027 (Ref. 34)

Papalexi, E.; Mimitou, E.P.; Butler, A.W.; Foster, S.; Bracken, B.; Mauck, W.M.; Wessels, H.H.; Hao, Y.; Yeung, B.Z.; Smibert, P.; Satija, R. Characterizing the molecular regulation of inhibitory immune checkpoints with multimodal single-cell screens. Nat Genet 2021, 53, 322-331. https://doi.org/10.1038/s41588-021-00778-2

DOI: 10.1038/s41588-021-00778-2 · PMID: 33649593

- **Design:** experimental in vitro (genetic screen); exploratory with targeted validation
- **Context:** THP-1 (human monocytic leukemia line), not a solid tumor; IFNγ stimulation
- **Population / model:** THP-1 with inducible Cas9; 7,566 CITE-seq profiles; library of 111 gRNAs (26 genes, 3–4 gRNAs per gene and 10 controls); 30,328 cells, 22,606 with detectable gRNA and 22,573 assignable; 3 independent transductions
- **Cohort / independence:** the study's own line (Satija/Smibert; no patient data)
- **Methods:** CITE-seq of PD-L1, PD-L2 and CD86; ECCITE-seq with IFNγ 10 ng/ml; mixscape to separate perturbed cells from those that “escape”; validation with a focused screen (27 gRNAs, 6 genes; high versus low PD-L1 by cytometry; 2 replicates), with independent gRNAs, JQ1, transient NRF2 overexpression and bulk RNA-seq; decitabine 0.25 µM for 3 days among the inducers
- **Finding:** Of 26 candidate genes, 8 modify protein PD-L1 (5 positive, 3 negative); BRD4 and CUL3 are negative regulators; CUL3-KEAP1 acts on PD-L1 via NRF2 (NRF2 overexpression raises PD-L1 mRNA and protein), independently of IFNγ.
- **Inference level:** Level 2 by CRISPR perturbation and overexpression in a single main line (THP-1); levels 1, 3 and 4 do not apply; does not confirm the mechanism in tumors or in patients
- **Validation:** focused screen in the same line with 2 replicates, independent gRNAs and NRF2 overexpression; THP-1 only
- **Limitations:** The authors point out that mixscape depends on a transcriptional change to classify cells and that the binary classification simplifies. In addition: a single line (THP-1, monocytic, from acute leukemia), without solid tumors or patients; IFNγ-induced PD-L1; the panel is 26 genes chosen by correlation with PD-L1; the direct role of NRF2 at the promoter is taken from the literature (no ChIP was done); the discrepancy of BRD4 with JQ1 is attributed to other JQ1 targets without testing it; mixscape may not detect effects limited to protein, epigenetic state or function; NRF2 without ChIP; JQ1 with unidentified other targets; no animals or patients
- **Our interpretation:** One of the few genetic screens with a protein readout. The JQ1–BRD4 discrepancy requires caution in reading the effects of BET inhibitors on PD-L1. It is a single model of monocytic leukemia: it should not be extrapolated to carcinomas.

## E-028 (Ref. 46)

Garcia-Diaz, A.; Shin, D.S.; Moreno, B.H.; Saco, J.; Escuin-Ordinas, H.; Rodriguez, G.A.; Zaretsky, J.M.; Sun, L.; Hugo, W.; Wang, X.; Parisi, G.; Saus, C.P.; Torrejon, D.Y.; Graeber, T.G.; Comin-Anduix, B.; Hu-Lieskovan, S.; Damoiseaux, R.; Lo, R.S.; Ribas, A. Interferon Receptor Signaling Pathways Regulating PD-L1 and PD-L2 Expression. Cell Rep 2017, 19, 1189-1201. https://doi.org/10.1016/j.celrep.2017.04.031

DOI: 10.1016/j.celrep.2017.04.031 · PMID: 28494868

- **Design:** experimental in vitro (shRNA and reporter screen) plus TCGA correlation and a minimal biopsy series; exploratory
- **Context:** human melanoma; M244, M263 and M381 lines; biopsies from patients treated with anti-PD-1
- **Population / model:** 3 lines with a PD-L1 promoter reporter; 180 shRNAs against 33 genes; TCGA-SKCM; 5 patients with on-treatment biopsies (2 responders, 3 nonresponders)
- **Cohort / independence:** the study's own lines (UCLA); biopsies from 5 patients of the same group; TCGA-SKCM reused
- **Methods:** DsRed-luciferase reporter under the CD274 promoter and shRNA screen after IFNγ 100 U/ml for 8 h (RSA analysis); deletions of predicted sites (MotEvo) in the PD-L1 and PD-L2 promoters; IRF1 and STAT3 ChIP; CRISPR; nCounter and RNA-seq; unpaired Student's t
- **Finding:** The IFNγ–JAK1/JAK2–STAT1/STAT2/STAT3–IRF1 pathway regulates PD-L1, with IRF1 binding to the promoter; PD-L2 responds to IFNβ and IFNγ, and deleting the putative STAT1/STAT3 site of its promoter lowers reporter activity; binding of STAT1 was not shown.
- **Inference level:** Levels 1 (TCGA) and 2 (loss of function and ChIP in vitro); level 1 in patients (exploratory) (5 on-treatment patients, no baseline predictive capacity); no level 3
- **Validation:** three lines; no validation cohort for the biopsies
- **Limitations:** 5 biopsies (2 versus 3), on treatment and not pretreatment; no formal statistics for that analysis in the text examined; predicted binding sites (MotEvo) with ChIP confirmation only for IRF1; STAT3 ChIP in a single line (M381); the authors point out that the response may be due to antigen presentation and not only to the ligands; this is interferon-signaling work, not epigenetic regulation in the strict sense; text/figure discrepancy for IRF1–PD-L2 (0.83 vs 0.81); N of TCGA not given; CRISPR KO does not reproduce the shRNA screen for MAPK14, CRKL and PI3K
- **Our interpretation:** The reference for the interferon pathway at the promoter; it helps delimit how much of PD-L1 induction is signaling and not chromatin. The clinical part (5 biopsies) is only illustrative. A published erratum (Cell Rep 2019;29:3766) corrects the description of the cloning site and two primers; it does not change results.

## E-029 (Ref. 31)

Wu, Y.; Zhou, L.; Zou, Y.; Zhang, Y.; Zhang, M.; Xu, L.; Zheng, L.; He, W.; Yu, K.; Li, T.; Zhang, X.; Chen, Z.; Zhang, R.; Zhou, P.; Zhang, N.; Zheng, L.; Kang, T. Disrupting the phase separation of KAT8-IRF1 diminishes PD-L1 expression and promotes antitumor immunity. Nat Cancer 2023, 4, 382-400. https://doi.org/10.1038/s43018-023-00522-1

DOI: 10.1038/s43018-023-00522-1 · PMID: 36894639

- **Design:** experimental in vitro and in vivo (genetic screen, condensate biology, blocking peptide); exploratory
- **Context:** human (A375, 143B and others) and murine lines; LLC1, CT26 and 4T1 models; human cancer samples (lung, melanoma, breast, gastric)
- **Population / model:** genome-wide knockout screen after IFNγ; C57BL/6N, BALB/c and NOG mice (n = 6 per group in LLC1); human tissue arrays of several organs
- **Cohort / independence:** the study's own lines (Sun Yat-sen University Cancer Center)
- **Methods:** genome-wide CRISPR screen after IFNγ; TurboID; Co-IP; phase separation in vitro (PEG droplets) and in cells (OptoDroplets, FKBP-FRB); FRAP; ChIP; IRF1 K78R knock-in in A375; dCas9-SunTag to mark the promoter; peptide 2142-R8 5 mg/kg; cytotoxicity assays with T cells
- **Finding:** KAT8, an H4K16 histone acetyltransferase, forms condensates with IRF1 after IFNγ; it acetylates IRF1 at K78 and this increases its binding to the CD274 promoter; peptide 2142-R8 breaks the condensate, lowers PD-L1 and reduces tumor growth in mice.
- **Inference level:** Level 1 correlational in human tissue (concordance 33/43, commercial multi-organ array); level 2 by perturbations, point editing (IRF1 K78R) and ChIP in lines; level 3 by perturbation of the mechanism in mouse (n = 6 per group); no level 4 (not related to survival, prognosis or response in a patient cohort). Lines and models from the same work are not independent confirmations
- **Validation:** three syngeneic mouse models (LLC1, CT26, 4T1); KAT8–PD-L1 correlation in a commercial array of 43 samples (33/43 concordant); no clinical cohort
- **Limitations:** The Discussion as examined has no limitations section. Our observations: phase separation is shown with overexpressed proteins and in vitro with PEG, although they compare with endogenous concentrations; the peptide is a cell-penetrating drug (R8) whose specificity against other IRF1 interactions is not addressed in the text examined; in mice with PD-1 blocked there is no additional benefit, suggesting overlap and not synergy; syngeneic models with n = 6; assays with purified proteins; groups of six mice; it is not exhaustively excluded that the peptide interacts with other parts of IRF1 (Mut–R8, KAT8 loss, K78R and other genes support the mechanism); no therapeutic validation in patients; a 2026 author correction fixes the data of Fig. 5n, a gene-symbol labelling error and the mouse strains, without changing the central conclusions
- **Our interpretation:** One of the most complete mechanisms for a chromatin mark (H4K16ac by KAT8) at CD274, with mouse and peptide. The evidence is preclinical. No conflicts of interest declared; Chinese public funding (p. 400).

## E-030 (Ref. 65)

Luo, H.; Hu, B.; Gu, X.R.; Chen, J.; Fan, X.Q.; Zhang, W.; Wang, R.T.; He, X.D.; Guo, W.; Dai, N.; Jian, D.; Li, Q.; Xu, C.X.; Jin, H. The miR-23a/27a/24 - 2 cluster drives immune evasion and resistance to PD-1/PD-L1 blockade in non-small cell lung cancer. Mol Cancer 2024, 23, 285. https://doi.org/10.1186/s12943-024-02201-w

DOI: 10.1186/s12943-024-02201-w · PMID: 39736629

- **Design:** mixed: patient cohort, cell lines and murine models; exploratory
- **Context:** NSCLC; H1299 and H1650 lines; LLC in C57BL/6J mice; T cells from 20 healthy donors
- **Population / model:** 82 NSCLC patients (Daping Hospital); 20 PBMC donors; lines and xenografts
- **Cohort / independence:** 82 cases of the study itself (Daping Hospital); the study's own lines
- **Methods:** high or low expression defined by tumor versus adjacent tissue (high if all miRNAs of the cluster rise); Kaplan-Meier with log-rank; CD8 IHC; RNA-seq and proteomics; luciferase, EMSA, ChIP-qPCR; T-cell coculture; LLC models with anti-PD-L1, LF3 (blocks β-catenin/TCF4) and eIF3B inhibition
- **Finding:** The high cluster is associated with worse OS and DFS and less CD8 in 82 patients; in cells it raises PD-L1 by repressing CBLB and lowers MHC-I by repressing MITF (which raises eIF3B); TCF4/β-catenin maintain cluster expression; in mouse, inhibiting eIF3B restores sensitivity to anti-PD-L1.
- **Inference level:** Levels 1 (tissue and survival in 82 patients), 2 (in vitro perturbations with tumor cells and TCF4), 3 (murine LLC) and exploratory prognosis (not predictive of ICI benefit; no ICI treatment in the cohort)
- **Validation:** no independent cohort; no patients treated with anti-PD-1 in the text examined
- **Limitations:** The abstract speaks of resistance to blockade “in patients”, but the resistance is shown in the murine LLC model; in the 82 patients the relationship is with survival and CD8, with no ICI treatment described (not determined in the supplement); the “high” group requires all three miRNAs to rise at once versus adjacent tissue and the partition is post hoc; mechanism based on miRNA and the Wnt pathway, not directly on chromatin; no prespecification of the high/low definition; the sentence on resistance in patients exceeds what was proven; no independent cohort (GEO only for functional enrichment)
- **Our interpretation:** Its relevance to this review is marginal: it is regulation by miRNA and Wnt, not by chromatin. The sentence on resistance in patients is not supported by clinical treatment data in the text examined; it supports only a murine model and a prognostic association.

## E-031 (Ref. 32)

Wen, A.; Feng, X.; Li, Y.; Cui, X.; Zou, Q.; Cai, Y.; Jin, J.; He, Y. Epigenetic activation of CD274/PD-L1 by the MSL complex expands its role beyond dosage compensation. Front Immunol 2025, 16, 1711451. https://doi.org/10.3389/fimmu.2025.1711451

DOI: 10.3389/fimmu.2025.1711451 · PMID: 41409271

- **Design:** experimental in vitro plus analysis of public databases; exploratory
- **Context:** mainly HEK293T (embryonic kidney); LNCaP, HCT116, HeLa and MCF-7 for confirmation; pan-cancer correlation in TIMER and GEPIA2
- **Population / model:** HEK293T knockout of MSL1 or MSL3 (CRISPR); 4 tumor lines with overexpression or shRNA; public pan-cancer data
- **Cohort / independence:** the study's own lines; TIMER/GEPIA2 reused
- **Methods:** RNA-seq of the knockouts; MSL1 overexpression and shRNA; rescue with MSL1 reintroduction; luciferase with promoter fragments (−1070 to −105); ChIP-qPCR and ChIP-seq of MSL1 and H4K16ac; Poly I:C in LNCaP; TIMER and GEPIA2
- **Finding:** MSL1 activates CD274 transcription: its deletion lowers CD274, its overexpression raises it, and it binds near −700 bp of the promoter with H4K16 acetylation by MOF.
- **Inference level:** Level 2 by perturbation, rescue, reporter and ChIP in cells (supported mainly in HEK293T); level 1 by associations in public tumor data; level 1 in patients (exploratory prognosis) (MSL1 in BRCA, log-rank p = 0.02, reused public data, without independent confirmation or response to immunotherapy); no level 3
- **Validation:** confirmation in four tumor lines; rescue in HEK293T; no animal model
- **Limitations:** Main model HEK293T (nontumor); MSL1/MSL3 knockout alters microtubule organization and thousands of genes, so CD274 is one of many targets (pleiotropy); the shMSL1 effect is modest in some lines (18–26%); the authors note that STAT3 rises when MSL1 falls, suggesting compensation; TIMER correlations are weak (ρ from 0.031); the Fig. 6 legend had a later correction; effect on the immune response is not tested; the PDF contains the corrected Fig. 6E and the correction also reports an alignment adjustment of GAPDH in Fig. 5B; Fig. 6E does not by itself verify physical MSL1–MOF interaction; the correlations are Pearson and some are not significant; Fig. 1B is attributed to TIMER (legend) and to GEPIA2 (Methods)
- **Our interpretation:** A model result, based on HEK293T and overexpressing lines; it shows that the MSL complex can activate CD274, but not that it does so in patients' tumors. The effect is pleiotropic and the key figure legend had a correction.

## E-032 (Ref. 15)

Larsen, T.V.; Dybdal, N.; Daugaard, T.F.; Lade-Keller, J.; Lin, L.; Sorensen, B.S.; Nielsen, A.L. Examination of the Functional Relationship between PD-L1 DNA Methylation and mRNA Expression in Non-Small-Cell Lung Cancer. Cancers (Basel) 2023, 15, 1909. https://doi.org/10.3390/cancers15061909

DOI: 10.3390/cancers15061909 · PMID: 36980795

- **Design:** experimental in vitro plus a small series of tumors; exploratory
- **Context:** NSCLC; 14 lines with different mutations; lung adenocarcinomas without EGFR mutations or ALK rearrangement; HEK293T as a nontumor model for editing
- **Population / model:** 14 NSCLC lines; erlotinib-resistant HCC827 clones; 31 adenocarcinomas and 12 adjacent tissues (Aarhus); HEK293T with inducible dCas9
- **Cohort / independence:** the study's own lines and 31 cases (Aarhus University Hospital)
- **Methods:** pyrosequencing of CpG cg19724470 (south of the CpG island, 434 bp after the start site) and of a nearby CpG (chr9:5,450,951); DepMap expression and RT-qPCR; IFNγ 10 ng/ml for up to 7 days; azacitidine 48 h; CRISPR-Cas9 deletions; dSaCas9-TET1 and dSpCas9-DNMT3A (with catalytically inactive controls); 22C3 IHC (TPS); Spearman
- **Finding:** In lines, cg19724470 methylation correlates inversely with PD-L1 mRNA, but that CpG does not regulate expression (its deletion does not change it) and IFNγ induces PD-L1 without changing methylation; in tumors the correlation is weak.
- **Inference level:** Level 2: functional evidence by targeted epigenetic editing, with catalytically inactive controls, limited to HEK293T; level 1: observational evidence in 31 human tumors, with a weak association between methylation and expression
- **Validation:** 14 lines; targeted editing only in HEK293T (nontumor); tumors from one center
- **Limitations:** 31 tumors and 12 pairs, with an effective n of 28–30 per analysis; dCas9-DNMT3A editing was done in HEK293T and with n = 2 for methylation; the azacitidine effect does not discriminate the promoter's role from that of the whole genome (acknowledged); the CpG chosen is in the south of the island and not in the central promoter, which is demethylated; analyses with whole-tissue samples without adjustment for cellularity; no ICI-treated patients
- **Our interpretation:** The most cautious study in this table on CD274 methylation: the correlation exists but does not imply that that CpG regulates, IFNγ induces without touching methylation, and targeted editing works in a nontumor model. Useful to counterbalance correlation studies. Small tumor sample.

## E-033 (Ref. 61)

Long, S.; Huang, G.; Ouyang, M.; Xiao, K.; Zhou, H.; Hou, A.; Li, Z.; Zhong, Z.; Zhong, D.; Wang, Q.; Xiang, S.; Ding, X. Epigenetically modified AP-2α by DNA methyltransferase facilitates glioma immune evasion by upregulating PD-L1 expression. Cell Death Dis 2023, 14, 365. https://doi.org/10.1038/s41419-023-05878-x

DOI: 10.1038/s41419-023-05878-x · PMID: 37330579

- **Design:** experimental in vitro and in vivo with an associative tissue cohort
- **Context:** glioma (grades II–IV, emphasis on high grade); subcutaneous (B16F10, CT26) and intracranial (GL261) murine models
- **Population / model:** human glioma tissues (IHC, qRT-PCR; n per analysis given only in figures), U87 and U251 lines, coculture with CD8+ from PBMC, mice with B16F10, CT26 and GL261; TCGA data
- **Cohort / independence:** own tissue cohort (Hunan Normal University); TCGA for confirmation
- **Methods:** IHC and qRT-PCR; luciferase, EMSA and ChIP on the CD274 promoter; cycloheximide with NH4Cl or MG132; coculture with CD8+; Tfap2a overexpression and anti-CD8 depletion in mice; MSP, bisulfite sequencing, decitabine, coimmunoprecipitation, EZH2 shRNA and ChIP at the AP-2α promoter
- **Finding:** Low AP-2α is associated with high PD-L1 in high-grade glioma; AP-2α binds the CD274 promoter, represses its transcription and promotes lysosomal degradation of PD-L1; the AP-2α promoter is methylated and the EZH2/H3K27me3/DNMT1 complex is enriched there; decitabine plus anti-PD-1 reduces the tumor in GL261.
- **Inference level:** Levels 1 (IHC and TCGA associations), 2 (perturbations in cells) and 3 (in vivo models, including intracranial GL261); no level 4 (TCGA without clinical outcome or patient response)
- **Validation:** mouse models with three lines and TCGA; no independent cohort of patients with ICI
- **Limitations:** the decitabine effect is global and the effect on AP-2α is not isolated (decitabine raises Pdl1 by other mechanisms, as the authors acknowledge); evidence of AP-2α promoter methylation comes from MSP and sequencing in few lines and samples; AP-2α rescue does not separate transcription from degradation; extrapolations to other solid tumors are the authors' text and not from these data; no limitations section; figures and supplement not examined; the subcutaneous murine models (B16F10, CT26) are not gliomas; strain discrepancy for B16F10 (BALB/c vs C57BL/6); n per group of the GL261 experiment not determined; TCGA without n or coefficient in the text; siRNA and not shRNA against EZH2
- **Our interpretation:** An example of indirect regulation: methylation affects a repressor and not the CD274 promoter. Useful to qualify the role of demethylation according to the level at which it acts. The evidence is from models and with samples not quantified here.

## E-034 (Ref. 77)

Angulo-Aguado, M.; Orjuela-Amarillo, S.; Mora-Jácome, J.F.; Córdoba, L.P.; Gallego-Ortiz, A.; Gaviria-Sabogal, C.C.; Contreras, N.; Figueroa, C.; Ortega-Recalde, O.; Morel, A.; Fonseca-Mendoza, D.J. Functional analysis of CTLA4 promoter variant and its possible implication in colorectal cancer immunotherapy. Front Med (Lausanne) 2023, 10, 1160368. https://doi.org/10.3389/fmed.2023.1160368

DOI: 10.3389/fmed.2023.1160368 · PMID: 37601778

- **Design:** case–control plus in vitro functional assays
- **Context:** colorectal cancer; Colombian population (Bogotá)
- **Population / model:** 98 CRC patients and 424 Latin American controls without cancer from gnomAD v2.1.1; COS-7, HCT116 and Jurkat lines
- **Cohort / independence:** own cohort (Hospital Universitario Mayor Méderi, 2017–2021); controls from gnomAD
- **Methods:** rs5742909 genotyping; genetic models with AIC; binding-site prediction with Genomatix; luciferase with C and T alleles and LEF1 or TCF7 cotransfection; EMSA with nuclear extracts
- **Finding:** The c.-319C>T variant was associated with higher CRC risk (dominant model, OR 1.89; 95% CI 1.11–3.23; p = 0.023); in luciferase the T allele changed promoter activity in a direction that differed by line and factor.
- **Inference level:** Levels 1 (genetic association with susceptibility) and 2 (reporter and EMSA, preliminary and dependent on cell context); no levels 3 or 4
- **Validation:** no replication in an independent sample (acknowledged); the functional effect was evaluated only with constructs
- **Limitations:** controls from a public database without clinical data; no blinding in genotyping; possible selection bias; no independent replicate; cofactors such as β-catenin or Groucho were not evaluated; the direction of the T allele effect changes by line and factor, so it does not support a single direction; the effect on endogenous CTLA4 or its protein was not measured; a single TT homozygote among the 522 genotyped; lower CI barely above 1; no multivariable adjustment; interpretive contradiction in the EMSA; effect dependent on line and factor; no endogenous CTLA4 or T-cell function
- **Our interpretation:** The only genetic–regulatory study of CTLA4 in CRC in this table; the association is modest (CI close to 1) and the functional effect is dependent on cell context, so it is cited as a hypothesis and not as a mechanism.

## E-035 (Ref. 9)

Klümper, N.; Wüst, L.; Saal, J.; Ralser, D.J.; Zarbl, R.; Jarczyk, J.; Breyer, J.; Sikic, D.; Wullich, B.; Bolenz, C.; Roghmann, F.; Hölzel, M.; Ritter, M.; Strieth, S.; Hartmann, A.; Erben, P.; Wirtz, R.M.; Landsberg, J.; Dietrich, D.; Eckstein, M. PD-L1 (CD274) promoter hypomethylation predicts immunotherapy response in metastatic urothelial carcinoma. Oncoimmunology 2023, 12, 2267744. https://doi.org/10.1080/2162402x.2023.2267744

DOI: 10.1080/2162402x.2023.2267744 · PMID: 37868689

- **Design:** retrospective multicenter cohort of patients treated with ICB, plus cell-line experiments
- **Context:** metastatic urothelial carcinoma treated with anti-PD-1 (75%) or anti-PD-L1 (25%), first (32%) and second line (68%)
- **Population / model:** 107 patients from five German academic centers (pretreatment samples); TCCSUP, RT-112, T24 and RT-4 lines
- **Cohort / independence:** own multicenter cohort (five German centers); PD-L1 qMSP from the Bonn group, the same assay as in E-036
- **Methods:** duplex qMSP of mPD-L1 in FFPE tissue (reference ACTB); PD-L1 IHC (clone 28-8: IC, TPS, CPS) and sTILs; RECIST v1.1; Kaplan-Meier, log-rank, univariate and multivariable Cox; decitabine 100 µM for 240 h with IFNγ 1000 U/ml for 24 h in lines, assessed by IHC and FACS
- **Finding:** Lower mPD-L1 was associated with better response and the lowest quartile with longer PFS and OS; in multivariable Cox, mPD-L1 in quartiles 2–4 remained a factor of worse prognosis; decitabine plus IFNγ raised membrane PD-L1 in urothelial lines.
- **Inference level:** Level 1 clinical (association in ICB-treated patients, retrospective, without independent validation; a reading of prediction, not of causality); level 2 experimental (lines with decitabine and IFN-γ)
- **Validation:** no independent validation cohort; cutoff by quartiles defined in the same cohort; the line experiments do not prove that methylation explains the clinical response
- **Limitations:** retrospective, n = 107, mixture of treatment lines and of anti-PD-1 and anti-PD-L1; cutoff at the lower quartile defined in the same cohort (the continuous association did not reach significance); whole tissue without attributing methylation to cell types (acknowledged limitation); CD274 copy number was not analyzed (acknowledged); decitabine in lines is global demethylation and does not isolate the promoter; the abstract says PD-L1 IHC was not associated with response or survival, but Table 2 shows that TPS and CPS were associated in univariate analysis (without independence in multivariable); Table 2 of the article was taken as correct; a coauthor of this study declares patents on immune-checkpoint methylation licensed to Qiagen (p. 9)
- **Our interpretation:** One of the few studies in this table with ICB-treated patients, and the reading is one of prediction, not causality. The signal is nonlinear (lower quartile).

## E-036 (Ref. 12)

Gevensleben, H.; Holmes, E.E.; Goltz, D.; Dietrich, J.; Sailer, V.; Ellinger, J.; Dietrich, D.; Kristiansen, G. PD-L1 promoter methylation is a prognostic biomarker for biochemical recurrence-free survival in prostate cancer patients following radical prostatectomy. Oncotarget 2016, 7, 79943-79955. https://doi.org/10.18632/oncotarget.13161

DOI: 10.18632/oncotarget.13161 · PMID: 27835597

- **Design:** biomarker study with a training cohort (TCGA) and an independent validation cohort; retrospective observational
- **Context:** prostate cancer after radical prostatectomy; outcome: biochemical recurrence (BCR)
- **Population / model:** training: 498 tumors and 65 normal adjacent tissues from TCGA (450K); validation: 299 patients (qMSP)
- **Cohort / independence:** TCGA (training) plus own validation cohort; same group and qMSP assay as E-035
- **Methods:** five 450K probes of the CD274 promoter in TCGA; qMSP designed in the region of probe cg19724470; univariate and bivariate Cox, Kaplan-Meier; PD-L1 IHC in the validation cohort
- **Finding:** High CD274 methylation was associated with biochemical recurrence in training (HR 2.60) and validation (HR 1.24); there was no correlation with protein, and both parameters gave independent prognostic information.
- **Inference level:** Level 1, with prognostic validation in an independent cohort by another technology (qMSP), but without external validation of a prespecified threshold or predictive evidence of response to ICB
- **Validation:** validation cohort independent of the training cohort (299 patients) with another technique, with an HR of smaller magnitude (1.24, per continuous unit, versus 2.60 dichotomized in training: not comparable)
- **Limitations:** whole tissue, without separating cell types (the authors point this out); no ICB data, so the predictive use is the authors' speculation; the absence of a methylation–protein correlation remains unexplained (the authors propose posttranscriptional regulation by miRNA, without demonstrating it); cutoff optimized in the validation; the predictive probe (cg19724470) is at the edge of the CpG island; cutoffs were optimized independently in each cohort (52.75% and 0.98%), without a prespecified threshold (p. 10); apparent erratum in Table 1: cg40305799 should be cg14305799 according to figures and text (pp. 2–4); a coauthor of this study declares a pending patent on immune-checkpoint methylation (p. 11)
- **Our interpretation:** A prognostic biomarker of recurrence and not of response to immunotherapy. Its value for the review is to show that methylation and PD-L1 protein do not overlap.

## E-037 (Ref. 75)

McGuire, M.H.; Herbrich, S.M.; Dasari, S.K.; Wu, S.Y.; Wang, Y.; Rupaimoole, R.; Lopez-Berestein, G.; Baggerly, K.A.; Sood, A.K. Pan-cancer genomic analysis links 3'UTR DNA methylation with increased gene expression in T cells. EBioMedicine 2019, 43, 127-137. https://doi.org/10.1016/j.ebiom.2019.04.045

DOI: 10.1016/j.ebiom.2019.04.045 · PMID: 31056473

- **Design:** pan-cancer TCGA analysis plus ex vivo experiments in mouse T cells and reanalysis of third-party data
- **Context:** ten TCGA tumor types (the text lists eleven names: internal discrepancy of the article) and C57Bl/6 mouse splenocytes
- **Population / model:** TCGA tumor and normal samples (data downloaded in March 2013); spleen T cells from four female C57Bl/6 mice; Dnmt3a-knockout data reanalyzed from Ghoneim et al.
- **Cohort / independence:** TCGA (2013 download) and third-party data (Ghoneim et al.)
- **Methods:** region-wise methylation–expression correlation with 450K probes and RNA-seq; survival analysis; pathway and network analysis; activation with anti-CD3/CD28 and IL-2; decitabine 500 nM for 72 h; qPCR and 3'UTR methylation analysis
- **Finding:** 3'UTR methylation correlates positively with expression; in mouse T cells Havcr2 (TIM-3) increases about 50-fold with activation and its 3'UTR gains methylation, and decitabine reduces both.
- **Inference level:** Level 1 associative in TCGA and limited level 2 functional ex vivo in murine T cells; does not show regulation of HAVCR2 in tumor cells; the direction depends on the region (3'UTR versus promoter)
- **Validation:** a single set of mice; the Dnmt3a knockout effect comes from other authors' data; expression in T cells of human tumors is deduced from the association with T-cell counts, without analysis of isolated cells
- **Limitations:** the causal relationship of the 3'UTR is inferred from decitabine and Dnmt3a knockout, which affect all methylation and not that site (the authors themselves acknowledge it could be a consequence of expression); two 3'UTR CpGs were studied; mouse and not human for the HAVCR2 experiment; TIM-3 was not measured as protein in the mouse experiments in the text examined; the article is about T cells, not tumors; discrepancy between ten announced types and eleven names listed; the authors acknowledge that 3'UTR methylation could be a consequence of expression (p. 134); T-cell count estimated, not histological; no TIM-3 protein; survival without HR or global directions; animals per bar not broken down; no genomic coordinates of the two CpGs in the figure
- **Our interpretation:** A study in T cells and in mouse: it shows that the direction of methylation depends on the region (3'UTR versus promoter). It should not be extrapolated to checkpoint expression in tumor cells.

## E-038 (Ref. 62)

Wang, Z.; Wang, Z.; Zhang, C.; Liu, X.; Li, G.; Liu, S.; Sun, L.; Liang, J.; Hu, H.; Liu, Y.; Zhang, W.; Jiang, T. Genetic and clinical characterization of B7-H3 (CD276) expression and epigenetic regulation in diffuse brain glioma. Cancer Sci 2018, 109, 2697-2705. https://doi.org/10.1111/cas.13744

DOI: 10.1111/cas.13744 · PMID: 30027617

- **Design:** bioinformatic analysis of expression and methylation databases (CGGA and TCGA); no experiments
- **Context:** diffuse gliomas of grades II–IV; IDH status
- **Population / model:** CGGA and TCGA cohorts (RNA-seq), validation with CGGA microarray and GSE16011; methylation and miRNA only in TCGA low-grade glioma (LGG) and GBM
- **Cohort / independence:** CGGA and TCGA (public databases; reused in other studies of this table)
- **Methods:** Student's t, Pearson correlation, ROC, gene ontology, Cox; 450K probe cg10586317 and the miR-29 family against B7-H3 expression
- **Finding:** B7-H3 rises with grade and the mesenchymal subtype and is an independent adverse prognostic factor; cg10586317 methylation correlates inversely with expression (R = −0.6335) and miR-29 shows an inverse effect in low-grade glioma.
- **Inference level:** Level 1 associative, without functional validation of the epigenetic regulation; prognostic and subtype data without mechanism or predictive utility for immunotherapy
- **Validation:** expression was validated in four cohorts, but regulation by methylation and miRNA was analyzed only in TCGA and could not be validated (acknowledged by the authors)
- **Limitations:** whole-tissue correlations, without experiments; there are no methylation or miRNA data in CGGA for validation (acknowledged); small n in subgroups such as grade II IDH-wildtype (acknowledged); the effect of promoter methylation and miR-29 is interpreted as regulation based on correlations; in the abstract and the final Discussion the enriched pathway is described as T-cell receptor, whereas the Results indicate the Toll-like receptor pathway (text inconsistency); no 95% CI or effective n in the Cox models (the note calls exp(coef) an “odds ratio”); n per IDH subgroup and per grade not stated; no validation of methylation and miR-29 in CGGA
- **Our interpretation:** Associative evidence from public databases: it serves to flag correlations and the role of IDH context, not mechanism. The article is internally inconsistent about the enriched pathway.

## E-039 (Ref. 48)

Sumida, T.S.; Dulberg, S.; Schupp, J.C.; Lincoln, M.R.; Stillwell, H.A.; Axisa, P.P.; Comi, M.; Unterman, A.; Kaminski, N.; Madi, A.; Kuchroo, V.K.; Hafler, D.A. Type I interferon transcriptional network regulates expression of coinhibitory receptors in human T cells. Nat Immunol 2022, 23, 632-642. https://doi.org/10.1038/s41590-022-01152-y

DOI: 10.1038/s41590-022-01152-y · PMID: 35301508

- **Design:** experimental in vitro in primary human T cells, with transcription-factor perturbation and reanalysis of COVID-19 scRNA-seq data
- **Context:** human CD4+ and CD8+ peripheral-blood T cells (no tumor context); acute SARS-CoV-2 infection as an in vivo correlate
- **Population / model:** naïve and memory T cells from healthy donors; for time-course RNA-seq a single healthy subject with three repeated experiments; published scRNA-seq data from COVID-19 patients
- **Cohort / independence:** no own cohort; third-party COVID-19 scRNA-seq; authors in common with E-040 (Madi A, Kuchroo VK)
- **Methods:** IFN-β on T cells; qPCR and cytometry; RNA-seq at ten time points up to 96 h; ATAC-seq at 2, 8 and 72 h; shRNA knockdown in naïve cells (lentivirus with Vpx-VLP, 21 targets with at least 60% reduction); footprint analysis (TOBIAS) and regulatory networks
- **Finding:** IFN-β induces PD-1, TIM-3 and LAG-3 and reduces TIGIT in human T cells; transcription-factor perturbation separated two regulatory modules and highlighted SP140 as a differentiator of LAG-3 and TIGIT and STAT3 as a positive regulator of HAVCR2.
- **Inference level:** Levels 2 (shRNA in primary human T cells) and 1 (COVID-19 scRNA-seq); no levels 3 or 4
- **Validation:** COVID-19 correlate with third-party data; the time-course RNA-seq comes from a single donor
- **Limitations:** time-course RNA-seq from a single healthy subject (repeated three times, which does not replace different donors); in vitro culture that only partly models chronic stimulation in cancer or chronic infection (acknowledged); the regulatory network does not exclude that the factors act in other contexts (acknowledged); the in vivo correlate is an acute infection and not a tumor; T-cell function after perturbing each factor is not measured in this text; perturbation in a single donor and without functional assays; public COVID-19 data from a previous study by the same group; a four-day culture does not reproduce chronic tumor stimulation
- **Our interpretation:** It shows that the same stimulus raises some receptors and lowers others, so one cannot speak of a single checkpoint program. It is evidence in T cells, not in tumor cells.

## E-040 (Ref. 49)

Chihara, N.; Madi, A.; Kondo, T.; Zhang, H.; Acharya, N.; Singer, M.; Nyman, J.; Marjanovic, N.D.; Kowalczyk, M.S.; Wang, C.; Kurtulus, S.; Law, T.; Etminan, Y.; Nevin, J.; Buckley, C.D.; Burkett, P.R.; Buenrostro, J.D.; Rozenblatt-Rosen, O.; Anderson, A.C.; Regev, A.; Kuchroo, V.K. Induction and transcriptional regulation of the co-inhibitory gene module in T cells. Nature 2018, 558, 454-459. https://doi.org/10.1038/s41586-018-0206-z

DOI: 10.1038/s41586-018-0206-z · PMID: 29899446

- **Design:** experimental in mouse with single-cell profiles and conditional deletions
- **Context:** murine tumors (B16F10 and MC38-OVA) and T cells with IL-27 induction
- **Population / model:** mice with conditional deletion of Prdm1 and c-Maf in T cells; CD4+ and CD8+ TIL; RNA-seq, scRNA-seq, CyTOF and microarrays
- **Cohort / independence:** own murine models; authors in common with E-039 (Madi A, Kuchroo VK)
- **Methods:** CyTOF and cytometry of TIL; scRNA-seq; IL-27ra KO; computational networks; Prdm1 cKO, c-Maf cKO and double cKO; adoptive transfer; public ChIP-seq and ATAC-seq
- **Finding:** There is a coinhibitory module (PD-1, Tim-3, Lag-3, TIGIT and others, including Procr and Pdpn) induced by IL-27 and cooperatively regulated by Prdm1 and c-Maf: joint deletion, but not individual deletion, nearly eliminates its expression and restrains the B16F10 tumor.
- **Inference level:** Levels 2 (limited: episomal reporter in HEK293T) and 3 (conditional knockouts and adoptive transfers in B16F10, B16-OVA and MC38-OVA); no levels 1 or 4
- **Validation:** murine models; no human replication in this text
- **Limitations:** mouse only; cooperation is inferred from RNA-seq, ChIP-seq data and nonadditive effects and not from a physical mechanism (no physical interaction between Prdm1 and c-Maf was found); the effect on the module cannot be separated from the effect on general T-cell differentiation; the initial part of the article body was not examined; the double knockout changes the functional state of T cells (more effector, more Treg): tumor control is not attributed to the receptors alone; Tim-3 luciferase in HEK293T; module defined with murine B16F10 TIL
- **Our interpretation:** The murine basis of the coinhibitory module; the contribution is that regulation is cooperative and redundant, so a single factor is not enough.

## E-041 (Ref. 44)

Gennert, D.G.; Lynn, R.C.; Granja, J.M.; Weber, E.W.; Mumbach, M.R.; Zhao, Y.; Duren, Z.; Sotillo, E.; Greenleaf, W.J.; Wong, W.H.; Satpathy, A.T.; Mackall, C.L.; Chang, H.Y. Dynamic chromatin regulatory landscape of human CAR T cell exhaustion. Proc Natl Acad Sci U S A 2021, 118, e2104758118. https://doi.org/10.1073/pnas.2104758118

DOI: 10.1073/pnas.2104758118 · PMID: 34285077

- **Design:** experimental in vitro with multi-omics and genome editing
- **Context:** human CAR T cells with the HA-28z CAR (exhaustion by tonic signaling) versus CD19-28z; Jurkat for editing
- **Population / model:** T cells from one donor, naïve and central-memory CD4/CD8 subpopulations, days 0, 7, 10 and 14; published mouse exhaustion data; Jurkat line
- **Cohort / independence:** one donor (according to the text); third-party mouse data
- **Methods:** Omni-ATAC-seq, RNA-seq and HiChIP over time; comparison with mouse data; CRISPR-Cas9 (RNP) deletion of two elements near PDCD1 (5 kb upstream and 98 kb downstream) in Jurkat and of the 5-kb element in HA-28z CAR cells
- **Finding:** CAR-cell exhaustion is accompanied by chromatin changes that precede the phenotype (already at day 7); editing of exhaustion-associated enhancers reduces PD-1 expression in Jurkat and in HA-28z CAR cells.
- **Inference level:** Level 2 (CRISPR perturbation of enhancers in Jurkat and human CAR-T cells in vitro); no levels 1, 3 or 4
- **Validation:** one donor for the multi-omics; editing in an immortalized line and in a tonic-signaling CAR model
- **Limitations:** one donor; exhaustion by CAR tonic signaling only partly models chronic exhaustion in vivo; poorly efficient editing (bimodality attributed by the authors to efficiency and incomplete penetrance); only two loci were edited; the effect on T-cell function is not evaluated in the text examined; only PD-1 is tested; in HA-28z only the 5-kb element; no cytotoxicity or function after editing; CAR-T framing, not tumor PD-L1
- **Our interpretation:** It contributes functional PDCD1 enhancers in human T cells, with the caveat of a single donor and a CAR model. It is a cell-engineering context different from that of tumors treated with ICI.

## E-042 (Ref. 47)

Holzgruber, J.; Martins, C.; Kulcsar, Z.; Duplaine, A.; Rasbach, E.; Migayron, L.; Singh, P.; Statham, E.; Landsberg, J.; Boniface, K.; Seneschal, J.; Hoetzenecker, W.; Berdan, E.L.; Ho Sui, S.; Ramsey, M.R.; Barthel, S.R.; Schatton, T. Type I interferon signaling induces melanoma cell-intrinsic PD-1 and its inhibition antagonizes immune checkpoint blockade. Nat Commun 2024, 15, 7165. https://doi.org/10.1038/s41467-024-51496-2

DOI: 10.1038/s41467-024-51496-2 · PMID: 39187481

- **Design:** experimental in vitro and in vivo with reanalysis of patient scRNA-seq
- **Context:** human and murine melanoma; immunocompetent (C57BL/6) and immunodeficient (NSG) mice
- **Population / model:** six human and six murine melanoma lines; patient samples (cytometry); published scRNA-seq dataset; C57BL/6 and NSG mice
- **Cohort / independence:** own lines and mice; third-party patient scRNA-seq
- **Methods:** IFN-α, IFN-β and IFN-γ on lines; RT-qPCR and PD-1 cytometry; ATAC-seq (YUMM4.1) and ChIP-qPCR (p-STAT1, p-STAT2, IRF9); IFNAR1 blockade (including anifrolumab), ruxolitinib, upadacitinib and deucravacitinib; STAT1 and STAT2 shRNA; anti-PD-1 with and without anti-IFNAR1 or ruxolitinib
- **Finding:** Type I IFN induces PD-1 in melanoma cells by opening chromatin at a PDCD1 enhancer and binding STAT1, STAT2 and IRF9; blocking IFNAR or JAK suppresses that induction and abolishes the benefit of anti-PD-1 in mice.
- **Inference level:** Levels 2 (lines), 3 (immunocompetent and immunodeficient mice) and 1 (third-party patient scRNA-seq); no level 4
- **Validation:** several human and murine lines, two mouse backgrounds; no cohort of patients with ICI
- **Limitations:** the combination with anti-IFNAR1 or ruxolitinib also affects T cells and the microenvironment, so the tumor-intrinsic PD-1 effect is not isolated (the authors use NSG to approach it, where there is no adaptive immunity); the IFN-induced increase of PD-1 in the tumor cell is interpreted as a mechanism of anti-PD-1 efficacy, which is not directly proven in patients; the authors describe the functional regulation of intrinsic PD-1 as poorly understood and its function in the tumor cell is not measured here apart from the effect on the benefit of anti-PD-1; effect not attributable to the tumor alone in immunocompetent mice (T-cell changes); scRNA-seq counts are cells, not patients; exact p values only in source data
- **Our interpretation:** Important for the narrative because the clinical sense is the opposite of what would be expected: inhibiting the pathway can remove the target of anti-PD-1. The effect comes from a preclinical model.

## E-043 (Ref. 11)

Xu, T.; Fang, Y.; Gu, Y.; Xu, D.; Hu, T.; Yu, T.; Xu, Y.Y.; Shen, H.Y.; Ma, P.; Shu, Y. HDAC inhibitor SAHA enhances antitumor immunity via the HDAC1/JAK1/FGL1 axis in lung adenocarcinoma. J Immunother Cancer 2024, 12, e010077. https://doi.org/10.1136/jitc-2024-010077

DOI: 10.1136/jitc-2024-010077 · PMID: 39384195

- **Design:** experimental in lines and mouse, with human tissues for correlation
- **Context:** lung adenocarcinoma (LUAD); C57BL/6J (LLC) and BALB/c nude (H1299 or LLC) mice
- **Population / model:** H1299 and A549 lines; LLC cells; coculture with human CD8+; tissue array of 48 tumors and 48 adjacent tissues; TCGA-LUAD
- **Cohort / independence:** own models; TCGA
- **Methods:** SAHA in vivo and in coculture; RNA-seq; selective HDAC inhibitors and siRNA of HDAC1, 2, 3 and 11; STAT3 ChIP-qPCR at the FGL1 promoter; coimmunoprecipitation and mass spectrometry of JAK1; K269R and K1109R mutants; SAHA with anti-LAG-3 in LLC; multiplex IHC
- **Finding:** SAHA reduces FGL1 by inhibiting HDAC1: JAK1 acetylation at K1109 rises, favoring its degradation and lowering STAT3-driven FGL1 transcription; in mouse CD8+ cells increase and the combination with anti-LAG-3 reduces the tumor further.
- **Inference level:** Level 1 by protein association in human tissue (48 pairs from a single-source array); level 2 by perturbations in lines; level 3 by syngeneic experiments with SAHA, Hdac1 silencing and Fgl1 rescue (n = 5 per group); no own level 4 (no outcome or response was analyzed in a patient cohort)
- **Validation:** two human lines and one murine model; correlation in human tissues from a single array
- **Limitations:** n = 5 mice per group; models poorly sensitive to SAHA and to anti-LAG-3 are lacking (acknowledged); JAK1 acetylation was not measured globally (the authors acknowledge the absence of an acetylome); the SAHA effect is pleiotropic and also modulates MHC class I and II; FGL1 is a ligand and not the LAG-3 receptor; LLC and nude results are used to attribute the effect to adaptive immunity; SAHA increases PD-L1 and modifies MHC-I and MHC-II; no acetylome or enzymatic assay with purified proteins; correlation calculated with tumors and adjacent tissues together; single-source array; murine groups of five animals; no absolute immune counts
- **Our interpretation:** An example of regulation of a checkpoint ligand (FGL1) and not of the receptor; a preclinical, one-off model in LUAD. Public and institutional funding; no conflicts of interest declared (p. 14). Used in the review with an explicit caveat: preclinical evidence on the ligand FGL1, not on LAG-3 or directly on chromatin; the only FGL1 mechanism in this table and a contrast to the effects of HDAC inhibitors on different checkpoints; describe SAHA as pleiotropic and highlight the small size of the animal groups (n = 5).

## E-044 (Ref. 17)

Shen, Y.; Liu, L.; Wang, M.; Xu, B.; Lyu, R.; Shi, Y.G.; Tan, L. TET2 Inhibits PD-L1 Gene Expression in Breast Cancer Cells through Histone Deacetylation. Cancers (Basel) 2021, 13, 2207. https://doi.org/10.3390/cancers13092207

DOI: 10.3390/cancers13092207 · PMID: 34064441

- **Design:** experimental in vitro with correlations in public databases
- **Context:** breast cancer (MCF7 and MDA-MB-231)
- **Population / model:** MCF7 (TET2 KO and shRNA) and MDA-MB-231 (TET2 overexpression); CCLE (57 breast lines); TCGA breast (n = 1904)
- **Cohort / independence:** own lines; CCLE and TCGA
- **Methods:** RNA-seq, RT-qPCR, western blot, ChIP-qPCR, MeDIP and hMeDIP-qPCR, coimmunoprecipitation; IFNγ; 5-aza-CdR; TSA and SAHA; CCLE and TCGA analysis
- **Finding:** TET2 represses PD-L1 transcription in breast cells without depending on its demethylase activity: it recruits HDAC1 and HDAC2 and reduces H3K27ac at the promoter.
- **Inference level:** Level 2: experimental functional evidence in two breast cancer lines (the most complete mechanistic study is in MCF7; MDA-MB-231 is complementary validation); level 1: observational evidence in CCLE and TCGA (secondary analysis of patient tumor data). No own clinical cohort or patients treated with immunotherapy; no mouse
- **Validation:** two breast lines; public correlations
- **Limitations:** two lines; no in vivo models or immune-function tests; the TCGA correlation holds only in specific subtypes; the authors cite a previous study (Xu et al.) in which TET2 depletion reduced IFNγ-induced PD-L1 in other models, which leaves the direction of the TET2 effect context-dependent; extrapolation to lung is based on CCLE; the R² of the TCGA correlation is very low (≈ 0.39%). The authors present the Xu et al. TET2 study as dependence on cancer and tissue type, not as a contradiction: in breast the PD-L1 promoter is hypomethylated and TET2 loss does not change 5mC or 5hmC, whereas in Xu's models TET2 participates in IFN-γ activation via STAT1
- **Our interpretation:** It reinforces that promoter methylation is not the axis in every context and that TET2 can act without its enzymatic activity. Evidence limited to two breast lines. Our interpretation: the article provides evidence that TET2 can act as a transcriptional repressor through a protein scaffolding function, independent of its demethylating activity and distinct from its classic function on 5hmC.

## E-045 (Ref. 76)

Zhang, L.; Tian, S.; Zhao, M.; Yang, T.; Quan, S.; Yang, Q.; Song, L.; Yang, X. SUV39H1-DNMT3A-mediated epigenetic regulation of Tim-3 and galectin-9 in the cervical cancer. Cancer Cell Int 2020, 20, 325. https://doi.org/10.1186/s12935-020-01380-y

DOI: 10.1186/s12935-020-01380-y · PMID: 32699524

- **Design:** experimental in vitro and in vivo (xenograft) with descriptive human tissues
- **Context:** cervical cancer (SiHa, HeLa, C33A); xenografts in nude mice
- **Population / model:** 24 cancers, 24 peritumoral tissues and 16 normal cervices (western); methylation in 9 tumors and 9 normals; Oncomine and GEPIA; SiHa, HeLa and C33A lines
- **Cohort / independence:** own tissue cohort (Xi’an Jiaotong); Oncomine and GEPIA
- **Methods:** western, MS-PCR, ChIP-qPCR, siRNA and overexpression of SUV39H1 and DNMT3A, 5-aza-CdR, xenograft in nude mice, HPV E6 and E7 detection
- **Finding:** In cervical cancer SUV39H1 (H3K9me3) induces DNMT3A, which binds and methylates the HAVCR2 and LGALS9 promoters, reducing Tim-3 and galectin-9; the effect does not depend on E6 or E7.
- **Inference level:** Level 1 associative in tissue, level 2 functional in cell lines and level 3 only for growth and molecular markers in xenograft (without showing an immune effect)
- **Validation:** three lines; the nude xenograft cannot reflect the immune effect that is postulated
- **Limitations:** n = 9 per group for methylation; xenografts in nude mice (without T cells) cannot test the relationship with immunity; the abstract calls Tim-3 and galectin-9 costimulatory factors, although Tim-3 is a coinhibitory receptor; SUV39H1 is proposed as a therapeutic target with tumor-growth data and not immunity data; HAVCR2 is measured here in tumor cells and not in lymphocytes; xenograft only with overexpression (not silencing) and without stated n of mice; text/figure discordance in the H3K9me3 ChIP on DNMT3A (Fig. 6h,i); nonspecific pharmacological demethylation; deficiency of mature T cells in the nude model not discussed
- **Our interpretation:** It shows an epigenetic regulation of TIM-3 in the tumor cell, not in the lymphocyte. The conclusions on immunity are not supported by a nude model.

## E-046 (Ref. 58)

Liu, H.J.; Du, H.; Khabibullin, D.; Zarei, M.; Wei, K.; Freeman, G.J.; Kwiatkowski, D.J.; Henske, E.P. mTORC1 upregulates B7-H3/CD276 to inhibit antitumor T cells and drive tumor immune evasion. Nat Commun 2023, 14, 1214. https://doi.org/10.1038/s41467-023-36881-7

DOI: 10.1038/s41467-023-36881-7 · PMID: 36869048

- **Design:** experimental in vitro and in vivo with pan-cancer TCGA analysis
- **Context:** TSC2-deficient tumors (angiomyolipoma, murine models) and lung, breast and prostate lines; syngeneic mice
- **Population / model:** 11,060 TCGA tumors (34 types); 621-101, 105K and Tsc2 KO MEFs; A549, T47D and PC3; C57BL/6J mice (n = 8 per group in tumor-growth experiments)
- **Cohort / independence:** TCGA; own models
- **Methods:** mTORC1 ssGSEA and survival in TCGA; rapamycin and Torin 1; Cd276 promoter luciferase; YY2 siRNA and ChIP-qPCR; phosphorylation by S6K and ubiquitination by Smurf1; B7-H3 shRNA and CRISPR in vivo; CyTOF and CITE-seq
- **Finding:** mTORC1 upregulates B7-H3 through S6K phosphorylation of YY2, which stabilizes YY2 and favors its binding to the CD276 promoter; inhibiting B7-H3 restrains Tsc2-null tumors by an immune mechanism with an increase of cytolytic CD38+CD39+ CD4+ T cells.
- **Inference level:** Levels 1 (TCGA and tumor samples), 2 (perturbation and mechanism in cells), 3 (murine models) and level 1 in patients (exploratory) (CD276 and overall survival in TCGA, reused public data, no treated patients)
- **Validation:** three Tsc2-null models, three lines from other tumors for regulation and TCGA for the prognostic association
- **Limitations:** the in vivo experiments were done in murine TSC2 models; the effect of mTORC1 on the tumor immune response may be due to more than B7-H3 (not isolated); the TCGA correlation with survival is associative and the HR combined with mTORC1 did not reach significance; there is no direct proof of YY2 regulation in human tumors; the mTORC1 effect is not attributed to B7-H3 as the sole mediator; TCGA prognosis with reused data; YY2 tested in cells and not in patient tumors; no cohort treated with checkpoint inhibitors
- **Our interpretation:** This is regulation by oncogenic signaling and not epigenetic in the strict sense; it helps complete the B7-H3 map but outside the methylation axis. Preclinical evidence.

## E-047 (Ref. 50)

Zhu, C.; Sakuishi, K.; Xiao, S.; Sun, Z.; Zaghouani, S.; Gu, G.; Wang, C.; Tan, D.J.; Wu, C.; Rangachari, M.; Pertel, T.; Jin, H.T.; Ahmed, R.; Anderson, A.C.; Kuchroo, V.K. An IL-27/NFIL3 signalling axis drives Tim-3 and IL-10 expression and T-cell dysfunction. Nat Commun 2015, 6, 6072. https://doi.org/10.1038/ncomms7072

DOI: 10.1038/ncomms7072 · PMID: 25614966

- **Design:** experimental in mouse (primary T cells, knockout mice, tumor models)
- **Context:** mouse CD4+ and CD8+ T cells; B16F10 and LLC tumors; chronic LCMV infection; intestinal inflammation
- **Population / model:** C57BL/6, NFIL3−/−, STAT1−/−, STAT3 cKO, IL-27R (WSX-1)−/− mice and Rag1−/− recipients
- **Cohort / independence:** own murine models; authors in common with E-039 and E-040 (Kuchroo VK)
- **Methods:** real-time PCR and cytometry in T cells with IL-27 and IL-12; gain and loss of function of NFIL3 and T-bet; ChIP-qPCR of H3Ac and H3K4me3 and NFIL3 ChIP-seq at the Tim-3 locus; transfer to Rag1−/−; tumor growth and CD8 depletion
- **Finding:** IL-27 induces NFIL3, which together with T-bet favors chromatin opening of the Tim-3 locus and expression of Tim-3 and IL-10; in IL-27R−/− mice tumors grow less, NFIL3 falls in TIL and Tim-3+PD-1+ CD8 TIL are fewer (fewer, not absent).
- **Inference level:** Levels 2 (perturbations in T cells and chromatin analysis of the locus) and 3 (murine models with perturbed IL-27R or NFIL3); no levels 1 or 4
- **Validation:** two murine tumor models (B16F10 and LLC) and LCMV; no human data in this text
- **Limitations:** mouse only; the NFIL3 dependence is lower in CD8+ TIL (the authors attribute this to redundancy of other factors); chromatin remodeling is shown by ChIP at the locus, without a full genomic map; LCMV and colitis are not tumor models; no human cohort
- **Our interpretation:** A mechanistic complement to E-040 with chromatin (H3Ac and H3K4me3) of the Tim-3 locus in mouse T cells. A published Corrigendum corrects a sentence of the Discussion (lack of IL-27 signaling, not endogenous signaling, reduces tumor burden); the corrected sense agrees with the extracted finding.

## E-048 (Ref. 13)

Zhou, L.; Ruan, M.; Wu, J.; Wu, Q.; Xiao, Y.; Yu, C.W.; Zhang, Q. The absence of B7-H4 inhibits PD-L1 expression by driving a methylation of PD-L1 promoter in breast cancer cells. Breast Cancer Res 2026, 28, 106. https://doi.org/10.1186/s13058-026-02289-6

DOI: 10.1186/s13058-026-02289-6 · PMID: 42021341

- **Design:** experimental in lines with analysis of public databases (TCGA and scRNA-seq)
- **Context:** breast cancer (SKBR3 HER2-enriched, MCF7 luminal A and MDA-MB-231 basal)
- **Population / model:** three lines with B7-H4 knockout or overexpression; TCGA breast cohort; two scRNA-seq sets; samples with coexpression in tissue (4.3–18.8% of cells)
- **Cohort / independence:** own lines; public TCGA and scRNA-seq
- **Methods:** methylation sequencing and qMSP of CD274 CpGs (cg19724470 and cg15837913); qPCR, cytometry and western; 5-azacytidine; IFNγ; coculture with PBMC T cells
- **Finding:** B7-H4 favors PD-L1 transcription by decreasing DNMT1-mediated methylation of two promoter CpGs; B7-H4 is necessary for IFNγ induction of PD-L1.
- **Inference level:** Level 2 experimental and level 1 observational (TCGA), without promoter-specific epigenetic editing, in vivo validation or clinical evidence of response to ICB
- **Validation:** three lines; TCGA for correlations
- **Limitations:** three lines, no in vivo model; 5-azacytidine acts globally on DNMT1 and does not isolate the CD274 promoter; there was stratification by molecular subtype (association with DFI only in Luminal A, mechanism of that dependence unclear); the study acknowledges that animal models and organoids and single-cell analyses with protein are lacking; side effects and lack of specificity of epigenetic therapy are discussed without own data; the positive B7-H4/PD-L1 relationship contrasts with the reference of minimal coexpression in other work; without promoter-specific epigenetic editing, without in vivo validation and without clinical evidence of response to ICB; the authors discuss the contrast with previous mutually exclusive expression studies, attributing it to molecular heterogeneity and detection methods (pp. 12–14)
- **Our interpretation:** Another case in which CD274 promoter methylation is associated with expression, but with global perturbations and three lines. Useful together with E-032 to discuss correlation versus causality.

## E-049 (Ref. 37)

Sun, X.; Gao, Y.; Li, J.; Ma, Y.; Li, H.; Wang, Z.; Lv, L.; Xu, Y. Butyrate enhances tumor immune evasion by increasing PD-L1 abundance. Int J Biol Sci 2026, 22, 6752-6766. https://doi.org/10.7150/ijbs.131184

DOI: 10.7150/ijbs.131184 · PMID: 42524384

- **Design:** experimental in vitro and in vivo
- **Context:** several tumors (786-O renal, H1299 lung, MDA-MB-231 breast, HCT116 and CT26 colon); murine colorectal cancer models
- **Population / model:** human and murine lines; BALB/c mice with subcutaneous CT26; AOM-DSS model with high-fiber diet (inulin)
- **Cohort / independence:** own models
- **Methods:** RNA-seq with butyrate; T-cell coculture; actinomycin D; GPCR inhibitors and siRNA; acetate as control; H3Ac and H3K4me3 ChIP; TGM2 inhibitors (ZM39923, LDN-27219, iodoacetamide); anti-PD-L1 with butyrate or high-fiber diet
- **Finding:** Butyrate raises PD-L1 by transcriptional activation through HDAC inhibition (more H3Ac) and through TGM2 (more H3K4me3), and potentiates anti-PD-L1 in colorectal cancer models.
- **Inference level:** Level 2 by cellular perturbation (coculture, CD274 CRISPR, inhibitors, ChIP); level 3 by CT26 and AOM-DSS (n = 6 per group); level 1 strictly associative by TGM2–CD274 correlations in TCGA (Fig. S3, public data from other tumor types, not independent colorectal validation); no level 4 or treated patients
- **Validation:** several lines and two murine colorectal models; no human cohort
- **Limitations:** the authors acknowledge the dual role (raising PD-L1 may favor evasion without ICI), the need for more preclinical systems and clinical samples, and that the origin of the histone modification substrate (serotonylation) and the mechanism of TGM2 induction are unresolved; butyrate affects many genes besides CD274; TGM2 inhibition is partial; the high-fiber diet is assumed to produce butyrate without measuring it in the text examined; butyrate not measured after the diet; monotherapies do not improve or worsen (diet alone increased tumors); no knockout of the GPR receptors; serotonylation not demonstrated; low baseline PD-L1 is a hypothesis; no exact p values
- **Our interpretation:** A clear example that an epigenetic modulator can increase a checkpoint and at the same time potentiate ICI. Preclinical data. Institutional and public funding, no competing interests (p. 6765).

## E-050 (Ref. 70)

Zhao, S.; Wang, Y.; Yang, N.; Mu, M.; Wu, Z.; Li, H.; Tang, X.; Zhong, K.; Zhang, Z.; Huang, C.; Cao, T.; Zheng, M.; Wang, G.; Nie, C.; Yang, H.; Guo, G.; Zhou, L.; Zheng, X.; Tong, A. Genome-scale CRISPR-Cas9 screen reveals novel regulators of B7-H3 in tumor cells. J Immunother Cancer 2022, 10, e004875. https://doi.org/10.1136/jitc-2022-004875

DOI: 10.1136/jitc-2022-004875 · PMID: 35768165

- **Design:** genome-wide CRISPR loss-of-function screen with in vitro and in vivo validations
- **Context:** ovarian cancer (SK-OV-3) and HeLa; NOD-SCID mice
- **Population / model:** SK-OV-3 with a screen of 19,060 mapped genes; SP20H-KO in SK-OV-3 and HeLa; NOD-SCID mice with xenografts; anti-B7-H3-DM1 conjugate
- **Cohort / independence:** own models
- **Methods:** CRISPR screen with B7-H3 sorting; RNA-seq at 3 and 7 days; SP20H and F118A knockouts; SB203580 (p38) and eIF4E analysis; xenografts and antibody–drug conjugate
- **Finding:** SP20H (SUPT20H) negatively regulates B7-H3 and positively regulates eIF4E; loss of SP20H or TNF-α activates p38-eIF4E and raises B7-H3, and SP20H-KO tumors respond better to the anti-B7-H3 conjugate.
- **Inference level:** Levels 2 and 3 (in vitro perturbation and animal models); no level 4; translational p38-eIF4E regulation, marginal relevance
- **Validation:** two lines and an immunodeficient mouse model
- **Limitations:** the regulation described is translational by eIF4E, so it is neither epigenetic nor transcriptional regulation in the strict sense of the review's topic (marginal relevance; the authors speak of transcription initiation in the abstract, although the central mechanism is p38-eIF4E); NOD-SCID lacks adaptive immunity, which prevents testing the immune effect; there are no specific SP20H inhibitors; a single tumor type for the screen; the 4T1 model in BALB/c showed infiltrate changes without proving B7-H3 dependence; the KO also raised mRNA, without showing promoter binding or epigenetic regulation; MAPK GSEA above the FDR threshold
- **Our interpretation:** A study of posttranscriptional regulation and signaling of B7-H3; it is kept in this table as a contrast, with marginal relevance to the epigenetic thesis.

## E-051 (Ref. 59)

Zhu, Z.; Ding, R.; Yu, W.; Liu, Y.; Zhou, Z.; Liu, C.Y. YAP/TEAD4/SP1-induced VISTA expression as a tumor cell-intrinsic mechanism of immunosuppression in colorectal cancer. Cell Death Differ 2025, 32, 911-925. https://doi.org/10.1038/s41418-025-01446-2

DOI: 10.1038/s41418-025-01446-2 · PMID: 39875519

- **Design:** experimental in vitro and in vivo with TCGA and tissue analysis
- **Context:** colorectal cancer (HCT116, SW480, RKO, HT29)
- **Population / model:** colorectal lines; xenografts in nude mice (n = 6); colon TCGA and CCLE (76 lines); clinical samples
- **Cohort / independence:** own lines; TCGA and CCLE
- **Methods:** RNA-seq with silencing of SP1, YAP, TAZ and TEAD; ChIP-seq (ENCODE) and ChIP-qPCR; coimmunoprecipitation and PLA; SP1 phosphorylation mutants; mithramycin A and verteporfin; IHC with PNGase F deglycosylation; Kaplan-Meier
- **Finding:** SP1 interacts with TEAD4 and reinforces YAP/TEAD activity; this complex directly activates VISTA transcription in colorectal cancer cells, with a correlation with poor prognosis.
- **Inference level:** Levels 1 (TCGA and tissues), 2 (perturbations and coculture), limited 3 (xenograft without immunity or VISTA in vivo) and level 1 in patients (exploratory) (YAP/SP1 and VISTA coexpression with OS/DFS in the own cohort; does not predict ICI benefit)
- **Validation:** four lines and public databases; no in vivo immune model in the text examined
- **Limitations:** it is inferred that VISTA suppresses CD8+ cells from assays with tumor cells and the corresponding section was not examined; the nude-mouse xenograft cannot evaluate immunity; TCGA correlations are associative; mithramycin and verteporfin have multiple effects; formal synergy only in vitro; nude xenograft without immunity or VISTA measured; survival of the own cohort without HR; the CD8+ inference is supported by in vitro coculture
- **Our interpretation:** Transcriptional regulation of VISTA by an oncogenic complex (not epigenetic in the strict sense).

## E-052 (Ref. 60)

Rosenbaum, S.R.; Knecht, M.; Mollaee, M.; Zhong, Z.; Erkes, D.A.; McCue, P.A.; Chervoneva, I.; Berger, A.C.; Lo, J.A.; Fisher, D.E.; Gershenwald, J.E.; Davies, M.A.; Purwin, T.J.; Aplin, A.E. FOXD3 Regulates VISTA Expression in Melanoma. Cell Rep 2020, 30, 510-524.e6. https://doi.org/10.1016/j.celrep.2019.12.036

DOI: 10.1016/j.celrep.2019.12.036 · PMID: 31940493

- **Design:** TCGA and patient-sample analysis plus in vitro and in vivo experiments
- **Context:** melanoma (BRAF-mutant); immunocompetent C57BL/6 and NSG mice
- **Population / model:** TCGA nonrecurrent stage III cutaneous melanoma (n = 186); 13 patient samples (IHC) and a tissue array of stages III and IV; human and murine lines (D4M UV2, YUMM1.7); A375 with inducible FOXD3
- **Cohort / independence:** TCGA and own samples
- **Methods:** survival and the TIDE model; VISTA cytometry and IHC; overexpression in murine cells; reanalysis of A375 microarray with FOXD3 and ChIP-seq; FOXD3 mutants (N187A/H191A, F378E, S46A); ChIP-qPCR; PLX4720, PD0325901 and BRAF siRNA
- **Finding:** VISTA is expressed in melanoma cells and its transcription is repressed by FOXD3, which binds VSIR intron 1; BRAF inhibition raises FOXD3 and lowers VISTA.
- **Inference level:** Levels 1 (TCGA and tumor samples), 2 (perturbations in lines, FOXD3, ChIP, BRAF/MEK), 3 (murine models) and level 1 in patients (exploratory) (VISTA–CTL interaction with survival in TCGA, reused public data, without independent validation or prediction of response)
- **Validation:** two murine lines, several human ones and one patient sample for BRAF inhibition
- **Limitations:** patient samples are few (13 in IHC); array IHC showed low expression in tumor (0–5.9%); the effect of tumor VISTA on the immune system is indirect and T-cell death is not proven; regulation by FOXD3 was shown with inducible overexpression in A375; the FOXD3 ChIP-seq was reanalyzed from previous data; the interpretation that BRAF inhibition reduces tumor VISTA is an extrapolation from lines and one sample; TCGA with reused public data; anti-VISTA with heterogeneous response without significance; BRAF/MEK validation in a single ex vivo sample with combination; no VISTA as predictor or patients with ICI
- **Our interpretation:** Transcriptional regulation of VISTA by a lineage factor and by the BRAF pathway; preclinical data with few clinical samples.

## E-053 (Ref. 63)

Nygren, M.K.; Tekle, C.; Ingebrigtsen, V.A.; Mäkelä, R.; Krohn, M.; Aure, M.R.; Nunes-Xavier, C.E.; Perälä, M.; Tramm, T.; Alsner, J.; Overgaard, J.; Nesland, J.M.; Borgen, E.; Børresen-Dale, A.L.; Fodstad, Ø.; Sahlberg, K.K.; Leivonen, S.K. Identifying microRNAs regulating B7-H3 in breast cancer: the clinical impact of microRNA-29c. Br J Cancer 2014, 110, 2072-80. https://doi.org/10.1038/bjc.2014.113

DOI: 10.1038/bjc.2014.113 · PMID: 24577056

- **Design:** functional screen with a microRNA library, in vitro validations and analysis of two patient cohorts
- **Context:** breast cancer (KPL-4, JIMT-1); cohorts DBCG82bc (n = 142) and MicMa (n = 81, stages I–II)
- **Population / model:** two lines; library of 810 microRNA mimics; 142 and 81 patients
- **Cohort / independence:** DBCG82bc and MicMa cohorts (own or from associated groups)
- **Methods:** protein-lysate microarray for B7-H3; western; 3'UTR luciferase reporters; Cox with optimized cutoffs; Spearman correlation
- **Finding:** About 50 microRNAs lowered B7-H3 protein and 13 bind directly to its 3'UTR; high miR-29c expression was associated with lower risk of breast cancer death in two cohorts.
- **Inference level:** Levels 1 (associations in tumors), 2 (mimics and 3'UTR reporter) and prognosis of breast cancer death, replicated within the same collaboration (not predictive of ICI response); no level 3
- **Validation:** the prognostic effect was replicated in a second cohort; direct regulation was tested with a reporter
- **Limitations:** the screen was done in two lines; only 10 of 20 microRNAs were expressed in tumors and analyzed; miR-29c may act through many targets (the authors mention it and associate low miR-29c with TP53 mutation); the correlation with B7-H3 was modest; the regulation is posttranscriptional and not epigenetic in the strict sense; miR-29c selected after the survival screen (optimized prognostic cutoff in DBCG82bc); validation within the same collaboration of authors (not replication by an independent group); n of the B7-H3 correlation not reported; lower miR-29c associated with TP53, high HER2, ER loss, higher grade and basal subtype
- **Our interpretation:** Posttranscriptional regulation, useful for contrast. The prognostic value of miR-29c is not attributed with data to B7-H3.

## E-054 (Ref. 33)

Zhu, H.; Bengsch, F.; Svoronos, N.; Rutkowski, M.R.; Bitler, B.G.; Allegrezza, M.J.; Yokoyama, Y.; Kossenkov, A.V.; Bradner, J.E.; Conejo-Garcia, J.R.; Zhang, R. BET Bromodomain Inhibition Promotes Anti-tumor Immunity by Suppressing PD-L1 Expression. Cell Rep 2016, 16, 2829-2837. https://doi.org/10.1016/j.celrep.2016.08.032

DOI: 10.1016/j.celrep.2016.08.032 · PMID: 27626654

- **Design:** experimental in vitro and in vivo with reanalysis of a public database
- **Context:** epithelial ovarian cancer (PEO1, OVCAR3 and other lines); syngeneic ID8-Defb29/Vegf-a model in C57BL/6
- **Population / model:** panel of ovarian lines; 24 inhibitors of epigenetic regulators; 53 microdissected high-grade serous carcinomas (published database); C57BL/6 mice
- **Cohort / independence:** own lines and mice; database of Mok et al. (2009)
- **Methods:** screen of 24 inhibitors with PD-L1 cytometry; JQ1 with and without IFNγ; BRD4 shRNA and rescue; QuantSeq (GSE81698); ChIP of BRD4, H3Ac and RNA polymerase II at the CD274 promoter; JQ1 50 mg/kg twice weekly in vivo; CD8 depletion; CD274 overexpression in the tumor
- **Finding:** BET inhibitors (JQ1, bromosporin, PFI-1) were the best PD-L1 suppressors; CD274 is a direct BRD4 target and JQ1 reduces PD-L1 in the tumor and in myeloid cells, with an antitumor effect dependent on CD8+ T cells.
- **Inference level:** Level 2 by perturbation in lines (drugs, shRNA, rescue, ChIP); level 3 by syngeneic ovarian models (ID8, UPK10; n = 4–5 per group); level 1 by the correlation in 53 tissue samples (Mok 2009, not an independent cohort); no level 4
- **Validation:** several ovarian lines, one murine model and a public human database for the correlation
- **Limitations:** the authors acknowledge that other gene changes could contribute to the antitumor effect; the effect in mouse is attributed to PD-L1 by the CD274 rescue, but JQ1 is pleiotropic; the public cohort is only serous ovarian; result of a syngeneic ovarian model; BET affects other genes besides CD274 and it is not shown that JQ1 acts only through PD-L1; no proof of synergy with PD-1 blockade; pooled samples for FACS (no individual variation); no exact ChIP amplicon region; preclinical
- **Our interpretation:** An example of an epigenetic inhibitor that lowers the checkpoint; it contrasts with other agents in this table that raise it (E-044, E-049).

## E-055 (Ref. 78)

Yamada, Y.; Venkadakrishnan, V.B.; Mizuno, K.; Bakht, M.; Ku, S.Y.; Garcia, M.M.; Beltran, H. Targeting DNA methylation and B7-H3 in RB1-deficient and neuroendocrine prostate cancer. Sci Transl Med 2023, 15, eadf6732. https://doi.org/10.1126/scitranslmed.adf6732

DOI: 10.1126/scitranslmed.adf6732 · PMID: 37967200

- **Design:** experimental in vitro and in vivo with reanalysis of expression cohorts
- **Context:** prostate cancer (adenocarcinoma, CRPC, NEPC); patient-derived models
- **Population / model:** previous cohort with benign tissue (n = 29), untreated adenocarcinoma (n = 75), CRPC (n = 73) and NEPC (n = 36); patient organoids and xenografts; LNCaP, 22Rv1, PC3 and DU145 lines
- **Cohort / independence:** previous cohort of the same group (Beltran) for DNMT expression; own models
- **Methods:** CRISPR knockout of DNMT1 and DNMT3A in the NEPC organoid WCM154; decitabine in vitro and in vivo; integrated RRBS and RNA-seq; B7-H3 promoter methyl-PCR; cytometry; DS-7300a conjugate alone and with decitabine
- **Finding:** DNMTs are elevated in NEPC and their deletion reduces the tumor; decitabine and deletion of DNMT1 or DNMT3A hypomethylate the B7-H3 promoter and increase its expression, which sensitizes B7-H3-low models to the anti-B7-H3 conjugate.
- **Inference level:** Level 1 associative in the human cohorts, level 2 functional in organoids and cells and level 3 preclinical in xenografts (NSG); RB1 loss and NEPC as sensitivity contexts, without validation as predictors of checkpoint inhibitors
- **Validation:** several patient-derived models and CRISPR knockouts in one organoid
- **Limitations:** the authors indicate that methylation has global effects and that DNMT knockout could affect transcription factors that regulate B7-H3; the study treats B7-H3 as a conjugate target and not as an immune checkpoint; adaptive immunity is not analyzed in the text examined; xenografts in immunodeficient NSG mice (no adaptive immunity); no direct statistical test between NEPC and CRPC organoids; the methylation–expression correlation of B7-H3 in humans is weak and not significant; the B7-H3 increase is exploited to direct a conjugate, not as an immune effect; file is an author-manuscript version
- **Our interpretation:** A case in which hypomethylation increases a surface antigen that is a conjugate target, not an immune effect. Useful to show that raising a checkpoint has a different meaning depending on the treatment. Conflict of interest: Daiichi Sankyo provided DS-7300a and funding; Beltran has professional relationships with the company (p. 1).

## E-056 (Ref. 36)

Leuzzi, G.; Vasciaveo, A.; Taglialatela, A.; Chen, X.; Firestone, T.M.; Hickman, A.R.; Mao, W.; Thakar, T.; Vaitsiankova, A.; Huang, J.W.; Cuella-Martin, R.; Hayward, S.B.; Kesner, J.S.; Ghasemzadeh, A.; Nambiar, T.S.; Ho, P.; Rialdi, A.; Hebrard, M.; Li, Y.; Gao, J.; Gopinath, S.; Adeleke, O.A.; Venters, B.J.; Drake, C.G.; Baer, R.; Izar, B.; Guccione, E.; Keogh, M.C.; Guerois, R.; Sun, L.; Lu, C.; Califano, A.; Ciccia, A. SMARCAL1 is a dual regulator of innate immune signaling and PD-L1 expression that promotes tumor immune evasion. Cell 2024, 187, 861-881.e32. https://doi.org/10.1016/j.cell.2024.01.008

DOI: 10.1016/j.cell.2024.01.008 · PMID: 38301646

- **Design:** CRISPR screen with cytometry readout and in vitro and in vivo validations, with TCGA analysis
- **Context:** triple-negative breast cancer (MDA-MB-436); murine melanoma B16/F10 for antitumor immunity
- **Population / model:** MDA-MB-436 with a 609-gene library and a 142-transcription-factor library; RPE1 and U2OS; B16/F10, MC38 and Renca; C57BL/6 mice; TCGA data
- **Cohort / independence:** own lines and mice; TCGA
- **Methods:** FACS screen of PD-L1 and nuclear IRF3; SMARCAL1 knockout and siRNA; ATAC-seq with ChromVAR and TOBIAS; second screen of 142 transcription factors in control and SMARCAL1-KO cells; cGAS and STING assays; Smarcal1-KO B16/F10 tumors; survival and immune signatures in TCGA
- **Finding:** SMARCAL1 favors immune evasion in two ways: it limits DNA damage and with it cGAS-STING signaling, and it cooperates with JUN to keep a CD274 regulatory element accessible; its loss lowers PD-L1.
- **Inference level:** Level 1 by association in TCGA (reused, not independent); level 2 by perturbation in human cells; level 3 in mouse (B16/F10, innate immunity; the effect on PD-L1 is not reproduced in murine cells); level 1 in patients by association with PFS and with response to anti-PD-1 in two published sets (Hugo and Riaz), without prospective validation in this study and without cohort sizes
- **Validation:** one main line plus RPE1 and U2OS for PD-L1; the effect on PD-L1 was not reproduced in three murine lines
- **Limitations:** the authors acknowledge that PD-L1 depends on the cell cycle and that the screen factors could act indirectly; PD-L1 regulation by SMARCAL1 does not operate in mouse cells, so the mouse experiments do not fully model its human effect; the immunodeficiency of patients with SMARCAL1 mutations (Schimke dysplasia) calls for studying the effect on lymphocytes; no study in immune cells; cooperation supported only for JUN; TCGA by quartiles without a clinical cutoff; immunotherapy cohorts without sizes given; exploratory clinical analyses; the authors declare ties to EpiCypher and DarwinHealth, consulting and Columbia University funding
- **Our interpretation:** It shows PD-L1 regulation by chromatin accessibility dependent on a remodeler and on AP-1; the species limitation is central: the effect on PD-L1 is not reproduced in mouse.

## E-057 (Ref. 45)

Weiss, S.A.; Huang, A.Y.; Fung, M.E.; Martinez, D.; Chen, A.C.Y.; LaSalle, T.J.; Miller, B.C.; Scharer, C.D.; Hegde, M.; Nguyen, T.H.; Rowe, J.H.; Osborn, J.F.; Patterson, D.G.; Sifnugel, N.; Mei-An Nolan, C.; Davidson, R.A.; Schwartz, M.A.; Bally, A.P.R.; Neeld, D.K.; LaFleur, M.W.; Boss, J.M.; Doench, J.G.; Nicholas Haining, W.; Sharpe, A.H.; Sen, D.R. Epigenetic tuning of PD-1 expression improves exhausted T cell function and viral control. Nat Immunol 2024, 25, 1871-1883. https://doi.org/10.1038/s41590-024-01961-3

DOI: 10.1038/s41590-024-01961-3 · PMID: 39289557

- **Design:** experimental in mouse (enhancer-deletion model) with scRNA-seq
- **Context:** chronic (clone 13) and acute (Armstrong) LCMV infection; P14 CD8+ T cells
- **Population / model:** mice with a 1.2-kb deletion about 23 kb upstream of Pdcd1 (EnhDel), WT and PD-1 KO controls; 27,632 cells in scRNA-seq
- **Cohort / independence:** own murine model
- **Methods:** CRISPR-Cas9 deletion; cotransfer of P14 cells in chronic and acute infection; cytometry; BrdU and annexin V; scRNA-seq with pseudobulk profiles; weight and survival follow-up
- **Finding:** Enhancer deletion reduces PD-1 only in CD8+ T cells in chronic infection, gives an intermediate PD-1 level with more expansion, proliferation and survival, and improves viral control without the mortality associated with complete PD-1 knockout.
- **Inference level:** Level 3 only (enhancer deletion evaluated in vivo in mouse); no levels 1, 2 or 4; limit to chronic viral infection in mouse, without extrapolating antitumor benefit
- **Validation:** one chronic and one acute viral model, several cotransfer experiments
- **Limitations:** mouse and viral model (LCMV), not tumor; the deleted enhancer is one of several Pdcd1 elements; the effect on antitumor immunity is not measured in the text examined; the Discussion was not examined; in vivo outcome = viral control and damage, without antitumor efficacy; 1.2-kb enhancer at ~23 kb upstream (not all elements of the locus); “between WT and PD-1 KO” on a single PCA axis only; PDF = author manuscript
- **Our interpretation:** A key piece for the narrative: modulating an enhancer achieves an intermediate PD-1 level with better function than total absence. Evidence from chronic viral infection in mouse.

## E-058 (Ref. 64)

Xu, H.; Cheung, I.Y.; Guo, H.F.; Cheung, N.K. MicroRNA miR-29 modulates expression of immunoinhibitory molecule B7-H3: potential implications for immune based therapy of human solid tumors. Cancer Res 2009, 69, 6275-81. https://doi.org/10.1158/0008-5472.can-08-4517

DOI: 10.1158/0008-5472.can-08-4517 · PMID: 19584290

- **Design:** experimental in vitro with analysis of human tissues
- **Context:** pediatric and adult solid tumors (neuroblastoma, sarcomas, brain tumors, hepatoblastoma, Wilms tumor) and normal tissues
- **Population / model:** 18 normal tissues; 15 brain tumors, 5 hepatoblastomas, 41 neuroblastomas, 11 sarcomas and 5 Wilms tumors; tumor lines; HeLa, NB1691 and LAN1
- **Cohort / independence:** samples and lines of the group itself
- **Methods:** affinity antigen purification, qRT-PCR of B7-H3 and miR-29a/b/c, western and immunohistochemistry, luciferase with the B7-H3 3'UTR, miR-29a overexpression and inhibition
- **Finding:** B7-H3 mRNA is ubiquitous but the protein predominates in tumors and miR-29 is low in tumors; miR-29a binds the B7-H3 3'UTR and its overexpression reduces the protein.
- **Inference level:** Levels 1 (tissue expression) and 2 (miR-29a and reporter in lines); no levels 3 or 4
- **Validation:** reporters and lines; LAN1 results are not shown
- **Limitations:** no in vivo model or immune function; the regulation is posttranscriptional and not epigenetic in the strict sense; several controls are cited as data not shown (L1-CAM, LAN1, B7-H3 mRNA after miR-29a); antibody 8H9 and the commercial MAB1027 have different sensitivity, which conditions the protein reading; comparison against the average of unpaired normals; luciferase in HeLa and protein in NB1691; effect in LAN-1 and L1-CAM stability not shown
- **Our interpretation:** A foundational study of the miR-29/B7-H3 axis; posttranscriptional regulation, useful as contrast.

## E-059 (Ref. 14)

Barış Moğul, C.; Duran, M.B.; Caner, V.; Türk, N.Ş.; Tuncay, Ö.L. The PD-L1 Promoter Methylation Predicts Gene And Protein Expression Levels in Urothelial Carcinoma. Gene 2025, 959, 149503. https://doi.org/10.1016/j.gene.2025.149503

DOI: 10.1016/j.gene.2025.149503 · PMID: 40228759

- **Design:** cross-sectional case–control study, with samples collected before treatment
- **Context:** urothelial carcinoma of the bladder; Turkey (Pamukkale, 2023–2024)
- **Population / model:** 43 urothelial carcinomas and 41 nonmalignant bladder tissues (FFPE) with urine from both groups; mean age 68.8 versus 54.3 years; 93% versus 70.7% male
- **Cohort / independence:** own single-center cohort; no declared relationship with E-035
- **Methods:** MS-HRM (methylation-sensitive high-resolution melting) of cg19724470 and cg15837913 after bisulfite; CD274 RT-qPCR with GAPDH (ΔΔCt) in tissue and urine; urinary PD-L1 ELISA; Mann-Whitney, chi-square, Spearman
- **Finding:** Tumors had more methylation than controls at both CpGs, and unmethylated cases showed more tissue and urinary mRNA and more urinary PD-L1 protein.
- **Inference level:** Level 1 associative: 43 patients and 41 benign controls, without independent validation, causal evidence, prognostic outcomes or response to ICB
- **Validation:** one single-center cohort; no independent cohort
- **Limitations:** the authors indicate only two CpGs, no prognosis or outcomes, a small cohort and no relation with tumor characteristics; in addition, the control group has more women and is younger than the cases (age 54 versus 69, P < 0.001; sex P = 0.008), without adjustment; the methylated and unmethylated categories come from MS-HRM without continuous quantification; mixture of tumor tissue and stroma; the results table with number of cases per cell is hard to read in the printout; the urinary diagnostic potential is proposed without calculating own sensitivity, specificity or AUC (p. 8); the text and abstract contain figures that do not match the tables (median ratios of Table 3; tissue mRNA p in Table 5; 29.5% versus 39.5%): use the tables
- **Our interpretation:** A consistent correlation between hypomethylation and higher PD-L1 mRNA and protein in urothelial cancer; the causal reading remains open because of the design and the imbalance between groups. Urinary measurement has no equivalent in this table.

## E-060 (Ref. 27)

Ricci, C.; Morandi, L.; Righi, A.; Gibertoni, D.; Maletta, F.; Ambrosi, F.; Agostinelli, C.; Uccella, S.; Asioli, S.; Sessa, F.; Pellilli, M.; Maragliano, R.; La Rosa, S.; Papotti, M.G.; Asioli, S. PD-1 (PDCD1) promoter methylation in Merkel cell carcinoma: prognostic relevance and relationship with clinico-pathological parameters. Mod Pathol 2019, 32, 1359-1372. https://doi.org/10.1038/s41379-019-0261-5

DOI: 10.1038/s41379-019-0261-5 · PMID: 30976104

- **Design:** retrospective multicenter cohort study, 1990–2015 with follow-up to 2017
- **Context:** Merkel cell carcinoma; three Italian university hospitals
- **Population / model:** 69 patients (Bologna 31, Turin 31, Insubria 7); median age 77 years; 55% male; 51% deceased at the end of follow-up
- **Cohort / independence:** own multicenter cohort
- **Methods:** next-generation bisulfite sequencing (Illumina MiSeq) of PDCD1 and CD274 in FFPE; mPDCD1 dichotomized by tertiles (high > 0.32); PD-L1 IHC in tumor and immune cells (5% cutoff); Kaplan-Meier, permutation test, Cox and Royston-Parmar models
- **Finding:** High mPDCD1 was associated with higher mortality (HR 2.111, p = 0.042, adjusted) and with older age, absence of immune cells and absence of PD-L1; CD274 methylation was close to zero in all cases.
- **Inference level:** Level 1 associative, prognostic, with an adjusted model, without independent validation or predictive evidence of response to ICB
- **Validation:** a single cohort; no external validation; the authors say validation in larger series is needed
- **Limitations:** the authors point out a small sample, clinical and not pathological stage in most and few stage IV cases; methylation dichotomized with a tertile cutoff from the same cohort (unvalidated cutoff); the number of events limits adjustment; methylation measured in whole tumor, without separating tumor and immune cells; internal inconsistency: the abstract gives p = 0.008 for stage III–IV and the table and text give p = 0.018, and in Results p = 0.068 and p = 0.023 are written together in the same sentence on polyomavirus; risk of overfitting from variable selection and few events; threshold defined in the cohort itself and described as tertiles although the 42/27 distribution is not; staging mostly clinical (pathological in 28/69; 2 in stage IV); infiltrate only dichotomous; methylation in whole tissue (the authors propose reading it as an estimator of the PD-1/PD-L1 axis, not demonstrated); article errata (abstract p, p = 0.023 in the polyomavirus sentence)
- **Our interpretation:** High PDCD1 methylation is associated with less immune infiltrate and worse prognosis; it may reflect the cell composition of the tissue, which the study does not resolve (the authors prefer to read it as an estimator of the global PD-1/PD-L1 axis, which is unproven). Not extrapolated to other tumors.

## E-061 (Ref. 25)

Goltz, D.; Gevensleben, H.; Vogt, T.J.; Dietrich, J.; Golletz, C.; Bootz, F.; Kristiansen, G.; Landsberg, J.; Dietrich, D. CTLA4 methylation predicts response to anti-PD-1 and anti-CTLA-4 immunotherapy in melanoma patients. JCI Insight 2018, 3, e96793. https://doi.org/10.1172/jci.insight.96793

DOI: 10.1172/jci.insight.96793 · PMID: 29997292

- **Design:** retrospective observational
- **Context:** melanoma; TCGA-SKCM without ICB and Bonn cohort treated with ICB
- **Population / model:** TCGA n = 470 (mRNA n = 468); ICB cohort n = 50 metastatic (2014–2017), pretreatment samples
- **Cohort / independence:** Bonn-DD (same group; DD declares patents on checkpoint methylation); Fietz 2021 (E-016) declares its validation cohort (n = 30) independent of that of Goltz 2018: two clinical cohorts independent according to the authors, but from the same group (not validations by independent groups)
- **Methods:** 450K (cg08460026, cg05074138) in TCGA; qMSP in FFPE in the ICB cohort; Spearman, Cox, Kaplan-Meier with optimized cutoffs and continuous analysis
- **Finding:** CTLA4 methylation correlates inversely with its mRNA and, in ICB-treated patients, low methylation is associated with response and longer overall survival.
- **Inference level:** associative (level 1)
- **Validation:** no independent validation cohort with ICB
- **Limitations:** The authors point out: heterogeneous regimens; whole tissue, without identifying the cell that expresses CTLA-4. In addition: n = 50 (6 responses), optimized cutoff, univariate survival analysis (p. 4: univariate Cox on log2 mCTLA4; the dichotomized analysis is not adjusted for covariates either; there is no multivariable model for age, stage, tumor burden or regimen).
- **Our interpretation:** An association in a single small cohort; it does not separate predictive from prognostic effect or the cell of origin.

## E-062 (Ref. 35)

Liu, J.; Wang, X.; He, D.; Maasoumyhaghighi, H.; Nouri, M.; Wu, M.; Peng, J.; Rao, X.; Wang, R.; Wu, S.; Wang, J.; Brooks, N.; Pegg, N.; Frese, K.; Li, Z.; Liu, X. Therapeutic targeting of the p300/CBP bromodomain enhances the efficacy of immune checkpoint blockade therapy. Oncogene 2025, 44, 2386-2395. https://doi.org/10.1038/s41388-025-03417-w

DOI: 10.1038/s41388-025-03417-w · PMID: 40259025

- **Design:** experimental in vitro and in vivo (mouse)
- **Context:** prostate cancer (DU145, PC-3, TRAMP-C2) and melanoma (A375, SK-MEL-28, B16-F10)
- **Population / model:** human and murine lines; syngeneic xenografts in C57BL/6J mice; RNA-seq in DU145 (GSE291279)
- **Cohort / independence:** not applicable (Kentucky team; overlap with their previous work on p300 and PD-L1 was not checked)
- **Methods:** CCS1477, double deletion of p300 and CBP (CRISPR), H3K27ac and p300 ChIP-qPCR at the CD274 enhancer, cytometry, RNA-seq, ELISA, treatment with anti-PD-L1 or anti-CTLA4
- **Finding:** The p300/CBP bromodomain is necessary for H3K27 acetylation at CD274 enhancers; CCS1477 lowers PD-L1 (including exosomal) and potentiates checkpoint blockade.
- **Inference level:** Level 2 by pharmacological perturbation in lines and ChIP-qPCR; level 3 in two murine tumors (TRAMP-C2 and B16-F10); no levels 1 or 4; a replicate not independent of previous work by the same group
- **Validation:** no patient cohort; two murine tumors
- **Limitations:** The authors indicate that the investigators were not blinded and that other cytokines may contribute. In addition: the enhancer is identified by ChIP-qPCR of one region; CCS1477 was developed by the team itself (conflict-of-interest declaration not examined in the text examined); the effect on MDSC is correlational with the fall in cytokines; no patients; no blinding; no group sizes in legends; asterisks instead of exact p values; the effect on MDSC is not separated from the effect on PD-L1; JAK2-STAT3 not proven as causal; enhancer region without coordinates; the PDF checked is the accepted manuscript (not the version of record) and the supplement was not examined
- **Our interpretation:** It supports that H3K27 acetylation at an enhancer maintains CD274 in two murine tumors; the benefit with ICB combines the PD-L1 drop with an effect on MDSC that this design does not separate. Conflicts of interest: authors employed by, shareholders of or officers of CellCentric (developer of CCS1477) and related patents; NIH and Markey Cancer Center funding.

## E-063 (Ref. 52)

Huang, C.; Wang, L.; Zhuo, C.; Chen, W.; Fan, H.; Hong, Y.; Zhang, Y.; Zhou, D.; Lin, W.; Zhang, L.; Zhao, J.; Chen, S.; Yu, C.; Ye, Y. ID3 enhances PD-L1 expression by restructuring MYC to promote colorectal cancer immune evasion. Proc Natl Acad Sci U S A 2025, 122, e2423490122. https://doi.org/10.1073/pnas.2423490122

DOI: 10.1073/pnas.2423490122 · PMID: 40208940

- **Design:** experimental in vitro and in vivo (mouse); correlations in public databases and human samples
- **Context:** colorectal cancer (HCT116, HT-29; murine MC38 and CT26; AOM/DSS in Vil1Cre Id3 fl/fl mice)
- **Population / model:** lines, mice and 456 CRC samples in public databases (CIBERSORTx); human samples by IHC and RT-qPCR
- **Cohort / independence:** not applicable
- **Methods:** ID3 knockout, silencing and overexpression; RT-qPCR, ChIP-qPCR, ChIP-seq and RNA-seq; luciferase; EMSA; biolayer interferometry; molecular dynamics; syngeneic tumors with anti-PD-L1 and anti-CTLA-4
- **Finding:** ID3 increases MYC binding to the CD274 promoter and with it PD-L1 transcription in colorectal cancer cells.
- **Inference level:** Levels 2 (loss and gain of function, ChIP, EMSA/BLI), 3 (murine models) and 1 (ID3–PD-L1 association in human tissue and public data; ID3 and MYC without correlation, Fig. 5C); no level 4
- **Validation:** no independent patient cohort
- **Limitations:** The authors point out that the generality of the role of ID3 on other factors remains to be determined and that ID3 has no DNA-binding domain, so its binding to the promoter is indirect; there is no specific ID3 inhibitor and they used deficient cells. In addition: the effect on the microenvironment combines PD-L1 with other ID3-regulated genes (ChIP-seq with more than 10,000 sites); no specific ID3 inhibitor; human evidence (45 IHC specimens) is not independent confirmation; exact p values absent (asterisks)
- **Our interpretation:** It shows a cofactor that modulates MYC binding, not that MYC regulates CD274 by itself; the human tumor data are correlative.

## E-064 (Ref. 57)

Wang, H.; Luo, K.; Zhan, Y.; Peng, S.; Fan, S.; Wang, W. Role of β-catenin in PD-L1 expression of nasopharyngeal carcinoma. Heliyon 2023, 9, e18130. https://doi.org/10.1016/j.heliyon.2023.e18130

DOI: 10.1016/j.heliyon.2023.e18130 · PMID: 37496925

- **Design:** retrospective observational (IHC) and experimental in vitro
- **Context:** nasopharyngeal carcinoma; Xiangya Hospital, 2011–2017
- **Population / model:** 425 patients; 5-8F, 6-10B, HK1 and SUNE1 lines
- **Cohort / independence:** not applicable
- **Methods:** IHC of p-β-catenin Tyr654 and PD-L1 (clone 22C3, TPS); multivariable Cox; XAV939 in lines, RT-qPCR and Western blot
- **Finding:** p-β-catenin and PD-L1 are higher in patients with distant metastasis or poor prognosis, and blocking β-catenin lowers PD-L1 transcription and protein in lines.
- **Inference level:** Level 1 (correlation in tissue of 425 patients), limited level 2 (XAV939 in two lines; no silencing, overexpression or promoter binding) and level 1 in patients (prognosis) (high PD-L1 and OS; not predictive of response to immunotherapy); no level 3
- **Validation:** no independent cohort
- **Limitations:** The authors comment on the heterogeneity of PD-L1 staining and the rebound of the effect at high doses. In addition: very weak correlation; a single inhibitor and no ChIP or promoter reporter in the text examined (β-catenin binding to CD274 is cited from previous work); no genetic silencing in the text examined; differences between pathologists when applying TPS ≥ 50%; patients without anti-PD-1/PD-L1 treatment (prognosis, not prediction); tissue correlation and prognosis from a single cohort
- **Our interpretation:** Weak functional support: one inhibitor in lines, with a small clinical correlation; it serves as an example of a classic pathway with little direct evidence at the promoter.

## E-065 (Ref. 67)

Gao, L.; Wang, Z.C.; Guo, T.Q. SOX2 Transcriptionally Activates the lncRNA ZMIZ1-AS1 to Affect PD-L1 Expression and Regulate Immune Evasion in Glioblastoma. Kaohsiung J Med Sci 2026, e70325. https://doi.org/10.1002/kjm2.70325

DOI: 10.1002/kjm2.70325 · PMID: 43100138

- **Design:** experimental in vitro with clinical samples
- **Context:** glioblastoma (LN229, U251); coculture with Jurkat and with HMC3 microglia
- **Population / model:** 43 GBM and paratumoral tissue samples; lines
- **Cohort / independence:** not applicable
- **Methods:** qPCR, IHC, silencing and overexpression, luciferase, ChIP-qPCR, RIP, actinomycin D, cytometry and ELISA
- **Finding:** SOX2 activates transcription of the lncRNA ZMIZ1-AS1, which binds PTBP1, stabilizes FOSL1 mRNA and raises PD-L1.
- **Inference level:** Levels 1 (association in 43 human pairs) and 2 (cellular perturbations, luciferase, ChIP-qPCR, RIP); no levels 3 or 4
- **Validation:** no independent or in vivo validation in the text examined
- **Limitations:** The Discussion mentions the size of the clinical sample and the heterogeneity of the lines. In addition: Jurkat is a leukemic T-cell line, not primary T lymphocytes; the effect on PD-L1 is indirect (via FOSL1 stability) and binding to FOSL1 was predicted with starBase; no r or correlation method for the 43 samples; PTBP1 pathway without direct binding demonstrated; the discussion acknowledges a small sample and lack of in vivo validation
- **Our interpretation:** An example of an ncRNA acting posttranscriptionally on a transcription factor, not on the CD274 promoter; a single laboratory.

## E-066 (Ref. 66)

Ge, J.; Wang, J.; Xiong, F.; Jiang, X.; Zhu, K.; Wang, Y.; Mo, Y.; Gong, Z.; Zhang, S.; He, Y.; Li, X.; Shi, L.; Guo, C.; Wang, F.; Zhou, M.; Xiang, B.; Li, Y.; Li, G.; Xiong, W.; Zeng, Z. Epstein-Barr Virus-Encoded Circular RNA CircBART2.2 Promotes Immune Escape of Nasopharyngeal Carcinoma by Regulating PD-L1. Cancer Res 2021, 81, 5074-5088. https://doi.org/10.1158/0008-5472.CAN-20-4321

DOI: 10.1158/0008-5472.CAN-20-4321 · PMID: 34321242

- **Design:** experimental in vitro and in vivo (nude mouse) with clinical samples
- **Context:** EBV-positive nasopharyngeal carcinoma; HONE1, HK1 lines with and without EBV, C666-1
- **Population / model:** six EBV-positive clinical samples for expression; IHC in the same tissues; xenografts in nude mice with human T cells (n = 3 per group in images)
- **Cohort / independence:** not applicable
- **Methods:** qRT-PCR with back-splice junction primers, RNA FISH, RNase R resistance, overexpression and siRNA, T-cell coculture, pulldown with mass spectrometry, RIP, luciferase
- **Finding:** circBART2.2 binds RIG-I, activates IRF3 and NF-κB and raises PD-L1, which favors tumor-cell escape from T-cell attack.
- **Inference level:** Levels 1 (correlation in 52 NPC and 36 noncancerous, ISH and IHC), 2 (overexpression, siRNA, RIG-I, reporter) and 3 (nude with human T cells); no level 4
- **Validation:** no patient cohort beyond the correlation in six tissues
- **Limitations:** The authors point out that their exploration is preliminary and that the designed siRNA could also affect circBART2.1 (only circBART2.2 was highly expressed). In addition: six clinical samples; nude-mouse model with human lymphocytes, without a complete immune system; no r or method for the correlation in 52 NPC and 36 noncancerous; siRNA that may affect circBART2.1 (the authors maintain it was absent); no independent cohort
- **Our interpretation:** Indirect regulation by innate viral sensing, closer to signaling than to epigenetics; relevant to the NF-κB axis.

## E-067 (Ref. 55)

Noman, M.Z.; Desantis, G.; Janji, B.; Hasmim, M.; Karray, S.; Dessen, P.; Bronte, V.; Chouaib, S. PD-L1 is a novel direct target of HIF-1α, and its blockade under hypoxia enhanced MDSC-mediated T cell activation. J Exp Med 2014, 211, 781-90. https://doi.org/10.1084/jem.20131916

DOI: 10.1084/jem.20131916 · PMID: 24778419

- **Design:** experimental in vitro and in mouse
- **Context:** MDSC from tumor-bearing mice (B16-F10, LLC, CT26, 4T1), MDSC line MSC-1 and murine and human tumor lines
- **Population / model:** C57BL/6 and BALB/c mice; MSC-1 line; B16-F10, LLC, T1 and M4T lines among others
- **Cohort / independence:** not applicable
- **Methods:** culture at 0.1% O2, CoCl2 in vivo, HIF-1α and HIF-2α siRNA, ChIP at HRE sites, luciferase reporter (HRE-4 wild-type and mutant), anti-PD-L1 blockade and T-cell suppression assays
- **Finding:** Hypoxia raises PD-L1 selectively in MDSC through direct binding of HIF-1α to a hypoxia response element of the proximal promoter.
- **Inference level:** Level 2 (siRNA, ChIP and reporter with mutant HRE in MSC-1, a murine myeloid line); limited level 3 (CoCl₂ in two models, without genetic perturbation or tumor control); no levels 1 or 4
- **Validation:** no patients
- **Limitations:** The authors indicate that work with other myeloid cells is left for future experiments. In addition: ChIP, siRNA and reporter were done in the murine MDSC line MSC-1 and with the murine promoter, not in tumor cells; hypoxia in vivo was simulated with CoCl2; the effect in tumor lines was measured only at the surface (cytometry); effect in tumor lines selective (4 of 8); blockade only partly reverses suppression; no genetic perturbation of HIF-1α in animals or tumor control; no exact p values
- **Our interpretation:** The firmest direct support we have for HIF-1α on CD274, but the binding evidence is in murine myeloid cells; in human tumor only the surface effect of hypoxia is seen.

## E-068 (Ref. 53)

Chen, X.; Du, Q.; Guo, H.; He, Q.; Yang, B.; Ding, L. Bafetinib Suppresses the Transcription of PD-L1 Through c-Myc in Lung Cancer. Front Pharmacol 2022, 13, 897747. https://doi.org/10.3389/fphar.2022.897747

DOI: 10.3389/fphar.2022.897747 · PMID: 35721177

- **Design:** cell screen and experimental in vitro, with a murine model
- **Context:** non-small cell lung cancer (H292 and other lines) and murine CT26
- **Population / model:** NSCLC lines; CT26 in BALB/c and nude mice; patient PBMC in a cytotoxicity assay
- **Cohort / independence:** not applicable
- **Methods:** screen in H292, Western blot, cytometry, RT-qPCR, protein half-life, c-Myc siRNA, oral treatment in mouse (30 mg/kg/day)
- **Finding:** Bafetinib lowers PD-L1 and c-Myc; silencing c-Myc attenuates the effect, without evidence of c-Myc binding to the CD274 promoter.
- **Inference level:** Levels 2 (lung lines, c-Myc silencing) and 3 (CT26, a colorectal model, not lung); no levels 1 or 4
- **Validation:** no patients
- **Limitations:** No limitation declared by the authors was read. In addition: bafetinib is a kinase inhibitor with other targets; no c-Myc ChIP at the CD274 promoter was seen in the text examined; the proof of causality is c-Myc silencing in one line; the in vivo model is colorectal, not lung; antitumor effect dependent on functional immunity; dual Bcr-Abl/Lyn inhibitor; effect on the microenvironment not clarified
- **Our interpretation:** It shows that c-Myc is necessary for the drug's effect, not that it occupies the promoter; an example of CD274 regulation by an indirect pharmacological target.

## E-069 (Ref. 54)

Luo, Q.; Shen, F.; Zhao, S.; Dong, L.; Wei, J.; Hu, H.; Huang, Q.; Wang, Q.; Yang, P.; Liang, W.; Li, W.; He, F.; Cao, J. LINC00460/miR-186-3p/MYC feedback loop facilitates colorectal cancer immune escape by enhancing CD47 and PD-L1 expressions. J Exp Clin Cancer Res 2024, 43, 225. https://doi.org/10.1186/s13046-024-03145-1

DOI: 10.1186/s13046-024-03145-1 · PMID: 39135122

- **Design:** observational in tissue and public databases; experimental in vitro and in vivo (mouse)
- **Context:** colorectal cancer; HCT116, HT29, SW480, SW620; MC38 in C57BL/6J (subcutaneous and lung and liver metastasis)
- **Population / model:** 102 tumor and normal tissue pairs by qRT-PCR; TCGA and GEO; lines and mice
- **Cohort / independence:** not applicable
- **Methods:** microarray, ISH, qRT-PCR, overexpression and silencing, luciferase with wild-type and mutant sites, RIP against AGO2, pulldown, infiltrate IHC
- **Finding:** LINC00460 acts as a sponge of miR-186-3p and thereby releases MYC and CD47 expression, and is associated with more PD-L1.
- **Inference level:** Levels 2 (overexpression/silencing, reporters, RIP, pull-down), 3 (murine models), 1 (association in tissue and public databases; more limited with PD-L1 than with CD47) and level 1 in patients (exploratory) (descriptive prognosis in TCGA/GEO)
- **Validation:** no independent cohort
- **Limitations:** The Discussion was not examined, so limitations declared by the authors are not listed. PD-L1 is a downstream effect of MYC and of miR-186-3p, not a direct target of the lncRNA; MYC binding to the CD274 promoter was not shown in the text examined; single center; exploratory prognosis without HR or cutoff; TCGA and the group's own earlier GEO are not independent confirmation; stage counts in Fig. 2 exceed 102
- **Our interpretation:** The lncRNA acts on the MYC level and not on the checkpoint gene; it is indirect regulation by a miRNA sponge, a mechanism that recurs across single-laboratory studies.

## E-070 (Ref. 69)

Liang, L.; Gao, M.; Li, W.; Tang, J.; He, Q.; Zeng, F.; Cao, J.; Liu, S.; Chen, Y.; Li, X.; Zhou, Y. CircGSK3β mediates PD-L1 transcription through miR-338-3p/PRMT5/H3K4me3 to promote breast cancer cell immune evasion and tumor progression. Cell Death Discov 2024, 10, 426. https://doi.org/10.1038/s41420-024-02197-8

DOI: 10.1038/s41420-024-02197-8 · PMID: 39366935

- **Design:** observational in tissue and public databases; experimental in vitro
- **Context:** breast cancer; MDA-MB-231 and MCF7; coculture with activated primary human T cells
- **Population / model:** 113 tumor and paratumor tissue pairs (GSK3β expression); lines
- **Cohort / independence:** not applicable
- **Methods:** RNase R, overexpression and siRNA of back-splice junctions, luciferase of the PRMT5 3'UTR and of the CD274 promoter, H3K4me3 ChIP at promoter fragments, T-cell coculture
- **Finding:** circGSK3β acts as a sponge of miR-338-3p, raises PRMT5 and with it H3K4me3 at the CD274 promoter and PD-L1 transcription.
- **Inference level:** Level 2 in vitro only (MDA-MB-231 and MCF7); no level 3; level 1 in patients (exploratory) only as prognostic associations of GSK3β, miR-338-3p and PRMT5 in public databases, which do not confirm in patients the prognostic value of circGSK3β or the circGSK3β–PD-L1 chain
- **Validation:** no animal experiments or patient cohort for circGSK3β
- **Limitations:** The authors indicate that they could not verify the relationship between circGSK3β and prognosis for lack of samples, that they only evaluated the effect on CD8+ T cells in vitro and that animal experiments are lacking. In addition: PRMT5 can activate or repress depending on the mark, as the authors themselves recall. circRNA binding only functional (reporters); H3R2 and the intermediate chain not proven; no mice; circRNA prognosis not determined; apoptosis measured at 3 h
- **Our interpretation:** It links ncRNA and histones in a single chain, but each link rests on one laboratory and on two breast lines, without animals. Funding NSFC 82273219; no conflict of interest declared.

## E-071 (Ref. 68)

Wei, S.; Wang, K.; Huang, X.; Zhao, Z.; Zhao, Z. LncRNA MALAT1 contributes to non-small cell lung cancer progression via modulating miR-200a-3p/programmed death-ligand 1 axis. Int J Immunopathol Pharmacol 2019, 33, 2058738419859699. https://doi.org/10.1177/2058738419859699

DOI: 10.1177/2058738419859699 · PMID: 31240979

- **Design:** observational in tissue and experimental in vitro
- **Context:** non-small cell lung cancer; A549 and CAL-12T
- **Population / model:** 113 NSCLC samples; lines
- **Cohort / independence:** not applicable
- **Methods:** qRT-PCR, prediction with starBase and TargetScan, luciferase, MALAT1 overexpression and shRNA, miR-200a-3p mimics and inhibitors, apoptosis and migration
- **Finding:** MALAT1 absorbs miR-200a-3p, which binds the PD-L1 3'UTR, so that MALAT1 raises PD-L1 indirectly.
- **Inference level:** Levels 1 (correlation in 113 tumors and IHC in 31) and 2 (perturbations in A549 and CAL-12T); no levels 3 or 4
- **Validation:** no independent or in vivo validation
- **Limitations:** The authors indicate that confirmation is lacking. In addition: the effect of MALAT1 on PD-L1 is indirect and shown only by correlation and by the miRNA axis; no PD-L1 rescue experiments in the text examined; no animals; no MALAT1 silencing on PD-L1 or PD-L1-specific rescue; luciferase only in A549; correlation without method or pairing; the authors acknowledge that the animal model is lacking
- **Our interpretation:** A typical sponge–miRNA–3'UTR axis: consistent in the three tumors in which MALAT1 appears, but without independent replication in this tumor.

## E-072 (Ref. 56)

Ni, J.; Liu, S.; Han, X.; Guo, G.; Zhou, X.; Sun, H.; Huang, J.; Xu, L. Post-transarterial chemoembolization hypoxia-induced HIF-1α/WNT/β-catenin signaling promotes hepatocellular carcinoma progression via programed death ligand 1 upregulation. Clin Exp Immunol 2025, 219, uxaf067. https://doi.org/10.1093/cei/uxaf067

DOI: 10.1093/cei/uxaf067 · PMID: 41045065

- **Design:** retrospective observational (serum) and experimental in vitro and in vivo (xenograft)
- **Context:** BCLC B hepatocellular carcinoma treated with TACE; HepG2, Hep3B, HCCLM3 and MHCC97H; HepG2 xenografts
- **Population / model:** 36 patients (Jan 2022–Jan 2023, Sun Yat-sen hospital), all with hepatitis B; lines at 21% and 0.1% O2; mice with xenografts (n = 5 per group)
- **Cohort / independence:** not applicable
- **Methods:** serum sPD-L1 and HIF-1α ELISA, ROC and Cox, qRT-PCR, Western blot, TOP/FOP, XAV939, HIF-1α siRNA, CD274 promoter luciferase, LEF1 ChIP with three primer sets
- **Finding:** Post-TACE hypoxia raises PD-L1 in hepatocellular carcinoma by a pathway dependent on HIF-1α and WNT/β-catenin, with LEF1 bound to the CD274 promoter.
- **Inference level:** Levels 1 (patient serum; not tissue), 2 (siRNA, XAV939, reporter, LEF1 ChIP), no level 3 (the xenograft reports a mouse strain that does not match the species of the cells, and we do not count it) and level 1 in patients (exploratory) (post-TACE PFS, optimized cutoff in the same cohort, not predictive of response to immunotherapy)
- **Validation:** no independent cohort
- **Limitations:** The authors point out: small sample and retrospective design, with risk of selection bias; soluble PD-L1 was measured in blood and not PD-L1 in tumor tissue. In addition: the sPD-L1 cutoff was obtained by ROC in the same cohort (AUC 0.958); XAV939 is a pathway inhibitor and not genetic silencing of β-catenin; the xenograft used a single line; HIF-1α binding to the promoter was not proven, only that of LEF1; immunodeficient mouse xenografts do not evaluate the immune system; species/strain discordance in the xenograft; murine anti-PD-L1 antibody; no combined group; PD-L1 in serum and not in tissue; cutoff optimized in the cohort itself
- **Our interpretation:** It links two classic regulators in a chain, but the causal chain rests on one inhibitor and one siRNA in lines; the patient data are serum-based and from 36 cases.

## E-073 (Ref. 26)

Bockhorst, C.; Dietrich, J.; Vogt, T.J.; Stauber, R.H.; Strieth, S.; Bootz, F.; Dietrich, D.; Vos, L. The DNA methylation landscape of PD-1 (PDCD1) and adjacent lncRNA AC131097.3 in head and neck squamous cell carcinoma. Epigenomics 2021, 13, 113-127. https://doi.org/10.2217/epi-2020-0208

DOI: 10.2217/epi-2020-0208 · PMID: 33351665

- **Design:** retrospective observational with public data (TCGA)
- **Context:** head and neck squamous cell carcinoma; 528 tumors (243 HPV-negative and 73 HPV-positive with known status) and 50 adjacent normal tissues; purified leukocytes from 28 healthy donors
- **Population / model:** TCGA-HNSC (Infinium 450K, mRNA) and GSE103541 for leukocytes
- **Cohort / independence:** TCGA-HNSC reused; Bonn group, not independent of E-012, E-014 to E-017 and E-061 (reuses TCGA-HNSC from E-012 and its five original CpGs 43–47); overlap with E-060 (another group) or with cohorts of other neoplasms should not be assumed; the authors cite a previous study of their own on the same cohort with only five CpGs
- **Methods:** 450K at CpG resolution, Spearman correlations, Wilcoxon–Mann–Whitney, infiltrate signatures (CIBERSORT), Cox for OS censored at 5 years
- **Finding:** PD-1 expression and that of the lncRNA AC131097.3 correlate inversely with promoter methylation and positively with gene-body methylation; both are coexpressed.
- **Inference level:** Level 1 associative, with an exploratory unadjusted prognostic component, without independent validation, functional perturbation or assessment of response to ICB
- **Validation:** no validation cohort
- **Limitations:** The authors indicate: an independent validation cohort is lacking; the methylation signal comes from whole tissue (uncertain origin) and the infiltrate was estimated by RNA signatures; the 450K array covers only a fraction of CpGs; no correction for multiple testing (they mention p < 0.001 as a criterion of strong trend). In addition: no demonstrated function of the lncRNA; no correction for multiple comparisons (nominal p < 0.05); univariate Cox only; internal discrepancies (expression n 462/521; 19 versus 18 significant CpGs in Fig. 4); T-cell signature coefficients only in heat maps; infiltrate estimated with CIBERSORT; a coauthor of this study declares patents licensed to Qiagen, consulting and institutional funding from the company (p. 13)
- **Our interpretation:** It shows that the methylation–expression correlation changes sign according to gene region, and that the whole-tissue signal mixes with infiltrate; the lncRNA is a correlation, not a mechanism.
