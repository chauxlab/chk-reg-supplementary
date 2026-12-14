# Supplementary Table S1. Search equations, counts and selection flow

PubMed (E-utilities) and Europe PMC were searched from 1 to 7 December 2026, supplemented by backward citation searching in OpenAlex. All equations were limited as written; records were retrieved by relevance up to the cap shown, so the retrieved number can be lower than the number of records found. Companion files: `selection/S1_core-studies.csv` (the 91 studies of the core set, with their status).

## S1.1. Search equations

| Round | Date | ID | Database | Topic | Records found | Records retrieved |
|---|---|---|---|---|---|---|
| 1 | 2026-12-01 | R1 | PubMed | Previous reviews: epigenetic regulation of checkpoints | 151 | 60 |
| 1 | 2026-12-01 | R2 | PubMed | Previous reviews: transcriptional and non-coding RNA regulation of PD-L1 | 154 | 60 |
| 1 | 2026-12-01 | P1 | PubMed | Methylation and histone modifications of checkpoint genes | 418 | 80 |
| 1 | 2026-12-01 | P2 | PubMed | Transcription factors, pathways and non-coding RNAs regulating PD-L1 | 597 | 80 |
| 1 | 2026-12-01 | C1 | PubMed | LAG3, TIGIT and TIM-3 | 452 | 60 |
| 1 | 2026-12-01 | C2 | PubMed | B7-H3 (CD276) and VISTA (VSIR) | 205 | 60 |
| 1 | 2026-12-01 | C3 | PubMed | CTLA4 | 648 | 60 |
| 1 | 2026-12-01 | C4 | PubMed | CD274/PDCD1 methylation in human tissue | 404 | 80 |
| 1 | 2026-12-01 | C5 | PubMed | Epigenetic drugs and checkpoint expression | 457 | 80 |
| 1 | 2026-12-01 | C6 | PubMed | Interferon-γ, IRF1 and JAK-STAT | 206 | 60 |
| 1 | 2026-12-01 | X1 | PubMed | Contrary evidence: PD-L1 methylation without correlation with expression | 40 | 40 |
| 1 | 2026-12-01 | X2 | PubMed | Contrary evidence: HDAC/EZH2 inhibitors with inconsistent direction | 86 | 40 |
| 1 | 2026-12-01 | R1e | Europe PMC | Previous reviews: epigenetic regulation of checkpoints | 53 | 53 |
| 1 | 2026-12-01 | P1e | Europe PMC | Methylation and histone modifications of checkpoint genes | 1514 | 80 |
| 1 | 2026-12-01 | P2e | Europe PMC | Transcription factors, pathways and non-coding RNAs regulating PD-L1 | 1035 | 80 |
| 1 | 2026-12-01 | C1e | Europe PMC | LAG3, TIGIT and TIM-3 | 283 | 60 |
| 1 | 2026-12-01 | C5e | Europe PMC | Epigenetic drugs and checkpoint expression | 153 | 60 |
| 2 | 2026-12-02 | G01 | PubMed | LAG3 | 133 | 60 |
| 2 | 2026-12-02 | G02 | PubMed | CTLA4 | 194 | 60 |
| 2 | 2026-12-02 | G03 | PubMed | TIM-3 | 227 | 60 |
| 2 | 2026-12-02 | G04 | PubMed | TIGIT and CD155/PVR | 183 | 60 |
| 2 | 2026-12-02 | G05 | PubMed | PD-1/PDCD1 | 21 | 21 |
| 2 | 2026-12-02 | G01e | Europe PMC | LAG3 | 99 | 40 |
| 2 | 2026-12-02 | G02e | Europe PMC | CTLA4 | 120 | 40 |
| 2 | 2026-12-02 | G03e | Europe PMC | TIM-3 | 174 | 40 |
| 2 | 2026-12-02 | G04e | Europe PMC | TIGIT and CD155/PVR | 126 | 40 |
| 2 | 2026-12-02 | G05e | Europe PMC | PD-1/PDCD1 | 56 | 40 |
| 3 | 2026-12-06 | G07 | PubMed | TIGIT: chromatin, enhancers and transcription factors | 196 | 196 |
| 3 | 2026-12-06 | G08 | PubMed | CD274/PDCD1LG2 enhancers and 3D chromatin | 174 | 174 |
| 3 | 2026-12-06 | G09 | PubMed | B7-H3 and BET/BRD4 | 5 | 5 |
| 3 | 2026-12-06 | G07e | Europe PMC | TIGIT: chromatin, enhancers and transcription factors | 94 | 94 |
| 3 | 2026-12-06 | G08e | Europe PMC | CD274/PDCD1LG2 enhancers and 3D chromatin | 125 | 125 |
| 3 | 2026-12-06 | G09e | Europe PMC | B7-H3 and BET/BRD4 | 4 | 4 |
| 4 | 2026-12-07 | G10 | PubMed | Classic transcriptional regulators with promoter or enhancer binding | 447 | 100 |
| 4 | 2026-12-07 | G11 | PubMed | Long non-coding and circular RNAs | 527 | 100 |

