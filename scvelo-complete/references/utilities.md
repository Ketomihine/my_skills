# Scvelo-Complete - Utilities

**Pages:** 13

---

## scvelo.utils.get_cell_transitions — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.get_cell_transitions.html

**Contents:**
- scvelo.utils.get_cell_transitions

Simulate cell transitions.

adata (AnnData) – Annotated data matrix.

starting_cell (int (default: 0)) – Index (int) or name (obs_names) of starting cell.

n_steps (int (default: 100)) – Number of transitions/steps to be simulated.

backward (bool (default: False)) – Whether to use the transition matrix to push forward (False) or to pull backward (True)

random_state (int or None (default: None)) – Set to int for reproducibility, otherwise None for a random seed.

**kwargs – To be passed to tl.transition_matrix.

Returns embedding coordinates (if basis is specified), otherwise return indices of simulated cell transitions.

Returns embedding coordinates (if basis is specified),

otherwise return indices of simulated cell transitions.

© Copyright 2024, Theislab.

---

## scvelo.utils.vcorrcoef — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.vcorrcoef.html

**Contents:**
- scvelo.utils.vcorrcoef

Pearsons/Spearmans correlation coefficients.

Use Pearsons / Spearmans to test for linear / monotonic relationship.

X (np.ndarray) – Data vector or matrix

y (np.ndarray) – Data vector or matrix

mode (‘pearsons’ or ‘spearmans’ (default: ‘pearsons’)) – Which correlation metric to use.

© Copyright 2024, Theislab.

---

## scvelo.utils.convert_to_gene_names — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.convert_to_gene_names.html

**Contents:**
- scvelo.utils.convert_to_gene_names

Retrieve gene names from ensembl IDs.

© Copyright 2024, Theislab.

---

## scvelo.utils.convert_to_ensembl — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.convert_to_ensembl.html

**Contents:**
- scvelo.utils.convert_to_ensembl

Retrieve ensembl IDs from a list of gene names.

© Copyright 2024, Theislab.

---

## scvelo.utils.get_extrapolated_state — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.get_extrapolated_state.html

**Contents:**
- scvelo.utils.get_extrapolated_state

Get extrapolated cell state.

© Copyright 2024, Theislab.

---

## scvelo.utils.test_bimodality — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.test_bimodality.html

**Contents:**
- scvelo.utils.test_bimodality

Test for bimodal distribution.

© Copyright 2024, Theislab.

---

## scvelo.utils.cleanup — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.cleanup.html

**Contents:**
- scvelo.utils.cleanup

Delete not needed attributes.

adata (AnnData) – Annotated data matrix.

clean (Union[Literal['layers', 'obs', 'var', 'uns', 'all'], List[Literal['layers', 'obs', 'var', 'uns']]]) – Which attributes to consider for freeing memory.

keep (Union[str, List[str], None]) – Which attributes to keep.

inplace (bool) – Whether to update adata inplace or not.

Returns or updates adata with selection of attributes kept.

© Copyright 2024, Theislab.

---

## scvelo.utils.merge — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.merge.html

**Contents:**
- scvelo.utils.merge

Merge two annotated data matrices.

adata (AnnData) – Annotated data matrix (reference data set).

ldata (AnnData) – Annotated data matrix (to be merged into adata).

copy (bool) – Boolean flag to manipulate original AnnData or a copy of it.

Returns a AnnData object

Optional[anndata.AnnData]

© Copyright 2024, Theislab.

**Examples:**

Example 1 (unknown):
```unknown
anndata.AnnData
```

---

## scvelo.utils.clean_obs_names — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.clean_obs_names.html

**Contents:**
- scvelo.utils.clean_obs_names

Clean up the obs_names.

For example an obs_name ‘sample1_AGTCdate’ is changed to ‘AGTC’ of the sample ‘sample1_date’. The sample name is then saved in obs[‘sample_batch’]. The genetic codes are identified according to according to https://www.neb.com/tools-and-resources/usage-guidelines/the-genetic-code.

adata (AnnData) – Annotated data matrix.

alphabet (str) – Genetic code letters to be identified.

id_length (int) – Length of the Genetic Codes in the samples.

inplace (bool) – Whether to update adata inplace or not.

Returns or updates adata with updated names of observations, and names of identified sample batches added as column “sample_batch” to .obs.

© Copyright 2024, Theislab.

---

## scvelo.utils.gene_info — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.gene_info.html

**Contents:**
- scvelo.utils.gene_info

Retrieve gene information from biothings client.

© Copyright 2024, Theislab.

---

## scvelo.utils.leastsq — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.leastsq.html

**Contents:**
- scvelo.utils.leastsq

Solves least squares X*b=Y for b.

© Copyright 2024, Theislab.

---

## scvelo.utils.show_proportions — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.show_proportions.html

**Contents:**
- scvelo.utils.show_proportions

Proportions of abundances of modalities in layers.

The proportions are printed.

adata (AnnData) – Annotated data matrix.

layers (Optional[str]) – Layers to consider.

use_raw (bool) – Use initial sizes, i.e., raw data, to determine proportions.

© Copyright 2024, Theislab.

---

## scvelo.utils.get_moments — scVelo documentation

**URL:** http://127.0.0.1:9175/en/stable/scvelo.utils.get_moments.html

**Contents:**
- scvelo.utils.get_moments

Computes moments for a specified layer.

First and second order moments. If centered, that corresponds to means and variances across nearest neighbors.

adata (AnnData) – Annotated data matrix.

layer (str (default: None)) – Key of layer with abundances to consider for moment computation.

second_order (bool (default: None)) – Whether to compute second order moments from abundances.

centered (bool (default: True)) – Whether to compute centered (=variance) or uncentered second order moments.

mode (‘connectivities’ or ‘distances’ (default: ‘connectivities’)) – Distance metric to use for moment computation.

first or second order moments

© Copyright 2024, Theislab.

---
