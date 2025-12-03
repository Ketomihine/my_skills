# Organ-Axis-Complete - Getting Started

**Pages:** 3

---

## 

**URL:** http://127.0.0.1:9168/en_latest__sources_index.rst.txt.html

---

## Introduction

**URL:** http://127.0.0.1:9168/en_latest_introduction.html

**Contents:**
- Introduction
- Common Coordinate Framework

Biological tissues are classically subdivided by discrete macroscopic compartments defined through careful examination by histologists. While these structures allow a rough description of the cellular composition of a tissue and enable inter-compartmental comparisons, they neglect the cellular and molecular heterogeneity within individual compartments. Capturing molecular gradients and intra-compartmental differences is difficult to achieve in a reproducible manner due to sample-dependent variations and the lack of clear reference points beyond histologically distinguishable tissue landmarks. A common coordinate framework can help overcome these issues by enabling direct inter-sample comparisons and integration.

A Common Coordinate Framework (CCF) is broadly defined as a set of rules that allows researchers and physicians to map their specimens to a reference space. There are different types of CCF which vary in their complexity depending on the level of specimen-to-specimen variability in a given system. The simplest case of the CCF is the anatomical coordinate system, which can be applicable to very stereotypical structures such as embryos. More complex coordinate systems (used for systems with high level of variability) include landmark-based systems, which rely on user-defined morphological/histological or molecular features for orientation and involve nonlinear transformations of the mapped image. The highly useful Allen Mouse Brain Atlas ( https://mouse.brain-map.org/static/atlas) is accompanied by computational tools that allow mapping of any 2D section to the “exact” brain 3D space of a typical mouse. This is reasonable as mice brains have relatively low variability among animals. Mapping a human brain, on the other hand, is challenging due to the enormous variability between individuals. To overcome this limitation, advanced mapping algorithms have to be employed, which use non-linear, and statistical 3D mapping to overcome the large inter-individual variability. Unfortunately, we lack a CCF for other organs, especially in humans. The primary reason for this gap is most likely the absence of a dedicated CCF model that is accepted by the scientific community as in the case of the human brain. A CCF provides two key advantages: It establishes a common language between researchers studying the same sample types. Without a common reference, studies are bound to use poorly-defined terminology resulting in highly subjective and ambiguous descriptions of tissue composition, impeding inter-study comparisons. A CFF can thus enhance the accumulation of knowledge across institutes and disciplines. Moreover, a CFF permits extraction of additional information on the spatial subcompartments for detailed analysis and interpretation. This is critical in order to move beyond largely non-quantitative analyses and fully utilise the rapidly growing detection resolution that spatial technologies can now offer. In the OrganAxis approach described in the subsequent sections, we aim to establish a first approximation for mapping a 2D tissue to a CCF model to gain more spatial context and develop a common language. While this approach is here implemented on the 2D space, it is not restricted by dimensionality and we hope that OrganAxis will be applied to 3D and 4D datasets in the future.

© Copyright 2024, Nadav Yayon.

---

## Welcome to OrganAxis documentation!

**URL:** http://127.0.0.1:9168/en_latest_index.html

**Contents:**
- Welcome to OrganAxis documentation!
- Contents

OrganAxis is a computational approach for the construction of a Common Coordinate Framework (CCF) from a set of spatial landmarks.

Derived purely from the reference image. This makes it universally applicable across any spatial platform and at any resolution.

Straightforward approach that significantly reduces the risk of double-dipping (e.g. it is not derived from high-dimensional gene space).

Allows multi-sample “diagonal” integration while preserving continuous spatial information.

Allows modelling of linear and non-linear spatial associations to account for local and global tissue environments, e.g. cellular neighbourhoods and anatomical structures.

Hypothesis-driven: Prior knowledge about the tissue in question is needed to derive a biologically robust and meaningful axis.

OrganAxis is implemented to derive the human thymus Cortico-Medullary Axis (CMA) here - https://github.com/Teichlab/thymus_spatial_atlas/tree/main

This project is under active development.

In memory of Daniele Muraro

© Copyright 2024, Nadav Yayon.

---