IDs ending in `e` are the Europe PMC versions of the same question. Counts of rounds G07–G09 come from the counts in Table S1.1; in those rounds the cap was raised so that all records found were retrieved.

### Literal equations

**R1** (PubMed)

```
("immune checkpoint*"[tiab] OR "PD-L1"[tiab] OR "PD-1"[tiab] OR "CTLA-4"[tiab] OR "B7-H3"[tiab] OR "LAG-3"[tiab] OR "TIGIT"[tiab] OR "TIM-3"[tiab]) AND (epigenetic*[tiab] OR methylation[tiab] OR "histone"[tiab] OR chromatin[tiab] OR "enhancer*"[tiab]) AND (regulat*[ti] OR expression[ti]) AND (cancer*[tiab] OR tumor*[tiab] OR neoplasm*[tiab]) AND (review[pt] OR systematic[sb]) AND english[la]
```

**R2** (PubMed)

```
("PD-L1"[tiab] OR "CD274"[tiab] OR "immune checkpoint*"[tiab]) AND (transcription*[ti] OR "transcription factor*"[tiab] OR "non-coding RNA*"[tiab] OR lncRNA*[tiab] OR microRNA*[tiab] OR circRNA*[tiab] OR "post-transcriptional"[tiab]) AND (regulat*[ti]) AND (cancer*[tiab] OR tumor*[tiab]) AND (review[pt]) AND english[la]
```

