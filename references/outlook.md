# Sc-Best-Practices-Auto - Outlook

**Pages:** 1

---

## 48. Outlook — Single-cell best practices

**URL:** http://127.0.0.1:9172/sc_docs/outlook.html

**Contents:**
- Outlook
- Contents
- 48. Outlook#
- 48.1. Benchmarking#
- 48.2. Atlas building and reference mapping#
- 48.3. Modality prediction#
- 48.4. End-to-end pipelines#
- 48.5. Single-cell proteomics#
- 48.6. References#

Preprocessing and visualization

Identifying cellular structure

Inferring trajectories

Dealing with conditions

Chromatin Accessibility

Adaptive immune receptor repertoire

Multimodal integration

The single-cell field is progressing at a rapid pace. This process is accompanied by a massive amount of newly developed tools, which do not allow for new discoveries, but also extend the pool of tools to select from.

Due to the vast amount of tools to choose from, we expect further and regular benchmarking to become even more important. Efforts such as Open Problems in Single-Cell Analysis, which aim to benchmark tools using well-defined metrics applied to standard datasets, will become essential. However, for benchmarking to be successful, the single-cell community has to agree on a set of metrics per task. We therefore expect discussions on what defines “good” or “bad” analysis steps to become increasingly important. As soon as new benchmarking results and tool recommendations become available, we will update our chapters.

With the advent of more single-cell atlases, we expect a slow transition from less manual annotation to more automated annotation via reference mapping. For this to become a reality, the single-cell community needs not only healthy reference atlases, but also reference atlases for various conditions such as diseases. We envision reference mapping to also allow for automated quality control through uncertainty estimation. Cells that have a hard time getting mapped onto high quality references are either of low quality or highly biologically relevant.

Single-cell analysis is slowly starting to move on from unimodal to multimodal perspectives to obtain complete views of cells. Though, it is not always possible to obtain all modalities. We therefore expect modality prediction and unpaired integration methods to become more important.

The amount of single-cell data and analysis possibilities is growing on such a big scale that it is inevitable that as many processes as possible should be automated. With the advent of reference mapping to atlases to automate cell type annotation and automated quality control tools, the development of highly automated pipelines is becoming a real possibility. Especially, the reanalysis of “old”, existing datasets could uncover previously missed biology. The first pipelines are starting to appear [Khozoie et al., 2021], and we expect more pipelines with support for modalities beyond RNA to be developed.

Furthermore, the young and fast evolving field of single-cell proteomics [Brunner et al., 2022] will bring an additional modality into the single-cell space with more integration challenges, but also great potential for new discoveries. Currently, single-cell proteomics suffers from a lack of high quality datasets, making it challenging to develop tools and pipelines for sound statistical analysis. As soon as high quality single-cell proteomics datasets are generated on a regular basis, we expect the single-cell community to develop new tools for the analysis.

Andreas-David Brunner, Marvin Thielert, Catherine Vasilopoulou, Constantin Ammar, Fabian Coscia, Andreas Mund, Ole B Hoerning, Nicolai Bache, Amalia Apalategui, Markus Lubeck, Sabrina Richter, David S Fischer, Oliver Raether, Melvin A Park, Florian Meier, Fabian J Theis, and Matthias Mann. Ultra-high sensitivity mass spectrometry quantifies single-cell proteome changes upon perturbation. Molecular Systems Biology, 18(3):e10798, 2022. URL: https://www.embopress.org/doi/abs/10.15252/msb.202110798, arXiv:https://www.embopress.org/doi/pdf/10.15252/msb.202110798, doi:https://doi.org/10.15252/msb.202110798.

Combiz Khozoie, Nurun Fancy, Mahdi M. Marjaneh, Alan E. Murphy, Paul M. Matthews, and Nathan Skene. Scflow: a scalable and reproducible analysis pipeline for single-cell term`rna` sequencing data. bioRxiv, 2021. URL: https://www.biorxiv.org/content/early/2021/08/19/2021.08.16.456499.1, arXiv:https://www.biorxiv.org/content/early/2021/08/19/2021.08.16.456499.1.full.pdf, doi:10.1101/2021.08.16.456499.

By Lukas Heumos, Anna Schaar, single-cell best practices consortium

---