**P1** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab] OR PDCD1[tiab] OR "PD-1"[tiab] OR CTLA4[tiab] OR "CTLA-4"[tiab] OR LAG3[tiab] OR TIGIT[tiab] OR "B7-H3"[tiab] OR CD276[tiab] OR HAVCR2[tiab]) AND (promoter[tiab] OR "DNA methylation"[tiab] OR hypomethylation[tiab] OR "histone acetylation"[tiab] OR "histone methylation"[tiab] OR EZH2[tiab] OR "BET"[tiab] OR BRD4[tiab] OR "chromatin accessibility"[tiab] OR "super-enhancer*"[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2015:2026[dp] AND (regulat*[ti] OR "expression"[ti])
```

**P2** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab]) AND (transcription[tiab]) AND (IRF1[tiab] OR STAT3[tiab] OR "NF-kB"[tiab] OR MYC[tiab] OR "HIF-1"[tiab] OR "HIF-1alpha"[tiab] OR "YAP"[tiab] OR "AP-1"[tiab] OR "interferon"[tiab] OR "lncRNA"[tiab] OR "miR-"[tiab] OR "circRNA"[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2015:2026[dp]
```

**C1** (PubMed)

```
(LAG3[tiab] OR "LAG-3"[tiab] OR TIGIT[tiab] OR HAVCR2[tiab] OR "TIM-3"[tiab]) AND (promoter[tiab] OR methylation[tiab] OR "histone"[tiab] OR chromatin[tiab] OR "transcription factor*"[tiab] OR enhancer*[tiab] OR "transcriptional regulation"[tiab] OR microRNA*[tiab] OR lncRNA*[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2012:2026[dp]
```

**C2** (PubMed)

```
(CD276[tiab] OR "B7-H3"[tiab] OR VSIR[tiab] OR VISTA[tiab]) AND (promoter[tiab] OR methylation[tiab] OR "histone"[tiab] OR chromatin[tiab] OR "transcription factor*"[tiab] OR enhancer*[tiab] OR "transcriptional regulation"[tiab] OR microRNA*[tiab] OR miR-[tiab] OR lncRNA*[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2012:2026[dp]
```

**C3** (PubMed)

```
(CTLA4[tiab] OR "CTLA-4"[tiab]) AND (promoter[tiab] OR methylation[tiab] OR "histone"[tiab] OR chromatin[tiab] OR "transcription factor*"[tiab] OR enhancer*[tiab] OR "transcriptional regulation"[tiab] OR microRNA*[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2012:2026[dp]
```

**C4** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab] OR PDCD1[tiab] OR "PD-1"[tiab]) AND (methylation[ti] OR hypomethylation[ti] OR "methylation"[tiab] AND (patients[tiab] OR cohort[tiab] OR TCGA[tiab] OR "response"[tiab])) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2014:2026[dp] AND humans[mh]
```

**C5** (PubMed)

```
(decitabine[tiab] OR azacitidine[tiab] OR "DNA methyltransferase inhibitor*"[tiab] OR "HDAC inhibitor*"[tiab] OR "histone deacetylase inhibitor*"[tiab] OR "EZH2 inhibitor*"[tiab] OR "BET inhibitor*"[tiab] OR JQ1[tiab] OR "BRD4 inhibitor*"[tiab]) AND ("PD-L1"[tiab] OR CD274[tiab] OR "PD-1"[tiab] OR "immune checkpoint*"[tiab] OR LAG3[tiab] OR "B7-H3"[tiab]) AND (expression[tiab] OR upregulat*[tiab] OR downregulat*[tiab] OR induc*[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2014:2026[dp]
```

**C6** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab]) AND (IRF1[tiab] OR IRF-1[tiab] OR "interferon gamma"[tiab] OR "JAK-STAT"[tiab] OR "IFN-gamma"[tiab]) AND (promoter[tiab] OR enhancer*[tiab] OR "chromatin"[tiab] OR "transcriptional"[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2014:2026[dp]
```

**X1** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab]) AND (methylation[tiab]) AND ("no correlation"[tiab] OR "not correlated"[tiab] OR inconsistent[tiab] OR discordant[tiab] OR "no association"[tiab] OR "did not"[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la]
```

**X2** (PubMed)

```
("HDAC inhibitor*"[tiab] OR "EZH2"[tiab]) AND ("PD-L1"[tiab] OR CD274[tiab]) AND (downregulat*[tiab] OR decrease*[tiab] OR suppress*[tiab] OR "opposite"[tiab] OR "paradoxical"[tiab] OR "context-dependent"[tiab]) AND (cancer*[tiab] OR tumor*[tiab]) AND english[la]
```

**R1e** (Europe PMC)

```
(TITLE_ABS:"immune checkpoint" OR TITLE_ABS:"PD-L1") AND (TITLE_ABS:"epigenetic" OR TITLE_ABS:"transcriptional regulation") AND TITLE:"regulation" AND (TITLE_ABS:"review") AND SRC:MED
```

**P1e** (Europe PMC)

```
(TITLE_ABS:"PD-L1" OR TITLE_ABS:"CD274" OR TITLE_ABS:"PD-1" OR TITLE_ABS:"CTLA-4" OR TITLE_ABS:"LAG3" OR TITLE_ABS:"TIGIT" OR TITLE_ABS:"B7-H3") AND (TITLE_ABS:"DNA methylation" OR TITLE_ABS:"histone" OR TITLE_ABS:"chromatin" OR TITLE_ABS:"enhancer" OR TITLE_ABS:"EZH2" OR TITLE_ABS:"BRD4") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2015 TO 2026] AND SRC:MED
```

**P2e** (Europe PMC)

```
(TITLE_ABS:"PD-L1" OR TITLE_ABS:"CD274") AND (TITLE_ABS:"transcription factor" OR TITLE_ABS:"transcriptional regulation" OR TITLE_ABS:"lncRNA" OR TITLE_ABS:"microRNA" OR TITLE_ABS:"circRNA") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2015 TO 2026] AND SRC:MED
```

**C1e** (Europe PMC)

```
(TITLE_ABS:"LAG3" OR TITLE_ABS:"TIGIT" OR TITLE_ABS:"TIM-3" OR TITLE_ABS:"B7-H3" OR TITLE_ABS:"VISTA") AND (TITLE_ABS:"promoter" OR TITLE_ABS:"methylation" OR TITLE_ABS:"transcription factor" OR TITLE_ABS:"enhancer" OR TITLE_ABS:"transcriptional regulation" OR TITLE_ABS:"microRNA") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2012 TO 2026] AND SRC:MED
```

**C5e** (Europe PMC)

```
(TITLE_ABS:"decitabine" OR TITLE_ABS:"azacitidine" OR TITLE_ABS:"HDAC inhibitor" OR TITLE_ABS:"EZH2 inhibitor" OR TITLE_ABS:"BET inhibitor") AND (TITLE_ABS:"PD-L1" OR TITLE_ABS:"immune checkpoint") AND (TITLE_ABS:"expression") AND PUB_YEAR:[2014 TO 2026] AND SRC:MED
```

**G01** (PubMed)

```
(LAG3[ti] OR "LAG-3"[ti] OR "lymphocyte activation gene 3"[ti]) AND (regulat*[ti] OR expression[ti] OR methylation[ti] OR transcription*[ti] OR promoter[ti] OR epigenetic*[ti] OR enhancer*[ti] OR microRNA*[ti] OR lncRNA*[ti]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR carcinoma*[tiab]) AND english[la] AND 2010:2026[dp]
```

**G02** (PubMed)

```
(CTLA4[ti] OR "CTLA-4"[ti]) AND (regulat*[ti] OR expression[ti] OR methylation[ti] OR transcription*[ti] OR promoter[ti] OR epigenetic*[ti] OR enhancer*[ti] OR microRNA*[ti] OR lncRNA*[ti]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR carcinoma*[tiab]) AND english[la] AND 2010:2026[dp]
```

**G03** (PubMed)

```
(TIM-3[ti] OR TIM3[ti] OR HAVCR2[ti]) AND (regulat*[ti] OR expression[ti] OR methylation[ti] OR transcription*[ti] OR promoter[ti] OR epigenetic*[ti] OR enhancer*[ti] OR microRNA*[ti] OR lncRNA*[ti]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR carcinoma*[tiab]) AND english[la] AND 2010:2026[dp]
```

**G04** (PubMed)

```
(TIGIT[ti] OR CD155[ti] OR PVR[ti] OR "poliovirus receptor"[ti]) AND (regulat*[ti] OR expression[ti] OR methylation[ti] OR transcription*[ti] OR promoter[ti] OR epigenetic*[ti] OR enhancer*[ti] OR microRNA*[ti] OR lncRNA*[ti]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR carcinoma*[tiab]) AND english[la] AND 2010:2026[dp]
```

**G05** (PubMed)

```
(PDCD1[tiab] OR "PD-1"[ti]) AND (enhancer*[tiab] OR "promoter methylation"[tiab] OR "DNA methylation"[tiab] OR "chromatin accessibility"[tiab] OR NFATc1[tiab] OR "histone"[tiab] OR "transcriptional regulation"[tiab]) AND (tumor-infiltrating[tiab] OR cancer*[tiab] OR tumor*[tiab]) AND english[la] AND 2010:2026[dp] AND NOT review[pt]
```

**G01e** (Europe PMC)

```
(TITLE:"LAG3" OR TITLE:"LAG-3") AND (TITLE:"regulation" OR TITLE:"expression" OR TITLE:"methylation" OR TITLE:"transcription" OR TITLE:"epigenetic") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED
```

**G02e** (Europe PMC)

```
(TITLE:"CTLA4" OR TITLE:"CTLA-4") AND (TITLE:"regulation" OR TITLE:"expression" OR TITLE:"methylation" OR TITLE:"transcription" OR TITLE:"epigenetic") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED
```

**G03e** (Europe PMC)

```
(TITLE:"TIM-3" OR TITLE:"TIM3" OR TITLE:"HAVCR2") AND (TITLE:"regulation" OR TITLE:"expression" OR TITLE:"methylation" OR TITLE:"transcription" OR TITLE:"epigenetic") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED
```

**G04e** (Europe PMC)

```
(TITLE:"TIGIT" OR TITLE:"CD155") AND (TITLE:"regulation" OR TITLE:"expression" OR TITLE:"methylation" OR TITLE:"transcription" OR TITLE:"epigenetic") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED
```

**G05e** (Europe PMC)

```
(TITLE_ABS:"PDCD1" OR TITLE:"PD-1") AND (TITLE_ABS:"enhancer" OR TITLE_ABS:"promoter methylation" OR TITLE_ABS:"chromatin accessibility" OR TITLE_ABS:"NFATc1") AND (TITLE_ABS:"tumor" OR TITLE_ABS:"cancer") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED
```

**G07** (PubMed)

```
(TIGIT[tiab]) AND (methylation[tiab] OR hypomethylation[tiab] OR "chromatin accessibility"[tiab] OR enhancer*[tiab] OR histone[tiab] OR epigenetic*[tiab] OR "transcription factor*"[tiab] OR promoter[tiab] OR "transcriptional regulation"[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR melanoma[tiab] OR "NK cell*"[tiab] OR "T cell*"[tiab]) AND english[la] AND 2010:2026[dp] NOT review[pt]
```

**G08** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab] OR PDCD1LG2[tiab] OR "PD-L2"[tiab]) AND ("super-enhancer*"[tiab] OR enhancer*[tiab] OR "cis-regulatory"[tiab] OR "regulatory element*"[tiab] OR "chromatin loop*"[tiab] OR "3D genome"[tiab] OR "topologically associating"[tiab] OR CRISPRi[tiab] OR "CRISPR interference"[tiab] OR "ATAC-seq"[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2010:2026[dp] NOT review[pt]
```

**G09** (PubMed)

```
(CD276[tiab] OR "B7-H3"[tiab]) AND (BRD4[tiab] OR BET[tiab] OR bromodomain[tiab] OR JQ1[tiab] OR "super-enhancer*"[tiab] OR "CDK7"[tiab] OR "CDK9"[tiab] OR "histone acetyl*"[tiab] OR "H3K27ac"[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2010:2026[dp] NOT review[pt]
```

**G07e** (Europe PMC)

```
(TITLE_ABS:"TIGIT") AND (TITLE_ABS:"methylation" OR TITLE_ABS:"chromatin accessibility" OR TITLE_ABS:"enhancer" OR TITLE_ABS:"histone" OR TITLE_ABS:"epigenetic" OR TITLE_ABS:"transcription factor") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor" OR TITLE_ABS:"tumour") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED NOT PUB_TYPE:"review"
```

**G08e** (Europe PMC)

```
(TITLE_ABS:"PD-L1" OR TITLE_ABS:"CD274" OR TITLE_ABS:"PD-L2") AND (TITLE_ABS:"super-enhancer" OR TITLE_ABS:"enhancer" OR TITLE_ABS:"cis-regulatory" OR TITLE_ABS:"chromatin loop" OR TITLE_ABS:"3D genome" OR TITLE_ABS:"CRISPRi") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor" OR TITLE_ABS:"tumour") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED NOT PUB_TYPE:"review"
```

**G09e** (Europe PMC)

```
(TITLE_ABS:"B7-H3" OR TITLE_ABS:"CD276") AND (TITLE_ABS:"BRD4" OR TITLE_ABS:"BET inhibitor" OR TITLE_ABS:"bromodomain" OR TITLE_ABS:"JQ1" OR TITLE_ABS:"super-enhancer" OR TITLE_ABS:"CDK7" OR TITLE_ABS:"H3K27ac") AND (TITLE_ABS:"cancer" OR TITLE_ABS:"tumor" OR TITLE_ABS:"tumour") AND PUB_YEAR:[2010 TO 2026] AND SRC:MED NOT PUB_TYPE:"review"
```

**G10** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab] OR PDCD1[tiab] OR "PD-1"[tiab] OR CTLA4[tiab] OR LAG3[tiab] OR "B7-H3"[tiab] OR TIGIT[tiab]) AND (MYC[tiab] OR "c-Myc"[tiab] OR HIF[tiab] OR "HIF-1"[tiab] OR hypoxia[tiab] OR "NF-kB"[tiab] OR NFKB[tiab] OR STAT3[tiab] OR "beta-catenin"[tiab] OR "TGF-beta"[tiab] OR "AP-1"[tiab]) AND (promoter[tiab] OR enhancer*[tiab] OR "ChIP"[tiab] OR luciferase[tiab] OR "transcriptional regulation"[tiab] OR "transcription factor*"[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab]) AND english[la] AND 2010:2026[dp] NOT review[pt]
```

**G11** (PubMed)

```
(CD274[tiab] OR "PD-L1"[tiab] OR PDCD1[tiab] OR "PD-1"[tiab] OR CTLA4[tiab] OR LAG3[tiab] OR "B7-H3"[tiab] OR CD276[tiab] OR TIGIT[tiab] OR "TIM-3"[tiab] OR VISTA[tiab]) AND (lncRNA[tiab] OR "long non-coding RNA"[tiab] OR "long noncoding RNA"[tiab] OR circRNA[tiab] OR "circular RNA"[tiab]) AND (regulat*[tiab] OR expression[tiab] OR transcription*[tiab] OR "RNA-binding"[tiab]) AND (cancer*[tiab] OR tumor*[tiab] OR tumour*[tiab] OR carcinoma[tiab]) AND english[la] AND 2010:2026[dp] NOT review[pt]
```

## S1.2. Backward citation searching (OpenAlex, 2 December 2026)

Reference lists of 12 seed articles (core studies not centered on PD-L1):

- 10.1038/s41590-022-01152-y (82 references)
- 10.1038/s41586-018-0206-z (40 references)
- 10.1016/j.ebiom.2019.04.045 (37 references)
- 10.1073/pnas.2104758118 (67 references)
- 10.1038/s41588-021-00778-2 (55 references)
- 10.1016/j.bioorg.2026.110366 (35 references)
- 10.1136/jitc-2022-004875 (51 references)
- 10.1126/scitranslmed.adf6732 (66 references)
- 10.1038/s41467-023-36881-7 (91 references)
- 10.3892/or.2023.8556 (96 references)
- 10.1038/s41418-025-01446-2 (67 references)
- 10.1016/j.isci.2025.112218 (50 references)

Total references: 737; unique: 698; not already identified by the database searches: 675. Of these, the 156 whose title mentions a checkpoint, exhaustion, evasion or immunosuppression were read; the other 519 (tools, methods and unrelated topics) were not read.

## S1.3. Selection flow

Selection was narrative and by judgment. Eligible: primary studies that measure the regulation of an immune checkpoint gene (DNA methylation, histone modifications, chromatin, cis-regulatory elements, transcription factors or non-coding RNAs) with a perturbation or with patient data. Posttranslational modification, epitranscriptomic marks and lactylation were outside the scope. We classified titles and abstracts with AI assistance (Claude) and approved the classification. Classes: core (candidate for analysis), context, and out of scope.

| Step | Records | Outcome |
|---|---|---|
| Round 1 (equations R, P, C, X), deduplicated | 893 (PubMed 638, Europe PMC 255) | 265 reviews set apart; 628 primary studies screened by title and abstract: 71 core, 100 context, 26 out of scope, 431 not retained |
| Core set rebalanced (PD-L1 limited) | 71 core | 23 moved to context |
| Round 2 (G01–G05) and citation searching | 453 screened (297 from G01–G05, 156 from citations) | 21 added to core, 48 to context, 6 out of scope |
| Removal of three studies | 69 core | 3 removed (66 remain) |
| Round 3 (G07–G09) | 297 new records screened by title, abstracts of the 30 plausible ones | 14 added to core, 9 to context, 7 out of scope (80 core) |
| Gap analysis by topic (studies already classified) | — | 4 moved to core (84 core) |
| Round 4 (G10–G11) | 144 new records screened by title, abstracts of the 23 plausible ones | 8 added to core, 14 to context, 1 out of scope (92 core) |
| Full text not obtained | 92 core | 1 moved to context (91 core) |
| Core set | 91 | 73 analyzed; 18 not extracted or excluded (reasons in `S1_core-studies.csv`) |

The record lists of round 1 contain 887 unique records, 6 fewer than the 893 noted in the counts in Table S1.1; the difference was not reconciled.

Of the 73 analyzed studies, the evidence table (Supplementary Table S2) gives the extraction of each one. The lists of records retrieved in rounds 1, 2 and 4 and by citation searching are provided as CSV and RIS files in `records/`; the full record lists of round 3 (G07–G09) were not saved.

## S1.4. Correction and retraction notices

On 8 December 2026, the DOIs of the 91 core studies were checked for notices in PubMed and Crossref; 7 had at least one notice (`selection/editorial-notices.csv`). One retracted article on a circular RNA and PD-L1 (PMID 40796894) appeared in the searches and was not used.
