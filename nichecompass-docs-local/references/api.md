# Nichecompass-Docs-Local - Api

**Pages:** 54

---

## nichecompass.modules.VGPGAE — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.VGPGAE.html

**Contents:**
- nichecompass.modules.VGPGAE
- Methods table
- Methods
  - Returns:

Variational Gene Program Graph Autoencoder class.

n_input (int) – Number of nodes in the input layer.

n_fc_layers_encoder (int) – Number of fully connected layers in the encoder.

n_layers_encoder (int) – Number of message passing layers in the encoder.

n_hidden_encoder (int) – Number of nodes in the encoder hidden layer.

n_prior_gp (int) – Number of prior nodes in the latent space (gene programs from the gene program masks).

n_addon_gp (int) – Number of add-on nodes in the latent space (de-novo gene programs).

cat_covariates_embeds_nums (List[int]) – List of number of embedding nodes for all categorical covariates.

n_output_genes (int) – Number of output genes for the rna decoders.

target_rna_decoder_mask (Tensor) – Gene program mask for the target rna decoder.

source_rna_decoder_mask (Tensor) – Gene program mask for the source rna decoder.

features_idx_dict (dict) – Dictionary containing indices which omics features are masked and which are unmasked.

n_output_peaks (int (default: 0)) – Number of output peaks for the atac decoders.

target_atac_decoder_mask (Optional[Tensor] (default: None)) – Gene program mask for the target atac decoder.

source_atac_decoder_mask (Optional[Tensor] (default: None)) – Gene program mask for the source atac decoder.

gene_peaks_mask (Optional[Tensor] (default: None)) – A mask to map from genes to peaks, used to turn off peaks in the atac decoders if the corresponding genes have been turned off in the rna decoders by gene regularization.

cat_covariates_cats (List[List] (default: [])) – List of category lists for each categorical covariate for the categorical covariates embeddings.

cat_covariates_no_edges (List[bool] (default: [])) – List of booleans that indicate whether there can be edges between different categories of the categorical covariates. If this is ´True´ for a specific categorical covariate, this covariate will be excluded from the edge reconstruction loss.

conv_layer_encoder (Literal['gcnconv', 'gatv2conv'] (default: 'gcnconv')) – Convolutional layer used in the encoder.

encoder_n_attention_heads (int (default: 4)) – Only relevant if ´conv_layer_encoder == gatv2conv´. Number of attention heads used.

encoder_use_bn (bool (default: False)) – If ´True´, uses a batch normalization layer at the end of the encoder to normalize ´mu´.

dropout_rate_encoder (float (default: 0.0)) – Probability that nodes will be dropped in the encoder during training.

dropout_rate_graph_decoder (float (default: 0.0)) – Probability that nodes will be dropped in the graph decoder during training.

include_edge_recon_loss (bool (default: True)) – If True, includes the redge reconstruction loss in the loss optimization.

include_gene_expr_recon_loss (bool (default: True)) – If True, includes the gene expression reconstruction loss in the loss optimization.

include_chrom_access_recon_loss (bool (default: True)) – If True, includes the chromatin accessibility reconstruction loss in the loss optimization.

include_cat_covariates_contrastive_loss (bool (default: True)) – If True, includes the categorical covariates contrastive loss in the loss optimization.

rna_recon_loss (Literal['nb'] (default: 'nb')) – The loss used for gene expression reconstruction. If nb, uses a negative binomial loss.

node_label_method (Literal['one-hop-norm', 'one-hop-sum', 'one-hop-attention'] (default: 'one-hop-norm')) – Node label method that will be used for omics reconstruction. If ´one-hop-sum´, uses a concatenation of the node’s input features with the sum of the input features of all nodes in the node’s one-hop neighborhood. If ´one-hop-norm´, use a concatenation of the node`s input features with the node’s one-hop neighbors input features normalized as per Kipf, T. N. & Welling, M. Semi-Supervised Classification with Graph Convolutional Networks. arXiv [cs.LG] (2016). If ´one-hop-attention´, uses a concatenation of the node`s input features with the node’s one-hop neighbors input features weighted by an attention mechanism.

active_gp_thresh_ratio (float (default: 0.03)) – Ratio that determines which gene programs are considered active and are used for edge reconstruction and omics reconstruction. All inactive gene programs will be dropped out. Aggregations of the absolute values of the gene weights of the gene expression decoder per gene program are calculated. The maximum value, i.e. the value of the gene program with the highest aggregated value will be used as a benchmark and all gene programs whose aggregated value is smaller than ´active_gp_thresh_ratio´ times this maximum value will be set to inactive. If ´==0´, all gene programs will be considered active. More information can be found in ´self.get_active_gp_mask()´.

active_gp_type (Literal['mixed', 'separate'] (default: 'separate')) – Type to determine active gene programs. Can be ´mixed´, in which case active gene programs are determined across prior and add-on gene programs jointly or ´separate´ in which case they are determined separately for prior adn add-on gene programs.

log_variational (bool (default: True)) – If ´True´, transforms x by log(x+1) prior to encoding for numerical stability (not normalization).

cat_covariates_embeds_injection (Optional[List[Literal['encoder', 'gene_expr_decoder', 'chrom_access_decoder']]] (default: ['gene_expr_decoder', 'chrom_access_decoder'])) – List of VGPGAE modules in which the categorical covariates embeddings are injected.

use_fc_decoder (bool (default: False)) – If ´True´, uses a fully connected decoder instead of masked decoder. Just for ablation purposes.

fc_decoder_n_layers (int (default: 2)) – Number of layers to use if ´use_fc_decoder == True´.

forward(data_batch, decoder[, ...])

Forward pass of the VGPGAE module.

get_active_gp_mask(self[, ...])

get_gp_weights(self[, only_masked_features, ...])

get_latent_representation(node_batch[, ...])

Encode input features ´x´ and ´edge_index´ into the latent distribution parameters and return either the distribution parameters themselves or latent features ´z´.

get_omics_decoder_outputs(node_batch[, ...])

Decode latent features ´z´ to return

load_and_expand_state_dict(model_state_dict)

Load model state dictionary into model and expand it to account for architectural changes through e.g. add-on nodes.

log_module_hyperparams_to_mlflow([excluded_attr])

Log module hyperparameters to Mlflow.

loss(edge_model_output, node_model_output, ...)

Calculate the optimization loss for backpropagation as well as the global loss that also contains components omitted from optimization (not backpropagated) but is used for early stopping evaluation.

reparameterize(mu, logstd)

Use reparameterization trick for latent space normal distribution.

Forward pass of the VGPGAE module.

data_batch (Data) – PyG Data object containing either an edge-level batch if ´decoder == graph´ or a node-level batch if ´decoder == omics´.

decoder (Literal['graph', 'omics']) – Decoder to use for the forward pass. Either ´graph´ for edge reconstruction or ´omics´ for gene expression and (if specified) chromatin accessibility reconstruction.

use_only_active_gps (bool (default: False)) – If ´True´, use only active gene programs as input to decoder.

return_agg_weights (bool (default: False)) – If ´True´, also return the aggregation weights of the node label aggregator.

update_atac_dynamic_decoder_mask (bool (default: False)) – If ´True´, turn off the mapped peaks for genes that have been turned off in a gene program (set peak gp weights to 0).

output: Dictionary containing reconstructed edge logits if ´decoder == graph´ or the parameters of the omics feature distributions if ´decoder == omics´, as well as ´mu´ and ´logstd´ from the latent space distribution.

Get a mask of active gene programs based on the rna decoder gene weights of gene programs. Active gene programs are gene programs whose absolute gene weights aggregated over all genes are greater than ´self.active_gp_thresh_ratio_´ times the absolute gene weights aggregation of the gene program with the maximum value across all gene programs. Depending on ´abs_gp_weights_agg_mode´, the aggregation will be either a sum of absolute gene weights (prioritizes gene programs that reconstruct many genes) or a mean of non-zero absolute gene weights (normalizes for the number of genes that a gene program reconstructs) or a combination of the two.

abs_gp_weights_agg_mode (Literal['sum', 'nzmeans', 'sum+nzmeans', 'nzmedians', 'sum+nzmedians'] (default: 'sum+nzmeans')) – If ´sum´, uses sums of absolute gp weights for aggregation and active gp determination. If ´nzmeans´, uses means of non-zero absolute gp weights for aggregation and active gp determination. If ´sum+nzmeans´, uses a combination of sums and means of non-zero absolute gp weights for aggregation and active gp determination.

return_gp_weights (bool (default: False)) – If ´True´, in addition return the rna decoder gene weights of the active gene programs.

Union[Tensor, Tuple[Tensor, Tensor]]

active_gp_mask:Boolean tensor of gene programs which contains True for active gene programs and False for inactive gene programs. active_gp_weights:Tensor containing the rna decoder gene weights of active gene programs.

Boolean tensor of gene programs which contains True for active gene programs and False for inactive gene programs.

Tensor containing the rna decoder gene weights of active gene programs.

Get the gene program weights of the omics feature decoders.

: gp_weights_all_modalities:

List of tensors containing the decoder gp weights for each omics modality (dim: (n_prior_gp + n_addon_gp) x n_omics_features)

Encode input features ´x´ and ´edge_index´ into the latent distribution parameters and return either the distribution parameters themselves or latent features ´z´.

node_batch (Data) – PyG Data object containing a node-level batch.

only_active_gps (bool (default: True)) – If ´True´, return only the latent representation of active gps.

return_mu_std (bool (default: False)) – If ´True´, return ´mu´ and ´std´ instead of latent features ´z´.

Union[Tensor, Tuple[Tensor, Tensor]]

z:Latent space features (dim: n_obs x n_gps or n_obs x n_active_gps). mu:Expected values of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps). std:Standard deviations of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Latent space features (dim: n_obs x n_gps or n_obs x n_active_gps).

Expected values of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Standard deviations of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Decode latent features ´z´ to return

node_batch (Data) – PyG Data object containing a node-level batch.

only_active_gps (bool (default: True)) – If ´True´, return only the latent representation of active gps.

cat_covariates_embed – Tensor containing the categorical covariates embedding (dim: n_obs x sum(cat_covariates_embeds_num)).

distribution (parameters and decode them to return the parameters of the)

reconstruction. (used for omics)

return_mu_std – If ´True´, return ´mu´ and ´std´ instead of latent features ´z´.

Union[Tensor, Tuple[Tensor, Tensor]]

z:Latent space features (dim: n_obs x n_gps or n_obs x n_active_gps). mu:Expected values of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps). std:Standard deviations of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Latent space features (dim: n_obs x n_gps or n_obs x n_active_gps).

Expected values of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Standard deviations of the latent posteriors (dim: n_obs x n_gps or n_obs x n_active_gps).

Load model state dictionary into model and expand it to account for architectural changes through e.g. add-on nodes.

Parts of the implementation are adapted from https://github.com/theislab/scarches/blob/master/scarches/models/base/_base.py#L92 (01.10.2022).

Log module hyperparameters to Mlflow.

excluded_attr (list (default: ['features_idx_dict_', 'gene_peaks_mask_'])) – Attributes that are excluded despite being public because of length restrictions of mlflow.

Calculate the optimization loss for backpropagation as well as the global loss that also contains components omitted from optimization (not backpropagated) but is used for early stopping evaluation.

edge_model_output (dict) – Output of the edge-level forward pass for edge reconstruction.

node_model_output (dict) – Output of the node-level forward pass for omics reconstruction.

lambda_l1_masked (float) – Lambda (weighting factor) for the L1 regularization loss of genes in masked gene programs. If ´>0´, this will enforce sparsity of genes in masked gene programs.

l1_targets_mask (Tensor) – Boolean gene program gene mask that is True for all gene program target genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

l1_sources_mask (Tensor) – Boolean gene program gene mask that is True for all gene program source genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

lambda_l1_addon (float) – Lambda (weighting factor) for the L1 regularization loss of genes in addon gene programs. If ´>0´, this will enforce sparsity of genes in addon gene programs.

lambda_group_lasso (float) – Lambda (weighting factor) for the group lasso regularization loss of masked gene programs. If ´>0´, this will enforce sparsity of masked gene programs.

lambda_gene_expr_recon (float (default: 300.0)) – Lambda (weighting factor) for the gene expression reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct gene expression.

lambda_chrom_access_recon (float (default: 100.0)) – Lambda (weighting factor) for the chromatin accessibility reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct chromatin accessibility.

lambda_edge_recon (Optional[float] (default: 500000.0)) – Lambda (weighting factor) for the edge reconstruction loss. If ´>0´, this will enforce gene programs to be meaningful for edge reconstruction and, hence, to preserve spatial colocalization information.

lambda_cat_covariates_contrastive (Optional[float] (default: 100000.0)) – Lambda (weighting factor) for the categorical covariates contrastive loss. If ´>0´, this will enforce observations with different categorical covariates categories with very similar latent representations to become more similar, and observations with different latent representations to become more different.

contrastive_logits_pos_ratio (float (default: 0.125)) – Ratio for determining the logits threshold of positive contrastive examples of node pairs from different categorical covariates categories. The top (´contrastive_logits_pos_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as positive labels for the contrastive loss.

contrastive_logits_neg_ratio (float (default: 0.0)) – Ratio for determining the logits threshold of negative contrastive examples of node pairs from different categorical covariates categories. The bottom (´contrastive_logits_neg_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as negative labels for the contrastive loss.

edge_recon_active (bool (default: True)) – If ´True´, includes the edge reconstruction loss in the optimization / backpropagation. Setting this to ´False´ at the beginning of model training allows pretraining using other loss components.

cat_covariates_contrastive_active (bool (default: True)) – If ´True´, includes the categorical covariates contrastive loss in the optimization / backpropagation. Setting this to ´False´ at the beginning of model training allows pretraining using other loss components.

loss_dict: Dictionary containing the loss used for backpropagation (loss_dict[“optim_loss”]), which consists of all loss components used for optimization, the global loss (loss_dict[“global_loss”]), which contains all loss components irrespective of whether they are used for optimization (needed as metric for early stopping and best model saving), as well as all individual loss components that contribute to the global loss.

Use reparameterization trick for latent space normal distribution.

mu (Tensor) – Expected values of the latent space distribution (dim: n_obs, n_gps).

logstd (Tensor) – Log standard deviations of the latent space distribution (dim: n_obs, n_gps).

rep: Reparameterized latent features (dim: n_obs, n_gps).

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'gatv2conv'
```

Example 2 (unknown):
```unknown
'one-hop-norm'
```

Example 3 (unknown):
```unknown
'one-hop-sum'
```

Example 4 (unknown):
```unknown
'one-hop-attention'
```

Example 5 (unknown):
```unknown
'one-hop-norm'
```

Example 6 (unknown):
```unknown
'gene_expr_decoder'
```

Example 7 (unknown):
```unknown
'chrom_access_decoder'
```

Example 8 (unknown):
```unknown
['gene_expr_decoder', 'chrom_access_decoder']
```

Example 9 (unknown):
```unknown
get_active_gp_mask
```

Example 10 (unknown):
```unknown
get_gp_weights
```

Example 11 (unknown):
```unknown
get_latent_representation
```

Example 12 (unknown):
```unknown
get_omics_decoder_outputs
```

Example 13 (unknown):
```unknown
load_and_expand_state_dict
```

Example 14 (unknown):
```unknown
log_module_hyperparams_to_mlflow
```

Example 15 (unknown):
```unknown
reparameterize
```

Example 16 (unknown):
```unknown
'sum+nzmeans'
```

Example 17 (unknown):
```unknown
'nzmedians'
```

Example 18 (unknown):
```unknown
'sum+nzmedians'
```

Example 19 (unknown):
```unknown
'sum+nzmeans'
```

Example 20 (unknown):
```unknown
['features_idx_dict_', 'gene_peaks_mask_']
```

---

## nichecompass.benchmarking.compute_benchmarking_metrics — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_benchmarking_metrics.html

**Contents:**
- nichecompass.benchmarking.compute_benchmarking_metrics

Compute all specified benchmarking metrics.

adata (AnnData) – AnnData object to run the benchmarks for.

metrics (list (default: ['cas', 'mlami', 'clisis', 'gcs', 'cnmi', 'nasw', 'basw', 'blisi', 'kbet', 'pcr'])) – List of metrics which will be computed.

cell_type_key (str (default: 'cell_type')) – Key under which the cell type annotations are stored in ´adata.obs´.

spatial_key (str (default: 'spatial')) – Key under which the spatial coordinates are stored in ´adata.obsm´.

latent_key (str (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

pcr_X_pre (Optional[array] (default: None)) – The unintegrated feature space for the computation of the pcr metric. If None, computes PCA on the raw counts stored in ´adata.X´.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

mlflow_experiment_id (Optional[str] (default: None)) – ID of the Mlflow experiment used for tracking metrics.

benchmarking_dict: Dictionary containing the calculated benchmarking metrics.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
['cas', 'mlami', 'clisis', 'gcs', 'cnmi', 'nasw', 'basw', 'blisi', 'kbet', 'pcr']
```

Example 2 (unknown):
```unknown
'cell_type'
```

Example 3 (unknown):
```unknown
'nichecompass_latent'
```

---

## nichecompass.data.edge_level_split — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.edge_level_split.html

**Contents:**
- nichecompass.data.edge_level_split

Split a PyG Data object into training, validation and test PyG Data objects using an edge-level split. The training split does not include edges in the validation and test splits and the validation split does not include edges in the test split. However, nodes will not be split and all node features will be accessible from all splits.

Check https://github.com/pyg-team/pytorch_geometric/issues/3668 for more context how RandomLinkSplit works.

data (Data) – PyG Data object to be split.

edge_label_adj (Optional[csr_matrix]) – Adjacency matrix which contains edges for edge reconstruction. If ´None´, uses the ‘normal’ adjacency matrix used for message passing.

val_ratio (float (default: 0.1)) – Ratio of edges to be included in the validation split.

test_ratio (float (default: 0.0)) – Ratio of edges to be included in the test split.

is_undirected (bool (default: True)) – If ´True´, the graph is assumed to be undirected, and positive and negative samples will not leak (reverse) edge connectivity across different splits. This is set to ´False´, as there is an issue with replication of self loops.

neg_sampling_ratio (float (default: 0.0)) – Ratio of negative sampling. This should be set to 0 if negative sampling is done by the dataloader.

Tuple[Data, Data, Data]

train_data:Training PyG Data object. val_data:Validation PyG Data object. test_data:Test PyG Data object.

Training PyG Data object.

Validation PyG Data object.

Test PyG Data object.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.get_unique_genes_from_gp_dict — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.get_unique_genes_from_gp_dict.html

**Contents:**
- nichecompass.utils.get_unique_genes_from_gp_dict

Return all unique genes of a gene program dictionary.

gp_dict (dict) – The gene program dictionary from which to retrieve the unique genes.

retrieved_gene_entities (list (default: ['sources', 'targets'])) – A list that contains all gene entities (“sources”, “targets”) for which unique genes of the gene program dictionary should be retrieved.

retrieved_gene_categories (Optional[list] (default: None)) – A list that contains all gene categories for which unique genes of the gene program dictionary should be retrieved. If None, all gene categories are included.

unique_genes: A list of unique genes used in the gene program dictionary.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
['sources', 'targets']
```

---

## nichecompass.benchmarking.compute_nasw — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_nasw.html

**Contents:**
- nichecompass.benchmarking.compute_nasw

Compute the Niche Average Silhouette Width (NASW). The NASW ranges between ‘0’ and ‘1’ with higher values indicating more distinct and compact clusters in the latent feature space. To compute the NASW, Leiden clusterings with different resolutions are computed for the latent nearest neighbor graph. The NASW for all clustering resolutions is computed and the average value is returned as metric for clusterability.

If existent, uses a precomputed latent nearest neighbor graph stored in ´adata.obsp[latent_knng_key + ‘_connectivities’]´. Alternatively, computes it on the fly using ´latent_key´ and ´n_neighbors´, and stores it in ´adata.obsp[latent_knng_key + ‘_connectivities’]´.

adata (AnnData) – AnnData object with a precomputed latent nearest neighbor graph stored in ´adata.obsp[latent_knng_key + ‘_connectivities’]´ or the latent representation from a model stored in ´adata.obsm[latent_key]´.

latent_knng_key (str (default: 'nichecompass_latent_knng')) – Key under which the latent nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

latent_key (Optional[str] (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

n_neighbors (Optional[int] (default: 15)) – Number of neighbors used for the construction of the latent nearest neighbor graph from the latent representation from a model in case they are constructed.

min_res (float (default: 0.1)) – Minimum resolution for Leiden clustering.

max_res (float (default: 1.0)) – Maximum resolution for Leiden clustering.

res_num (int (default: 3)) – Number of linearly spaced Leiden resolutions between ´min_res´ and ´max_res´ for which Leiden clusterings will be computed.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

nasw: Average NASW across all clustering resolutions.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'nichecompass_latent_knng'
```

Example 2 (unknown):
```unknown
'nichecompass_latent'
```

---

## Developer — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/developer.html

**Contents:**
- Developer
- Benchmarking
- Data
- Models
- Modules
- NN
- Train

benchmarking.utils.compute_knn_graph_connectivities_and_distances(adata)

Compute approximate k-nearest-neighbors graph.

data.initialize_dataloaders(node_masked_data)

Initialize edge-level and node-level training and validation dataloaders.

data.edge_level_split(data, edge_label_adj)

Split a PyG Data object into training, validation and test PyG Data objects using an edge-level split.

data.node_level_split_mask(data[, ...])

Split data on node-level into training, validation and test sets by adding node-level masks (train_mask, val_mask, test_mask) to the PyG Data object.

data.prepare_data(adata, ...[, adata_atac, ...])

Prepare data for model training including edge-level and node-level train, validation, and test splits.

data.SpatialAnnTorchDataset(adata, ...[, ...])

Spatially annotated torch dataset class to extract node features, node labels, adjacency matrix and edge indices in a standardized format from an AnnData object.

models.utils.load_saved_files(dir_path, ...)

Helper to load saved model files.

models.utils.validate_var_names(adata, ...)

Helper to validate variable names.

models.utils.initialize_model(cls, adata, ...)

Helper to initialize a model.

modules.VGPGAE(n_input, n_fc_layers_encoder, ...)

Variational Gene Program Graph Autoencoder class.

modules.VGAEModuleMixin()

VGAE module mix in class containing universal VGAE module functionalities.

modules.BaseModuleMixin()

Base module mix in class containing universal module functionalities.

modules.compute_cat_covariates_contrastive_loss(...)

Compute categorical covariates contrastive weighted binary cross entropy loss with logits.

modules.compute_edge_recon_loss(...[, edge_incl])

Compute edge reconstruction weighted binary cross entropy loss with logits using ground truth edge labels and predicted edge logits.

modules.compute_gp_group_lasso_reg_loss(model)

Compute group lasso regularization loss for the masked decoder layer weights to enforce gene program sparsity (each gene program is a group; groups are normalized by the number of non-masked weights per group).

modules.compute_gp_l1_reg_loss(model, gp_type)

Compute L1 regularization loss for the rna decoder weights of gene programs of the type ´gp_type´ to encourage gene sparsity of those gene programs.

modules.compute_kl_reg_loss(mu, logstd)

Compute Kullback-Leibler divergence as per Kingma, D.

modules.compute_omics_recon_nb_loss(x, mu, theta)

Compute omics reconstruction loss according to a negative binomial model, which is often used to model omics count data such as scRNA-seq or scATAC-seq data.

nn.OneHopAttentionNodeLabelAggregator(...[, ...])

One-hop Attention Node Label Aggregator class that uses a weighted sum of the omics features of a node's 1-hop neighbors to build an aggregated neighbor omics feature vector for a node.

nn.OneHopGCNNormNodeLabelAggregator(modality)

One-hop GCN Norm Node Label Aggregator class that uses a symmetrically normalized sum of the omics feature vector of a node's 1-hop neighbors to build an aggregated neighbor omics feature vector for a node.

nn.OneHopSumNodeLabelAggregator(modality)

One-hop Sum Node Label Aggregator class that sums up the omics features of a node's 1-hop neighbors to build an aggregated neighbor omics feature vector for a node.

nn.CosineSimGraphDecoder([dropout_rate])

Cosine similarity graph decoder class.

nn.FCOmicsFeatureDecoder(modality, entity, ...)

Fully connected omics feature decoder class.

nn.MaskedOmicsFeatureDecoder(modality, ...)

Masked omics feature decoder class.

nn.Encoder(n_input, ...[, n_addon_latent, ...])

nn.MaskedLinear(n_input, n_output, mask[, bias])

nn.AddOnMaskedLayer(n_input, n_output, mask, ...)

Add-on masked layer class.

train.Trainer(adata, model[, adata_atac, ...])

train.eval_metrics(edge_recon_probs, edge_labels)

Get the evaluation metrics for a (balanced) sample of positive and negative edges and a sample of nodes.

train.plot_eval_metrics(eval_dict)

Plot evaluation metrics.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
benchmarking.utils.compute_knn_graph_connectivities_and_distances
```

Example 2 (unknown):
```unknown
data.initialize_dataloaders
```

Example 3 (unknown):
```unknown
data.edge_level_split
```

Example 4 (unknown):
```unknown
data.node_level_split_mask
```

Example 5 (unknown):
```unknown
data.prepare_data
```

Example 6 (unknown):
```unknown
data.SpatialAnnTorchDataset
```

Example 7 (unknown):
```unknown
models.utils.load_saved_files
```

Example 8 (unknown):
```unknown
models.utils.validate_var_names
```

Example 9 (unknown):
```unknown
models.utils.initialize_model
```

Example 10 (unknown):
```unknown
modules.VGPGAE
```

Example 11 (unknown):
```unknown
modules.VGAEModuleMixin
```

Example 12 (unknown):
```unknown
modules.BaseModuleMixin
```

Example 13 (unknown):
```unknown
modules.compute_cat_covariates_contrastive_loss
```

Example 14 (unknown):
```unknown
modules.compute_edge_recon_loss
```

Example 15 (unknown):
```unknown
modules.compute_gp_group_lasso_reg_loss
```

Example 16 (unknown):
```unknown
modules.compute_gp_l1_reg_loss
```

Example 17 (unknown):
```unknown
modules.compute_kl_reg_loss
```

Example 18 (unknown):
```unknown
modules.compute_omics_recon_nb_loss
```

Example 19 (unknown):
```unknown
nn.OneHopAttentionNodeLabelAggregator
```

Example 20 (unknown):
```unknown
nn.OneHopGCNNormNodeLabelAggregator
```

Example 21 (unknown):
```unknown
nn.OneHopSumNodeLabelAggregator
```

Example 22 (unknown):
```unknown
nn.CosineSimGraphDecoder
```

Example 23 (unknown):
```unknown
nn.FCOmicsFeatureDecoder
```

Example 24 (unknown):
```unknown
nn.MaskedOmicsFeatureDecoder
```

Example 25 (unknown):
```unknown
nn.MaskedLinear
```

Example 26 (unknown):
```unknown
nn.AddOnMaskedLayer
```

Example 27 (unknown):
```unknown
train.Trainer
```

Example 28 (unknown):
```unknown
train.eval_metrics
```

Example 29 (unknown):
```unknown
train.plot_eval_metrics
```

---

## API — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/index.html

**Contents:**
- API

Import NicheCompass as:

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (python):
```python
import nichecompass
```

---

## nichecompass.utils.generate_multimodal_mapping_dict — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.generate_multimodal_mapping_dict.html

**Contents:**
- nichecompass.utils.generate_multimodal_mapping_dict

Build a mapping dict to map peaks to genes based on chromosomal bp position overlaps.

Parts of the implementation are adapted from Cao, Z.-J. & Gao, G. Multi-omics single-cell data integration and regulatory inference with graph-linked embedding. Nat. Biotechnol. 40, 1458–1466 (2022) -> https://github.com/gao-lab/GLUE/blob/master/scglue/genomics.py#L473; 14.04.23.

adata (AnnData) – AnnData rna object with genes as features.

adata_atac (AnnData) – AnnData atac object with peaks as features.

gene_region (Literal['combined', 'promoter', 'gene_body'] (default: 'combined')) – Defines what should be considered to determine the bp positions for genes. Allowed values are ´gene_body´, ´promoter´, or ´combined´.

promoter_len (int (default: 2000)) – Defines the length of gene promoters (bp upstream of TSS).

extend_range (int (default: 0)) – Maximum extended bidirectional range in bps beyond overlap for peaks and genes to be mapped (an edge to be created in the mapping graph).

extend_fn (Optional[Callable[[int], float]] (default: None)) – Distance-decreasing weight function for the extended regions (edges will have a weight lower than 1, but for now this is ignored).

uppercase (bool (default: True)) – Convert genes to upper case in the returned mapping dict.

multimodal_mapping_dict: Dictionary that maps genes to atac omics features (peaks).

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'gene_body'
```

---

## nichecompass.data.initialize_dataloaders — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.initialize_dataloaders.html

**Contents:**
- nichecompass.data.initialize_dataloaders

Initialize edge-level and node-level training and validation dataloaders.

node_masked_data (Data) – PyG Data object with node-level split masks.

edge_train_data (Optional[Data] (default: None)) – PyG Data object containing the edge-level training set.

edge_val_data (Optional[Data] (default: None)) – PyG Data object containing the edge-level validation set.

edge_batch_size (Optional[int] (default: 64)) – Batch size for the edge-level dataloaders.

node_batch_size (int (default: 64)) – Batch size for the node-level dataloaders.

n_direct_neighbors (int (default: -1)) – Number of sampled direct neighbors of the current batch nodes to be included in the batch. Defaults to ´-1´, which means to include all direct neighbors.

n_hops (int (default: 1)) – Number of neighbor hops / levels for neighbor sampling of nodes to be included in the current batch. E.g. ´2´ means to not only include sampled direct neighbors of current batch nodes but also sampled neighbors of the direct neighbors.

shuffle (bool (default: True)) – If True, shuffle the dataloaders.

edges_directed (bool (default: False)) – If False, both symmetric edge index pairs are included in the same edge-level batch (1 edge has 2 symmetric edge index pairs).

neg_edge_sampling_ratio (float (default: 1.0)) – Negative sampling ratio of edges. This is currently implemented in an approximate way, i.e. negative edges may contain false negatives.

loader_dict: Dictionary containing training and validation PyG LinkNeighborLoader (for edge reconstruction) and NeighborLoader (for gene expression reconstruction) objects.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.data.node_level_split_mask — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.node_level_split_mask.html

**Contents:**
- nichecompass.data.node_level_split_mask

Split data on node-level into training, validation and test sets by adding node-level masks (train_mask, val_mask, test_mask) to the PyG Data object.

data (Data) – PyG Data object to be split.

val_ratio (float (default: 0.1)) – Ratio of nodes to be included in the validation split.

test_ratio (float (default: 0.0)) – Ratio of nodes to be included in the test split.

split_key (str (default: 'x')) – The attribute key of the PyG Data object that holds the ground truth labels. Only nodes in which the key is present will be split.

data: PyG Data object with ´train_mask´, ´val_mask´ and ´test_mask´ attributes added.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.extract_gp_dict_from_collectri_tf_network — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.extract_gp_dict_from_collectri_tf_network.html

**Contents:**
- nichecompass.utils.extract_gp_dict_from_collectri_tf_network

Retrieve 1072 mouse or 1186 human transcription factor (TF) target gene gene programs from CollecTRI via decoupler. CollecTRI is a comprehensive resource containing a curated collection of TFs and their transcriptional targets compiled from 12 different resources. This collection provides an increased coverage of transcription factors and a superior performance in identifying perturbed TFs compared to the DoRothEA network and other literature based GRNs see https://decoupler-py.readthedocs.io/en/latest/notebooks/dorothea.html).

species (Literal['mouse', 'human']) – Species for which the gene programs will be extracted.

load_from_disk (bool (default: False)) – If ´True´, the CollecTRI TF network will be loaded from disk instead of from the decoupler library.

save_to_disk (bool (default: False)) – If ´True´, the CollecTRI TF network will additionally be stored on disk. Only applies if ´load_from_disk´ is ´False´.

plot_gp_gene_count_distributions (bool (default: True)) – If ´True´, display the distribution of gene programs per number of source and target genes.

gp_gene_count_distributions_save_path (Optional[str] (default: None)) – Path of the file where the gene program gene count distribution plot will be saved if ´plot_gp_gene_count_distributions´ is ´True´.

gp_dict: Nested dictionary containing the CollecTRI TF target genes gene programs with keys being gene program names and values being dictionaries with keys ´sources´, ´targets´, ´sources_categories´, and ´targets_categories´, where ´sources´ and ´targets´ contain the CollecTRI TFs and target genes, and ´sources_categories´ and ´targets_categories´ contain the categories of all genes (‘tf’ or ‘target_gene’).

© Copyright 2025, Sebastian Birk..

---

## nichecompass.nn.AddOnMaskedLayer — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.AddOnMaskedLayer.html

**Contents:**
- nichecompass.nn.AddOnMaskedLayer
- Methods table
- Methods

Add-on masked layer class.

Parts of the implementation are adapted from https://github.com/theislab/scarches/blob/7980a187294204b5fb5d61364bb76c0b809eb945/scarches/models/expimap/modules.py#L28; 01.10.2022.

n_input (int) – Number of mask input nodes to the add-on masked layer.

n_output (int) – Number of output nodes from the add-on masked layer.

mask (Tensor) – Mask that is used to mask the node connections for mask inputs from the input layer to the output layer.

addon_mask (Tensor) – Mask that is used to mask the node connections for add-on inputs from the input layer to the output layer.

masked_features_idx (List) – Index of input features that are included in the mask.

bias (bool (default: False)) – If ´True´, use a bias for the mask input nodes.

n_addon_input (int (default: 0)) – Number of add-on input nodes to the add-on masked layer.

n_cat_covariates_embed_input (int (default: 0)) – Number of categorical covariates embedding input nodes to the addon masked layer.

activation (Module (default: torch.nn.Softmax)) – Activation function used at the end of the ad-on masked layer.

forward(input[, dynamic_mask])

Forward pass of the add-on masked layer.

Forward pass of the add-on masked layer.

input (Tensor) – Input features to the add-on masked layer. Includes add-on input nodes and categorical covariates embedding input nodes if specified.

dynamic_mask (Optional[Tensor] (default: None)) – Additional optional dynamic mask for the masked layer.

output: Output of the add-on masked layer.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
torch.nn.Softmax
```

---

## nichecompass.nn.CosineSimGraphDecoder — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.CosineSimGraphDecoder.html

**Contents:**
- nichecompass.nn.CosineSimGraphDecoder
- Methods table
- Methods

Cosine similarity graph decoder class.

Takes the concatenated latent feature vectors z of the source and target nodes as input, and calculates the element-wise cosine similarity between source and target nodes to return the reconstructed edge logits.

The sigmoid activation function to compute reconstructed edge probabilities is integrated into the binary cross entropy loss for computational efficiency.

dropout_rate (float (default: 0.0)) – Probability of nodes to be dropped during training.

Forward pass of the cosine similarity graph decoder.

Forward pass of the cosine similarity graph decoder.

z (Tensor) – Concatenated latent feature vector of the source and target nodes (dim: 4 * edge_batch_size x n_gps due to negative edges).

edge_recon_logits: Reconstructed edge logits (dim: 2 * edge_batch_size due to negative edges).

© Copyright 2025, Sebastian Birk..

---

## User — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/user.html

**Contents:**
- User
- Benchmarking
- Data
- Models
- Gene Program Utilities
- Cell-Cell Communication Utilities
- Other Utilities

benchmarking.compute_benchmarking_metrics(adata)

Compute all specified benchmarking metrics.

benchmarking.compute_cas(adata[, ...])

Compute the Cell Type Affinity Similarity (CAS).

benchmarking.compute_clisis(adata[, ...])

Compute the Cell Type Local Inverse Simpson's Index Similarity (CLISIS).

benchmarking.compute_gcs(adata[, batch_key, ...])

Compute the graph connectivity similarity (GCS).

benchmarking.compute_mlami(adata[, ...])

Compute the Maximum Leiden Adjusted Mutual Info (MLAMI).

benchmarking.compute_nasw(adata[, ...])

Compute the Niche Average Silhouette Width (NASW).

data.load_spatial_adata_from_csv(...[, ...])

Create AnnData object from two csv files containing gene expression feature matrix and adjacency matrix respectively.

models.NicheCompass(adata[, adata_atac, ...])

NicheCompass model class.

utils.add_gps_from_gp_dict_to_adata(gp_dict, ...)

Add gene programs defined in a gene program dictionary to an AnnData object.

utils.add_multimodal_mask_to_adata(adata, ...)

Retrieve atac target and source gene program masks from the rna gene program masks stored in ´adata´.

utils.extract_gp_dict_from_collectri_tf_network(species)

Retrieve 1072 mouse or 1186 human transcription factor (TF) target gene gene programs from CollecTRI via decoupler.

utils.extract_gp_dict_from_nichenet_lrt_interactions(species)

Retrieve the NicheNet ligand receptor network and ligand target gene regulatory potential matrix as described in Browaeys, R., Saelens, W.

utils.extract_gp_dict_from_omnipath_lr_interactions(species)

Retrieve 724 human ligand-receptor interactions from OmniPath and extract them into a gene program dictionary.

utils.filter_and_combine_gp_dict_gps(gp_dict)

Filter and combine the gene programs in a gene program dictionary based on overlapping genes.

utils.get_gene_annotations(adata[, ...])

Get genomic annotations including chromosomal bp positions of genes by joining with a GTF file from GENCODE.

utils.generate_multimodal_mapping_dict(...)

Build a mapping dict to map peaks to genes based on chromosomal bp position overlaps.

utils.get_unique_genes_from_gp_dict(gp_dict)

Return all unique genes of a gene program dictionary.

utils.generate_enriched_gp_info_plots(...[, ...])

Generate info plots of enriched gene programs.

utils.compute_communication_gp_network(...)

Compute a network of category aggregated cell-pair communication strengths.

utils.visualize_communication_gp_network(...)

Visualize a communication gp network.

utils.create_new_color_dict(adata, cat_key)

Create a dictionary of color hexcodes for a specified category.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
benchmarking.compute_benchmarking_metrics
```

Example 2 (unknown):
```unknown
benchmarking.compute_cas
```

Example 3 (unknown):
```unknown
benchmarking.compute_clisis
```

Example 4 (unknown):
```unknown
benchmarking.compute_gcs
```

Example 5 (unknown):
```unknown
benchmarking.compute_mlami
```

Example 6 (unknown):
```unknown
benchmarking.compute_nasw
```

Example 7 (python):
```python
data.load_spatial_adata_from_csv
```

Example 8 (unknown):
```unknown
models.NicheCompass
```

Example 9 (python):
```python
utils.add_gps_from_gp_dict_to_adata
```

Example 10 (python):
```python
utils.add_multimodal_mask_to_adata
```

Example 11 (unknown):
```unknown
utils.extract_gp_dict_from_collectri_tf_network
```

Example 12 (unknown):
```unknown
utils.extract_gp_dict_from_nichenet_lrt_interactions
```

Example 13 (unknown):
```unknown
utils.extract_gp_dict_from_omnipath_lr_interactions
```

Example 14 (unknown):
```unknown
utils.filter_and_combine_gp_dict_gps
```

Example 15 (unknown):
```unknown
utils.get_gene_annotations
```

Example 16 (unknown):
```unknown
utils.generate_multimodal_mapping_dict
```

Example 17 (unknown):
```unknown
utils.get_unique_genes_from_gp_dict
```

Example 18 (unknown):
```unknown
utils.generate_enriched_gp_info_plots
```

Example 19 (unknown):
```unknown
utils.compute_communication_gp_network
```

Example 20 (unknown):
```unknown
utils.visualize_communication_gp_network
```

Example 21 (unknown):
```unknown
utils.create_new_color_dict
```

---

## nichecompass.data.load_spatial_adata_from_csv — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.load_spatial_adata_from_csv.html

**Contents:**
- nichecompass.data.load_spatial_adata_from_csv

Create AnnData object from two csv files containing gene expression feature matrix and adjacency matrix respectively. Optionally, a third csv file with cell types can be provided.

counts_file_path (str) – File path of the csv file which contains gene expression feature matrix data.

adj_file_path (str) – File path of the csv file which contains adjacency matrix data.

cell_type_file_path (Optional[str] (default: None)) – File path of the csv file which contains cell type data.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix will be stored in ´adata.obsp´.

cell_type_col (str (default: 'cell_type')) – Column under wich the cell type is stored in the ´cell_type_file´.

cell_type_key (str (default: 'cell_type')) – Key under which the cell types will be stored in ´adata.obs´.

adata: AnnData object with gene expression data stored in ´adata.X´ and sparse adjacency matrix (coo format) stored in ´adata.obps[adj_key]´.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_connectivities'
```

Example 2 (unknown):
```unknown
'cell_type'
```

Example 3 (unknown):
```unknown
'cell_type'
```

---

## nichecompass.utils.add_gps_from_gp_dict_to_adata — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.add_gps_from_gp_dict_to_adata.html

**Contents:**
- nichecompass.utils.add_gps_from_gp_dict_to_adata

Add gene programs defined in a gene program dictionary to an AnnData object. This is done by converting the gene program lists of gene program target and source genes to binary masks and aligning the masks with genes for which gene expression is available in the AnnData object.

Parts of the implementation are inspired by https://github.com/theislab/scarches/blob/master/scarches/utils/annotations.py#L5 (01.10.2022).

gp_dict (dict) – Nested dictionary containing the gene programs with keys being gene program names and values being dictionaries with keys ´targets´ and ´sources´, where ´targets´ contains a list of the names of genes in the gene program for the reconstruction of the gene expression of the node itself (receiving node) and ´sources´ contains a list of the names of genes in the gene program for the reconstruction of the gene expression of the node’s neighbors (transmitting nodes).

adata (AnnData) – AnnData object to which the gene programs will be added.

genes_uppercase (bool (default: True)) – If True, convert the gene names in the adata and in the gene program dictionary to uppercase for comparison.

gp_targets_mask_key (str (default: 'nichecompass_gp_targets')) – Key in ´adata.varm´ where the binary gene program mask for target genes of a gene program will be stored (target genes are used for the reconstruction of the gene expression of the node itself (receiving node )).

gp_sources_mask_key (str (default: 'nichecompass_gp_sources')) – Key in ´adata.varm´ where the binary gene program mask for source genes of a gene program will be stored (source genes are used for the reconstruction of the gene expression of the node’s neighbors (transmitting nodes)).

gp_names_key (str (default: 'nichecompass_gp_names')) – Key in ´adata.uns´ where the gene program names will be stored.

source_genes_idx_key (str (default: 'nichecompass_source_genes_idx')) – Key in ´adata.uns´ where the index of the source genes that are in the gene program mask will be stored.

target_genes_idx_key (str (default: 'nichecompass_target_genes_idx')) – Key in ´adata.uns´ where the index of the target genes that are in the gene program mask will be stored.

genes_idx_key (str (default: 'nichecompass_genes_idx')) – Key in ´adata.uns´ where the index of a concatenated vector of target and source genes that are in the gene program masks will be stored.

min_genes_per_gp (int (default: 1)) – Minimum number of genes in a gene program inluding both target and source genes that need to be available in the adata (gene expression has been probed) for a gene program not to be discarded.

min_source_genes_per_gp (int (default: 0)) – Minimum number of source genes in a gene program that need to be available in the adata (gene expression has been probed) for a gene program not to be discarded.

min_target_genes_per_gp (int (default: 0)) – Minimum number of target genes in a gene program that need to be available in the adata (gene expression has been probed) for a gene program not to be discarded.

max_genes_per_gp (Optional[int] (default: None)) – Maximum number of genes in a gene program inluding both target and source genes that can be available in the adata (gene expression has been probed) for a gene program not to be discarded.

max_source_genes_per_gp (Optional[int] (default: None)) – Maximum number of source genes in a gene program that can be available in the adata (gene expression has been probed) for a gene program not to be discarded.

max_target_genes_per_gp (Optional[int] (default: None)) – Maximum number of target genes in a gene program that can be available in the adata (gene expression has been probed) for a gene program not to be discarded.

filter_genes_not_in_masks (bool (default: False)) – If ´True´, remove the genes that are not in the gp masks from the adata object.

add_fc_gps_instead_of_gp_dict_gps (bool (default: False)) – Note: this parameter is just used for ablation studies. If ´True´, ignores the gene programs from the gp dict and instead creates a mask of fully-connected gene programs (same amount as gps in the gp dict).

plot_gp_gene_count_distributions (bool (default: False)) – If ´True´, display the distribution of gene programs per number of source and target genes.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'nichecompass_gp_targets'
```

Example 2 (unknown):
```unknown
'nichecompass_gp_sources'
```

Example 3 (unknown):
```unknown
'nichecompass_gp_names'
```

Example 4 (unknown):
```unknown
'nichecompass_source_genes_idx'
```

Example 5 (unknown):
```unknown
'nichecompass_target_genes_idx'
```

Example 6 (unknown):
```unknown
'nichecompass_genes_idx'
```

---

## nichecompass.benchmarking.compute_mlami — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_mlami.html

**Contents:**
- nichecompass.benchmarking.compute_mlami

Compute the Maximum Leiden Adjusted Mutual Info (MLAMI). The MLAMI ranges between ‘0’ and ‘1’ with higher values indicating that the latent feature space more accurately preserves global spatial organization from the spatial (ground truth) feature space. To compute the MLAMI, Leiden clusterings with different resolutions are computed for both nearest neighbor graphs. The Adjusted Mutual Info (AMI) between all clustering resolution pairs is computed to quantify cluster overlap and the maximum value is returned as metric for spatial organization preservation.

If a ´batch_key´ is provided, the MLAMI will be computed on each batch separately (with latent Leiden clusters computed on the integrated latent space), and the average across all batches is returned.

If existent, uses precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´. Alternatively, computes them on the fly using ´spatial_key´, ´latent_key´ and ´n_neighbors´, and stores them in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ respectively.

adata (AnnData) – AnnData object with precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ or spatial coordinates stored in ´adata.obsm[spatial_key]´ and the latent representation from a model stored in ´adata.obsm[latent_key]´.

batch_key (Optional[str] (default: None)) – Key under which the batches are stored in ´adata.obs´. If ´None´, the adata is assumed to only have one unique batch.

spatial_knng_key (str (default: 'spatial_knng')) – Key under which the spatial nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

latent_knng_key (str (default: 'nichecompass_latent_knng')) – Key under which the latent nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

spatial_key (Optional[str] (default: 'spatial')) – Key under which the spatial coordinates are stored in ´adata.obsm´.

latent_key (Optional[str] (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

n_neighbors (Optional[int] (default: 15)) – Number of neighbors used for the construction of the nearest neighbor graphs from the spatial coordinates and the latent representation from a model in case they are constructed.

min_res (float (default: 0.1)) – Minimum resolution for Leiden clustering.

max_res (float (default: 1.0)) – Maximum resolution for Leiden clustering.

res_num (int (default: 3)) – Number of linearly spaced Leiden resolutions between ´min_res´ and ´max_res´ for which Leiden clusterings will be computed.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

mlami: MLAMI between all clustering resolution pairs.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_knng'
```

Example 2 (unknown):
```unknown
'nichecompass_latent_knng'
```

Example 3 (unknown):
```unknown
'nichecompass_latent'
```

---

## nichecompass.models.utils.validate_var_names — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.models.utils.validate_var_names.html

**Contents:**
- nichecompass.models.utils.validate_var_names

Helper to validate variable names.

Parts of the implementation are adapted from https://github.com/scverse/scvi-tools/blob/master/scvi/model/base/_utils.py#L141 (01.10.2022)

source_var_names (str) – Variables names against which to validate.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.visualize_communication_gp_network — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.visualize_communication_gp_network.html

**Contents:**
- nichecompass.utils.visualize_communication_gp_network

Visualize a communication gp network.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.compute_communication_gp_network — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.compute_communication_gp_network.html

**Contents:**
- nichecompass.utils.compute_communication_gp_network

Compute a network of category aggregated cell-pair communication strengths.

First, compute cell-cell communication potential scores for each cell. Then dot product them and take into account neighborhoods to compute cell-pair communication strengths. Then, normalize cell-pair communication strengths.

gp_list (list) – List of GPs for which the cell-pair communication strengths are computed.

model (NicheCompass) – A trained NicheCompass model.

group_key (str (default: 'niche')) – Key in ´adata.obs´ where the groups are stored over which the cell-pair communication strengths will be aggregated.

filter_key (Optional[str] (default: None)) – Key in ´adata.obs´ that contains the category for which the results are filtered.

filter_cat (Optional[str] (default: None)) – Category for which the results are filtered.

n_neighbors (int (default: 90)) – Number of neighbors for the gp-specific neighborhood graph.

network_df: A pandas dataframe with aggregated, normalized cell-pair communication strengths.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
NicheCompass
```

---

## nichecompass.nn.MaskedOmicsFeatureDecoder — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.MaskedOmicsFeatureDecoder.html

**Contents:**
- nichecompass.nn.MaskedOmicsFeatureDecoder
- Methods table
- Methods

Masked omics feature decoder class.

Takes the latent space features z (gp scores) as input, and has a masked layer to decode the parameters of the underlying omics feature distributions.

modality (Literal['rna', 'atac']) – Omics modality that is decoded. Can be either rna or atac.

entity (Literal['target', 'source']) – Entity that is decoded. Can be either target or source.

n_prior_gp_input (int) – Number of maskable prior gp input nodes to the decoder (maskable latent space dimensionality).

n_addon_gp_input (int) – Number of non-maskable add-on gp input nodes to the decoder ( non-maskable latent space dimensionality).

n_cat_covariates_embed_input (int) – Number of categorical covariates embedding input nodes to the decoder (categorical covariates embedding dimensionality).

n_output (int) – Number of output nodes from the decoder (number of omics features).

mask (Tensor) – Mask that determines which masked input nodes / prior gp latent features z can contribute to the reconstruction of which omics features.

addon_mask (Tensor) – Mask that determines which add-on input nodes / add-on gp latent features z can contribute to the reconstruction of which omics features.

masked_features_idx (List) – Index of omics features that are included in the mask.

recon_loss (Literal['nb']) – The loss used for omics reconstruction. If nb, uses a negative binomial loss.

forward(z, log_library_size[, ...])

Forward pass of the masked omics feature decoder.

Forward pass of the masked omics feature decoder.

z (Tensor) – Tensor containing the latent space features.

log_library_size (Tensor) – Tensor containing the omics feature log library size of the nodes.

dynamic_mask (Optional[Tensor] (default: None)) – Dynamic mask that can change in each forward pass. Is used for atac modality: if a gene is removed by regularization in the rna decoder (its weight is set to 0), the corresponding peaks will be marked as 0 in the dynamic_mask.

cat_covariates_embed (Optional[Tensor] (default: None)) – Tensor containing the categorical covariates embedding (all categorical covariates embeddings concatenated into one embedding).

nb_means: The mean parameters of the negative binomial distribution.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
dynamic_mask
```

---

## nichecompass.models.utils.load_saved_files — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.models.utils.load_saved_files.html

**Contents:**
- nichecompass.models.utils.load_saved_files

Helper to load saved model files.

Parts of the implementation are adapted from https://github.com/scverse/scvi-tools/blob/master/scvi/model/base/_utils.py#L55 (01.10.2022)

dir_path (str) – Path where the saved model files are stored.

load_adata (bool) – If True, also load the stored AnnData object.

adata_file_name (str (default: 'adata.h5ad')) – File name under which the AnnData object is saved.

load_adata_atac (bool (default: False)) – If True, also load the stored ATAC AnnData object.

adata_atac_file_name (str (default: 'adata_atac.h5ad')) – File name under which the ATAC AnnData object is saved.

map_location (Optional[Literal['cpu', 'cuda']] (default: None)) – Memory location where to map the model files to.

Tuple[OrderedDict, dict, ndarray, AnnData]

model_state_dict:The stored model state dict. var_names:The stored variable names. attr_dict:The stored attributes. adata:The stored AnnData object. adata_atac:The stored ATAC AnnData object.

The stored model state dict.

The stored variable names.

The stored attributes.

The stored AnnData object.

The stored ATAC AnnData object.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (python):
```python
'adata.h5ad'
```

Example 2 (python):
```python
'adata_atac.h5ad'
```

Example 3 (unknown):
```unknown
OrderedDict
```

---

## nichecompass.modules.compute_cat_covariates_contrastive_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_cat_covariates_contrastive_loss.html

**Contents:**
- nichecompass.modules.compute_cat_covariates_contrastive_loss

Compute categorical covariates contrastive weighted binary cross entropy loss with logits. The loss is computed for each categorical covariate separately and added up. Sampled edges with nodes from different categories whose edge reconstruction logits are among the top (´contrastive_logits_pos_ratio´ * 100)% logits are considered positive examples for a specific categorical covariate. Sampled edges with nodes from different categories whose edge reconstruction logits are among the bottom (´contrastive_logits_neg_ratio´ * 100)% logits are considered negative examples.

edge_recon_logits (Tensor) – Predicted edge reconstruction logits for both positive and negative sampled edges (dim: 2 * edge_batch_size).

edge_recon_labels (Tensor) – Edge ground truth labels for both positive and negative sampled edges (dim: 2 * edge_batch_size).

edge_same_cat_covariates_cat (Optional[List[Tensor]] (default: None)) – List of boolean tensors indicating whether the edge node pair has the same categorical covariate category for each categorical covariate respectively, and for both positive and negative sampled edges (dim of tensors: 2 * edge_batch_size).

contrastive_logits_pos_ratio (float (default: 0.0)) – Ratio for determining the logits threshold of positive contrastive examples of node pairs from different categories. The top (´contrastive_logits_pos_ratio´ * 100)% logits of node pairs from different categories serve as positive labels for the contrastive loss.

contrastive_logits_neg_ratio (float (default: 0.0)) – Ratio for determining the logits threshold of negative contrastive examples of node pairs from different categories. The bottom (´contrastive_logits_neg_ratio´ * 100)% logits of node pairs from different categories serve as negative labels for the contrastive loss.

cat_covariates_contrastive_loss: Categorical covariates contrastive binary cross entropy loss (calculated from logits for numerical stability in backpropagation, and summed up over all categorical covariates).

© Copyright 2025, Sebastian Birk..

---

## nichecompass.data.SpatialAnnTorchDataset — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.SpatialAnnTorchDataset.html

**Contents:**
- nichecompass.data.SpatialAnnTorchDataset
- Methods table
- Methods

Spatially annotated torch dataset class to extract node features, node labels, adjacency matrix and edge indices in a standardized format from an AnnData object.

adata (AnnData) – AnnData object with counts stored in ´adata.layers[counts_key]´ or ´adata.X´ depending on ´counts_key´, and sparse adjacency matrix stored in ´adata.obsp[adj_key]´.

adata_atac (Optional[AnnData] (default: None)) – Additional optional AnnData object with paired spatial ATAC data.

cat_covariates_label_encoders (List[dict]) – List of categorical covariates label encoders from the model (label encoding indeces need to be aligned with the ones from the model to get the correct categorical covariates embeddings).

counts_key (Optional[str] (default: 'counts')) – Key under which the counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

self_loops (bool (default: True)) – If ´True´, add self loops to the adjacency matrix to model autocrine communication.

cat_covariates_keys (Optional[str] (default: None)) – Keys under which the categorical covariates are stored in ´adata.obs´.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_connectivities'
```

---

## nichecompass.train.plot_eval_metrics — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.train.plot_eval_metrics.html

**Contents:**
- nichecompass.train.plot_eval_metrics

Plot evaluation metrics.

eval_dict (dict) – Dictionary containing the eval metric scores to be plotted.

fig: Matplotlib figure containing a plot of the evaluation metrics.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.models.NicheCompass — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.models.NicheCompass.html

**Contents:**
- nichecompass.models.NicheCompass
- Methods table
- Methods
  - Returns:
  - Parameters:
  - Returns:

NicheCompass model class.

adata (AnnData) – AnnData object with gene expression raw counts stored in ´adata.layers[counts_key]´ or ´adata.X´, depending on ´counts_key´, sparse adjacency matrix stored in ´adata.obsp[adj_key]´, gene program names stored in ´adata.uns[gp_names_key]´, and binary gene program targets and sources masks stored in ´adata.varm[gp_targets_mask_key]´ and ´adata.varm[gp_sources_mask_key]´ respectively.

adata_atac (Optional[AnnData] (default: None)) – Optional AnnData object with paired spatial chromatin accessibility raw counts stored in ´adata_atac.X´, and sparse boolean chromatin accessibility targets and sources masks stored in ´adata_atac.varm[ca_targets_mask_key]´ and ´adata_atac.varm[ca_sources_mask_key]´ respectively.

counts_key (Optional[str] (default: 'counts')) – Key under which the gene expression raw counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

gp_names_key (str (default: 'nichecompass_gp_names')) – Key under which the gene program names are stored in ´adata.uns´.

active_gp_names_key (str (default: 'nichecompass_active_gp_names')) – Key under which the active gene program names will be stored in ´adata.uns´.

gp_targets_mask_key (str (default: 'nichecompass_gp_targets')) – Key under which the gene program targets mask is stored in ´adata.varm´.

gp_sources_mask_key (str (default: 'nichecompass_gp_sources')) – Key under which the gene program sources mask is stored in ´adata.varm´.

ca_targets_mask_key (Optional[str] (default: 'nichecompass_ca_targets')) – Key under which the chromatin accessibility targets mask is stored in ´adata_atac.varm´.

ca_sources_mask_key (Optional[str] (default: 'nichecompass_ca_sources')) – Key under which the chromatin accessibility sources mask is stored in ´adata_atac.varm´.

latent_key (str (default: 'nichecompass_latent')) – Key under which the latent / gene program representation of active gene programs will be stored in ´adata.obsm´ after model training.

cat_covariates_keys (Optional[List[str]] (default: None)) – Keys under which the categorical covariates are stored in ´adata.obs´.

cat_covariates_no_edges (Optional[List[bool]] (default: None)) – List of booleans that indicate whether there can be edges between different categories of the categorical covariates. If this is ´True´ for a specific categorical covariate, this covariate will be excluded from the edge reconstruction loss.

cat_covariates_embeds_keys (Optional[List[str]] (default: None)) – Keys under which the categorical covariates embeddings will be stored in ´adata.uns´.

cat_covariates_embeds_injection (Optional[List[Literal['encoder', 'gene_expr_decoder', 'chrom_access_decoder']]] (default: ['gene_expr_decoder', 'chrom_access_decoder'])) – List of VGPGAE modules in which the categorical covariates embeddings are injected.

genes_idx_key (str (default: 'nichecompass_genes_idx')) – Key in ´adata.uns´ where the index of a concatenated vector of target and source genes that are in the gene program masks are stored.

target_genes_idx_key (str (default: 'nichecompass_target_genes_idx')) – Key in ´adata.uns´ where the index of target genes that are in the gene program masks are stored.

source_genes_idx_key (str (default: 'nichecompass_source_genes_idx')) – Key in ´adata.uns´ where the index of source genes that are in the gene program masks are stored.

peaks_idx_key (str (default: 'nichecompass_peaks_idx')) – Key in ´adata_atac.uns´ where the index of a concatenated vector of target and source peaks that are in the chromatin accessibility masks are stored.

target_peaks_idx_key (str (default: 'nichecompass_target_peaks_idx')) – Key in ´adata_atac.uns´ where the index of target peaks that are in the chromatin accessibility masks are stored.

source_peaks_idx_key (str (default: 'nichecompass_source_peaks_idx')) – Key in ´adata_atac.uns´ where the index of source peaks that are in the chromatin accessibility masks are stored.

gene_peaks_mask_key (str (default: 'nichecompass_gene_peaks')) – Key in ´adata.varm´ where the gene peak mapping mask is stored.

recon_adj_key (Optional[str] (default: 'nichecompass_recon_connectivities')) – Key in ´adata.obsp´ where the reconstructed adjacency matrix edge probabilities will be stored.

agg_weights_key (Optional[str] (default: 'nichecompass_agg_weights')) – Key in ´adata.obsp´ where the aggregation weights of the node label aggregator will be stored.

include_edge_recon_loss (bool (default: True)) – If True, includes the edge reconstruction loss in the backpropagation.

include_gene_expr_recon_loss (bool (default: True)) – If True, includes the gene expression reconstruction loss in the backpropagation.

include_chrom_access_recon_loss (Optional[bool] (default: True)) – If True, includes the chromatin accessibility reconstruction loss in the backpropagation.

include_cat_covariates_contrastive_loss (bool (default: False)) – If True, includes the categorical covariates contrastive loss in the backpropagation.

gene_expr_recon_dist (Literal['nb'] (default: 'nb')) – The distribution used for gene expression reconstruction. If nb, uses a negative binomial distribution. If zinb, uses a zero-inflated negative binomial distribution.

log_variational (bool (default: True)) – If ´True´, transforms x by log(x+1) prior to encoding for numerical stability (not for normalization).

node_label_method (Literal['one-hop-sum', 'one-hop-norm', 'one-hop-attention'] (default: 'one-hop-norm')) – Node label method that will be used for omics reconstruction. If ´self´, uses only the input features of the node itself as node labels for omics reconstruction. If ´one-hop-sum´, uses a concatenation of the node’s input features with the sum of the input features of all nodes in the node’s one-hop neighborhood. If ´one-hop-norm´, uses a concatenation of the node`s input features with the node’s one-hop neighbors input features normalized as per Kipf, T. N. & Welling, M. Semi-Supervised Classification with Graph Convolutional Networks. arXiv [cs.LG] (2016). If ´one-hop-attention´, uses a concatenation of the node`s input features with the node’s one-hop neighbors input features weighted by an attention mechanism.

active_gp_thresh_ratio (float (default: 0.01)) – Ratio that determines which gene programs are considered active and are used in the latent representation after model training. All inactive gene programs will be dropped during model training after a determined number of epochs. Aggregations of the absolute values of the gene weights of the gene expression decoder per gene program are calculated. The maximum value, i.e. the value of the gene program with the highest aggregated value will be used as a benchmark and all gene programs whose aggregated value is smaller than ´active_gp_thresh_ratio´ times this maximum value will be set to inactive. If ´==0´, all gene programs will be considered active. More information can be found in ´self.model.get_active_gp_mask()´.

active_gp_type (Literal['mixed', 'separate'] (default: 'separate')) – Type to determine active gene programs. Can be ´mixed´, in which case active gene programs are determined across prior and add-on gene programs jointly or ´separate´ in which case they are determined separately for prior adn add-on gene programs.

n_fc_layers_encoder (int (default: 1)) – Number of fully connected layers in the encoder before message passing layers.

n_layers_encoder (int (default: 1)) – Number of message passing layers in the encoder.

n_hidden_encoder (Optional[int] (default: None)) – Number of nodes in the encoder hidden layers. If ´None´ is determined automatically based on the number of input genes and gene programs.

conv_layer_encoder (Literal['gcnconv', 'gatv2conv'] (default: 'gatv2conv')) – Convolutional layer used as GNN in the encoder.

encoder_n_attention_heads (Optional[int] (default: 4)) – Only relevant if ´conv_layer_encoder == gatv2conv´. Number of attention heads used in the GNN layers of the encoder.

encoder_use_bn (bool (default: False)) – If ´True´, uses a batch normalization layer at the end of the encoder to normalize ´mu´.

dropout_rate_encoder (float (default: 0.0)) – Probability that nodes will be dropped in the encoder during training.

dropout_rate_graph_decoder (float (default: 0.0)) – Probability that nodes will be dropped in the graph decoder during training.

cat_covariates_cats (Optional[List[List]] (default: None)) – List of category lists for each categorical covariate to get the right encoding when used after reloading.

n_addon_gp (int (default: 100)) – Number of addon gene programs (i.e. gene programs that are not included in masks but can be learned de novo).

cat_covariates_embeds_nums (Optional[List[int]] (default: None)) – List of number of embedding nodes for all categorical covariates.

use_cuda_if_available (bool (default: True)) – If True, use cuda if available.

seed (int (default: 0)) – Random seed to get reproducible results.

kwargs – NicheCompass kwargs (to support legacy versions).

add_active_gp_scores_to_obs()

Add the expression of all active gene programs to ´adata.obs´.

compute_gp_gene_importances(selected_gp)

Compute gene importances for the genes of a given gene program.

compute_gp_peak_importances(selected_gp)

Compute peak importances for the peaks of a given gene program.

Get active gene programs based on the gene expression decoder gene weights of gene programs.

get_cat_covariates_embeds()

Get the categorical covariates embeddings.

get_gp_data([selected_gps])

Get the index of selected gene programs as well as their omics decoder weights.

Get summary information of gene programs and return it as a DataFrame.

get_latent_representation([adata, ...])

Get the latent representation / gene program scores from a trained model.

get_neighbor_importances(self[, node_batch_size])

get_omics_decoder_outputs([adata, ...])

Get the omics decoder outputs.

get_recon_edge_probs(self[, ...])

load(dir_path[, adata, adata_atac, ...])

Instantiate a model from saved output.

run_differential_gp_tests(cat_key[, ...])

Run differential gene program tests by comparing gene program / latent scores between a category and specified comparison categories for all categories in ´selected_cats´ (by default all categories in ´adata.obs[cat_key]´).

save(dir_path[, overwrite, save_adata, ...])

Save model to disk (the Trainer optimizer state is not saved).

train([n_epochs, n_epochs_all_gps, ...])

Train the NicheCompass model.

Add the expression of all active gene programs to ´adata.obs´.

Compute gene importances for the genes of a given gene program. Gene importances are determined by the normalized weights of the rna decoders.

selected_gp (str) – Name of the gene program for which the gene importances should be retrieved.

gp_gene_importances_df: Pandas DataFrame containing genes, gene weights, gene importances and an indicator whether the gene belongs to the communication source or target, stored in ´gene_entity´.

Compute peak importances for the peaks of a given gene program. Peak importances are determined by the normalized weights of the atac decoders.

selected_gp (str) – Name of the gene program for which the peak importances should be retrieved.

gp_peak_importances_df: Pandas DataFrame containing peaks, peak weights, peak importances and an indicator whether the peak belongs to the communication source or target, stored in ´peak_entity´.

Get active gene programs based on the gene expression decoder gene weights of gene programs. Active gene programs are gene programs whose absolute gene weights aggregated over all genes are greater than ´self.active_gp_thresh_ratio_´ times the absolute gene weights aggregation of the gene program with the maximum value across all gene programs.

adata – AnnData object to get the active gene programs for. If ´None´, uses the adata object stored in the model instance.

active_gps: Gene program names of active gene programs (dim: n_active_gps,)

Get the categorical covariates embeddings.

: cat_covariates_embeds:

Categorical covariates embeddings.

Get the index of selected gene programs as well as their omics decoder weights.

Tuple[ndarray, ndarray, ndarray]

Names of the selected gene programs for which data should be retrieved.

Index of the selected gene programs (dim: n_selected_gps,)

Gene weights of the rna decoders of the selected gene programs (dim: (2 * n_genes) x n_selected_gps).

Peak weights of the atac decoders of the selected gene programs (dim: (2 * n_peaks) x n_selected_gps).

Get summary information of gene programs and return it as a DataFrame.

gp_summary_df: DataFrame with gene program summary information.

Get the latent representation / gene program scores from a trained model.

adata (Optional[AnnData] (default: None)) – AnnData object to get the latent representation for. If ´None´, uses the adata object stored in the model instance.

counts_key (Optional[str] (default: 'counts')) – Key under which the counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

cat_covariates_keys (Optional[List[str]] (default: None)) – Keys under which the categorical covariates are stored in ´adata.obs´.

only_active_gps (bool (default: True)) – If ´True´, return only the latent representation of active gps.

return_mu_std (bool (default: False)) – If True, return ´mu´ and ´std´ instead of latent features ´z´.

node_batch_size (int (default: 64)) – Batch size used during data loading.

dtype (type (default: <class 'numpy.float64'>)) – Precision to store the latent representations.

Union[ndarray, Tuple[ndarray, ndarray]]

z:Latent space features (dim: n_obs x n_active_gps or n_obs x n_gps). mu:Expected values of the latent posterior (dim: n_obs x n_active_gps or n_obs x n_gps). std:Standard deviations of the latent posterior (dim: n_obs x n_active_gps or n_obs x n_gps).

Latent space features (dim: n_obs x n_active_gps or n_obs x n_gps).

Expected values of the latent posterior (dim: n_obs x n_active_gps or n_obs x n_gps).

Standard deviations of the latent posterior (dim: n_obs x n_active_gps or n_obs x n_gps).

Get the aggregation weights of the node label aggregator. The aggregation weights indicate how much importance each node / observation has attributed to its neighboring nodes / observations for the omics reconstruction tasks. If ´one-hop-attention´ is used as node label method, the mean over all attention heads is used as aggregation weights.

node_batch_size (Optional[int] (default: None)) – Batch size that is used by the node-level dataloader. If ´None´, uses the node batch size used during model training.

agg_weights: A sparse scipy matrix containing the aggregation weights of the node label aggregator (dim: n_obs x n_obs). Row-wise entries will be neighbor importances for each observation. The matrix is not symmetric.

Get the omics decoder outputs.

adata (Optional[AnnData] (default: None)) – AnnData object to get the latent representation for. If ´None´, uses the adata object stored in the model instance.

counts_key – Key under which the counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

cat_covariates_keys – Keys under which the categorical covariates are stored in ´adata.obs´.

only_active_gps (bool (default: True)) – If ´True´, return only the latent representation of active gps.

Union[ndarray, Tuple[ndarray, ndarray]]

output: A dictionary containing the omics decoder outputs.

Get the reconstructed adjacency matrix (or edge probability matrix if ´return_edge_probs == True´ from a trained NicheCompass model.

node_batch_size (int (default: 2048)) – Batch size for batched decoder forward pass to alleviate memory consumption. Only relevant if ´return_edge_probs == False´.

device (Optional[str] (default: None)) – Device where the computation will be executed.

edge_thresh (Optional[float] (default: None)) – Probability threshold above or equal to which edge probabilities lead to a reconstructed edge. If ´None´, ´n_neighbors´ will be used to compute an independent edge threshold for each observation.

n_neighbors (Optional[int] (default: None)) – Number of neighbors used to compute an independent edge threshold for each observation (before the adjacency matrix is made symmetric).Only applies if ´edge_thresh is None´. In some occassions when multiple edges have the same probability, the number of reconstructed edges can slightly deviate from ´n_neighbors´. If ´None´, the number of neighbors in the original (symmetric) spatial graph stored in ´adata.obsp[self.adj_key_]´ are used to compute an independent edge threshold for each observation (in this case the adjacency matrix is not made symmetric).

return_edge_probs (bool (default: False)) – If ´True´, return a matrix of edge probabilities instead of the reconstructed adjacency matrix. This will require a lot of memory as a dense tensor will be returned instead of a sparse matrix.

Union[csr_matrix, Tensor]

adj_recon:Sparse scipy matrix containing reconstructed edges (dim: n_nodes x n_nodes). adj_recon_probs:Tensor containing edge probabilities (dim: n_nodes x n_nodes).

Sparse scipy matrix containing reconstructed edges (dim: n_nodes x n_nodes).

Tensor containing edge probabilities (dim: n_nodes x n_nodes).

Instantiate a model from saved output. Can be used for transfer learning scenarios and to learn de-novo gene programs by adding add-on gene programs and freezing non add-on weights.

dir_path (str) – Path to saved outputs.

adata (Optional[AnnData] (default: None)) – AnnData organized in the same way as data used to train the model. If ´None´, will check for and load adata saved with the model.

adata_atac (Optional[AnnData] (default: None)) – ATAC AnnData organized in the same way as data used to train the model. If ´None´ and ´adata_atac_file_name´ is not ´None´, will check for and load adata_atac saved with the model.

adata_file_name (str (default: 'adata.h5ad')) – File name of the AnnData object to be loaded.

adata_atac_file_name (Optional[str] (default: None)) – File name of the ATAC AnnData object to be loaded.

use_cuda (bool (default: False)) – If True, load model on GPU.

n_addon_gps (int (default: 0)) – Number of (new) add-on gene programs to be added to the model’s architecture.

gp_names_key (Optional[str] (default: None)) – Key under which the gene program names are stored in ´adata.uns´.

unfreeze_all_weights (bool (default: False)) – If True, unfreeze all weights.

unfreeze_addon_gp_weights (bool (default: False)) – If True, unfreeze addon gp weights.

unfreeze_cat_covariates_embedder_weights (bool (default: False)) – If True, unfreeze categorical covariates embedder weights.

model: Model with loaded state dictionaries and, if specified, frozen non add-on weights.

Run differential gene program tests by comparing gene program / latent scores between a category and specified comparison categories for all categories in ´selected_cats´ (by default all categories in ´adata.obs[cat_key]´). Enriched category gene programs are determined through the log Bayes Factor between the hypothesis h0 that the (normalized) gene program / latent scores of observations of the category under consideration (z0) are higher than the (normalized) gene program / latent scores of observations of the comparison categories (z1) versus the alternative hypothesis h1 that the (normalized) gene program / latent scores of observations of the comparison categories (z1) are higher or equal to the (normalized) gene program / latent scores of observations of the category under consideration (z0). The results of the differential tests including the log Bayes Factors for enriched category gene programs are stored in a pandas DataFrame under ´adata.uns[key_added]´. The DataFrame also stores p_h0, the probability that z0 > z1 and p_h1, the probability that z1 >= z0. The rows are ordered by the log Bayes Factor. In addition, the (normalized) gene program / latent scores of enriched gene programs across any of the categories are stored in ´adata.obs´.

Parts of the implementation are adapted from Lotfollahi, M. et al. Biologically informed deep learning to query gene programs in single-cell atlases. Nat. Cell Biol. 25, 337–350 (2023); https://github.com/theislab/scarches/blob/master/scarches/models/expimap/expimap_model.py#L429 (24.11.2022).

cat_key (str) – Key under which the categories and comparison categories are stored in ´adata.obs´.

selected_cats (Union[str, list, None] (default: None)) – List of category labels for which differential tests will be run. If ´None´, uses all category labels from ´adata.obs[cat_key]´.

comparison_cats (Union[str, list] (default: 'rest')) – Categories used as comparison group. If ´rest´, all categories other than the category under consideration are used as comparison group.

selected_gps (Union[str, list, None] (default: None)) – List of gene program names for which differential tests will be run. If ´None´, uses all active gene programs.

n_sample (int (default: 10000)) – Number of observations to be drawn from the category and comparison categories for the log Bayes Factor computation.

log_bayes_factor_thresh (float (default: 2.3)) – Log bayes factor threshold. Category gene programs with a higher absolute score than this threshold are considered enriched.

key_added (str (default: 'nichecompass_differential_gp_test_results')) – Key under which the test results pandas DataFrame is stored in ´adata.uns´.

seed (int (default: 0)) – Random seed for reproducible sampling.

adata (Optional[AnnData] (default: None)) – AnnData object to be used. If ´None´, uses the adata object stored in the model instance.

enriched_gps: Names of enriched gene programs across all categories (duplicate gene programs that appear for multiple catgories are only considered once).

Save model to disk (the Trainer optimizer state is not saved).

dir_path (str) – Path of the directory where the model will be saved.

overwrite (bool (default: False)) – If True, overwrite existing data. If False and directory already exists at dir_path, error will be raised.

save_adata (bool (default: False)) – If True, also saves the AnnData object.

adata_file_name (str (default: 'adata.h5ad')) – File name under which the AnnData object will be saved.

save_adata_atac (bool (default: False)) – If True, also saves the ATAC AnnData object.

adata_atac_file_name (str (default: 'adata_atac.h5ad')) – File name under which the ATAC AnnData object will be saved.

adata_write_kwargs – Kwargs for adata write function.

Train the NicheCompass model.

n_epochs (int (default: 100)) – Number of epochs.

n_epochs_all_gps (int (default: 25)) – Number of epochs during which all gene programs are used for model training. After that only active gene programs are retained.

n_epochs_no_edge_recon (int (default: 0)) – Number of epochs during which the edge reconstruction loss is excluded from backpropagation for pretraining using the other loss components.

n_epochs_no_cat_covariates_contrastive (int (default: 5)) – Number of epochs during which the categorical covariates contrastive loss is excluded from backpropagation for pretraining using the other loss components.

lr (float (default: 0.001)) – Learning rate.

weight_decay (float (default: 0.0)) – Weight decay (L2 penalty).

lambda_edge_recon (Optional[float] (default: 500000.0)) – Lambda (weighting factor) for the edge reconstruction loss. If ´>0´, this will enforce gene programs to be meaningful for edge reconstruction and, hence, to preserve spatial colocalization information.

lambda_gene_expr_recon (float (default: 300.0)) – Lambda (weighting factor) for the gene expression reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct gene expression.

lambda_chrom_access_recon (float (default: 100.0)) – Lambda (weighting factor) for the chromatin accessibility reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct chromatin accessibility.

lambda_cat_covariates_contrastive (float (default: 0.0)) – Lambda (weighting factor) for the categorical covariates contrastive loss. If ´>0´, this will enforce observations with different categorical covariates categories with very similar latent representations to become more similar, and observations with different latent representations to become more different.

contrastive_logits_pos_ratio (float (default: 0.0)) – Ratio for determining the logits threshold of positive contrastive examples of node pairs from different categorical covariates categories. The top (´contrastive_logits_pos_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as positive labels for the contrastive loss.

contrastive_logits_neg_ratio (float (default: 0.0)) – Ratio for determining the logits threshold of negative contrastive examples of node pairs from different categorical covariates categories. The bottom (´contrastive_logits_neg_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as negative labels for the contrastive loss.

lambda_group_lasso (float (default: 0.0)) – Lambda (weighting factor) for the group lasso regularization loss of gene programs. If ´>0´, this will enforce sparsity of gene programs.

lambda_l1_masked (float (default: 0.0)) – Lambda (weighting factor) for the L1 regularization loss of genes in masked gene programs. If ´>0´, this will enforce sparsity of genes in masked gene programs.

l1_targets_categories (Optional[list] (default: ['target_gene'])) – Gene program mask targets categories for which l1 regularization loss will be applied.

l1_sources_categories (Optional[list] (default: None)) – Gene program mask sources categories for which l1 regularization loss will be applied.

lambda_l1_addon (float (default: 30.0)) – Lambda (weighting factor) for the L1 regularization loss of genes in addon gene programs. If ´>0´, this will enforce sparsity of genes in addon gene programs.

edge_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on edge-level. The rest of the data will be used as training set on edge-level.

node_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on node-level. The rest of the data will be used as training set on node-level.

edge_batch_size (int (default: 256)) – Batch size for the edge-level dataloaders.

node_batch_size (Optional[int] (default: None)) – Batch size for the node-level dataloaders. If ´None´, is automatically determined based on ´edge_batch_size´.

mlflow_experiment_id (Optional[str] (default: None)) – ID of the Mlflow experiment used for tracking training parameters and metrics.

retrieve_cat_covariates_embeds (bool (default: False)) – If ´True´, retrieve the categorical covariates embeddings after model training is finished if multiple categorical covariates categories are present.

retrieve_recon_edge_probs (bool (default: False)) – If ´True´, retrieve the reconstructed edge probabilities after model training is finished.

retrieve_agg_weights (bool (default: False)) – If ´True´, retrieve the node label aggregation weights after model training is finished.

use_cuda_if_available (bool (default: True)) – If True, use cuda if available.

n_sampled_neighbors (int (default: -1)) – Number of neighbors that are sampled during model training from the spatial neighborhood graph.

latent_dtype (type (default: <class 'numpy.float64'>)) – Data type for storing the latent representations. Set to np.float16 for really big datasets (>1m observations).

trainer_kwargs – Kwargs for the model Trainer.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_connectivities'
```

Example 2 (unknown):
```unknown
'nichecompass_gp_names'
```

Example 3 (unknown):
```unknown
'nichecompass_active_gp_names'
```

Example 4 (unknown):
```unknown
'nichecompass_gp_targets'
```

Example 5 (unknown):
```unknown
'nichecompass_gp_sources'
```

Example 6 (unknown):
```unknown
'nichecompass_ca_targets'
```

Example 7 (unknown):
```unknown
'nichecompass_ca_sources'
```

Example 8 (unknown):
```unknown
'nichecompass_latent'
```

Example 9 (unknown):
```unknown
'gene_expr_decoder'
```

Example 10 (unknown):
```unknown
'chrom_access_decoder'
```

Example 11 (unknown):
```unknown
['gene_expr_decoder', 'chrom_access_decoder']
```

Example 12 (unknown):
```unknown
'nichecompass_genes_idx'
```

Example 13 (unknown):
```unknown
'nichecompass_target_genes_idx'
```

Example 14 (unknown):
```unknown
'nichecompass_source_genes_idx'
```

Example 15 (unknown):
```unknown
'nichecompass_peaks_idx'
```

Example 16 (unknown):
```unknown
'nichecompass_target_peaks_idx'
```

Example 17 (unknown):
```unknown
'nichecompass_source_peaks_idx'
```

Example 18 (unknown):
```unknown
'nichecompass_gene_peaks'
```

Example 19 (unknown):
```unknown
'nichecompass_recon_connectivities'
```

Example 20 (unknown):
```unknown
'nichecompass_agg_weights'
```

Example 21 (unknown):
```unknown
'one-hop-sum'
```

Example 22 (unknown):
```unknown
'one-hop-norm'
```

Example 23 (unknown):
```unknown
'one-hop-attention'
```

Example 24 (unknown):
```unknown
'one-hop-norm'
```

Example 25 (unknown):
```unknown
'gatv2conv'
```

Example 26 (unknown):
```unknown
'gatv2conv'
```

Example 27 (unknown):
```unknown
add_active_gp_scores_to_obs
```

Example 28 (unknown):
```unknown
compute_gp_gene_importances
```

Example 29 (unknown):
```unknown
compute_gp_peak_importances
```

Example 30 (unknown):
```unknown
get_active_gps
```

Example 31 (unknown):
```unknown
get_cat_covariates_embeds
```

Example 32 (unknown):
```unknown
get_gp_data
```

Example 33 (unknown):
```unknown
get_gp_summary
```

Example 34 (unknown):
```unknown
get_latent_representation
```

Example 35 (unknown):
```unknown
get_neighbor_importances
```

Example 36 (unknown):
```unknown
get_omics_decoder_outputs
```

Example 37 (unknown):
```unknown
get_recon_edge_probs
```

Example 38 (unknown):
```unknown
run_differential_gp_tests
```

Example 39 (unknown):
```unknown
'spatial_connectivities'
```

Example 40 (python):
```python
<class 'numpy.float64'>
```

Example 41 (python):
```python
'adata.h5ad'
```

Example 42 (unknown):
```unknown
'nichecompass_differential_gp_test_results'
```

Example 43 (python):
```python
'adata.h5ad'
```

Example 44 (python):
```python
'adata_atac.h5ad'
```

Example 45 (unknown):
```unknown
['target_gene']
```

Example 46 (python):
```python
<class 'numpy.float64'>
```

---

## nichecompass.train.eval_metrics — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.train.eval_metrics.html

**Contents:**
- nichecompass.train.eval_metrics

Get the evaluation metrics for a (balanced) sample of positive and negative edges and a sample of nodes.

edge_recon_probs (Union[Tensor, ndarray]) – Tensor or array containing reconstructed edge probabilities.

edge_labels (Union[Tensor, ndarray]) – Tensor or array containing ground truth labels of edges.

edge_incl (Union[Tensor, ndarray, None] (default: None)) – Boolean tensor or array indicating whether the edge should be included in the evaluation.

target_rna_preds – Tensor or array containing the predicted gene expression.

target_rna – Tensor or array containing the ground truth gene expression.

source_rna_preds – Tensor or array containing the predicted gene expression.

source_rna – Tensor or array containing the ground truth gene expression.

chrom_access_preds – Tensor or array containing the predicted chromatin accessibility.

chrom_access – Tensor or array containing the ground truth chromatin accessibility.

eval_dict: Dictionary containing the evaluation metrics ´auroc_score´ (area under the receiver operating characteristic curve), ´auprc score´ (area under the precision-recall curve), ´best_acc_score´ (accuracy under optimal classification threshold) and ´best_f1_score´ (F1 score under optimal classification threshold).

© Copyright 2025, Sebastian Birk..

---

## nichecompass.modules.VGAEModuleMixin — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.VGAEModuleMixin.html

**Contents:**
- nichecompass.modules.VGAEModuleMixin
- Methods table
- Methods

VGAE module mix in class containing universal VGAE module functionalities.

reparameterize(mu, logstd)

Use reparameterization trick for latent space normal distribution.

Use reparameterization trick for latent space normal distribution.

mu (Tensor) – Expected values of the latent space distribution (dim: n_obs, n_gps).

logstd (Tensor) – Log standard deviations of the latent space distribution (dim: n_obs, n_gps).

rep: Reparameterized latent features (dim: n_obs, n_gps).

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
reparameterize
```

---

## nichecompass.nn.OneHopAttentionNodeLabelAggregator — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.OneHopAttentionNodeLabelAggregator.html

**Contents:**
- nichecompass.nn.OneHopAttentionNodeLabelAggregator
- Methods table
- Methods

One-hop Attention Node Label Aggregator class that uses a weighted sum of the omics features of a node’s 1-hop neighbors to build an aggregated neighbor omics feature vector for a node. The weights are determined by an additivite attention mechanism with learnable weights. It returns a concatenation of the node’s own omics feature vector and the attention-aggregated neighbor omics feature vector as node labels for the omics reconstruction task.

Parts of the implementation are inspired by https://github.com/pyg-team/pytorch_geometric/blob/master/torch_geometric/nn/conv/gatv2_conv.py#L16 (01.10.2022).

modality (Literal['rna', 'atac']) – Omics modality that is aggregated. Can be either rna or atac.

n_input (int) – Number of omics features used for the Node Label Aggregation.

n_heads (int (default: 4)) – Number of attention heads for multi-head attention.

leaky_relu_negative_slope (float (default: 0.2)) – Slope of the leaky relu activation function.

dropout_rate (float (default: 0.0)) – Dropout probability of the normalized attention coefficients which exposes each node to a stochastically sampled neighborhood during training.

forward(x, edge_index[, return_agg_weights])

Forward pass of the One-hop Attention Node Label Aggregator.

message(x_j, x_i, g_j, g_i, index)

Message method of the MessagePassing parent class.

Reset weight parameters.

Forward pass of the One-hop Attention Node Label Aggregator.

x (Tensor) – Tensor containing the omics features of the nodes in the current node batch including sampled neighbors. (Size: n_nodes_batch_and_sampled_neighbors x n_node_features)

edge_index (Tensor) – Tensor containing the node indices of edges in the current node batch including sampled neighbors. (Size: 2 x n_edges_batch_and_sampled_neighbors)

return_agg_weights (bool (default: False)) – If ´True´, also return the aggregation weights (attention weights).

x_neighbors:Tensor containing the node labels of the nodes in the current node batch excluding sampled neighbors. These labels are used for the omics feature reconstruction task. (Size: n_nodes_batch x (2 x n_node_features)) alpha:Aggregation weights for edges in ´edge_index´.

Tensor containing the node labels of the nodes in the current node batch excluding sampled neighbors. These labels are used for the omics feature reconstruction task. (Size: n_nodes_batch x (2 x n_node_features))

Aggregation weights for edges in ´edge_index´.

Message method of the MessagePassing parent class. Variables with “_i” suffix refer to the central nodes that aggregate information. Variables with “_j” suffix refer to the neigboring nodes.

x_j (Tensor) – Gene expression of neighboring nodes (dim: n_index x n_heads x n_node_features).

g_i (Tensor) – Key vector of central nodes (dim: n_index x n_heads x n_node_features).

g_j (Tensor) – Query vector of neighboring nodes (dim: n_index x n_heads x n_node_features).

Reset weight parameters.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
reset_parameters
```

---

## nichecompass.nn.OneHopSumNodeLabelAggregator — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.OneHopSumNodeLabelAggregator.html

**Contents:**
- nichecompass.nn.OneHopSumNodeLabelAggregator
- Methods table
- Methods

One-hop Sum Node Label Aggregator class that sums up the omics features of a node’s 1-hop neighbors to build an aggregated neighbor omics feature vector for a node. It returns a concatenation of the node’s own omics feature vector and the sum-aggregated neighbor omics feature vector as node labels for the omics reconstruction task.

modality (Literal['rna', 'atac']) – Omics modality that is aggregated. Can be either rna or atac.

forward(x, edge_index[, return_agg_weights])

Forward pass of the One-hop Sum Node Label Aggregator.

Forward pass of the One-hop Sum Node Label Aggregator.

x (Tensor) – Tensor containing the omics features of the nodes in the current node batch including sampled neighbors. (Size: n_nodes_batch_and_sampled_neighbors x n_node_features)

edge_index (Tensor) – Tensor containing the node indices of edges in the current node batch including sampled neighbors. (Size: 2 x n_edges_batch_and_sampled_neighbors)

x_neighbors: Tensor containing the node labels of the nodes in the current node batch excluding sampled neighbors. These labels are used for the omics reconstruction task. (Size: n_nodes_batch x (2 x n_node_features))

© Copyright 2025, Sebastian Birk..

---

## nichecompass.modules.compute_gp_group_lasso_reg_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_gp_group_lasso_reg_loss.html

**Contents:**
- nichecompass.modules.compute_gp_group_lasso_reg_loss

Compute group lasso regularization loss for the masked decoder layer weights to enforce gene program sparsity (each gene program is a group; groups are normalized by the number of non-masked weights per group).

Check https://leimao.github.io/blog/Group-Lasso/ for more information about group lasso regularization.

model (Module) – The VGPGAE module.

group_lasso_reg_loss: Group lasso regularization loss for the decoder layer weights.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.benchmarking.compute_cas — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_cas.html

**Contents:**
- nichecompass.benchmarking.compute_cas

Compute the Cell Type Affinity Similarity (CAS). The CAS measures how accurately the latent nearest neighbor graph preserves cell-type-pair edges from the spatial (ground truth) nearest neighbor graph. A value of ‘1’ indicates perfect cell-type-pair similarity and a value of ‘0’ indicates no cell-type-pair similarity at all. The CAS is a variation of the Cell Type Affinity Distance which was first introduced by Lohoff, T. et al. Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nat. Biotechnol. 40, 74–85 (2022).

If a ´batch_key´ is provided, separate spatial nearest neighbor graphs per batch will be computed and are then combined as disconnected components by padding with 0s.

If existent, uses precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´. Alternatively, computes them on the fly using ´spatial_key´, ´latent_key´ and ´n_neighbors´, , and stores them in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ respectively.

Note that the used neighborhood enrichment implementation from squidpy slightly deviates from the original method and we construct nearest neighbor graphs using the original spatial coordinates and the latent representation from a model respectively to compute the similarity. The cell type affinity matrices, also called cell-cell contact (ccc) maps are stored in the AnnData object.

adata (AnnData) – AnnData object with cell type annotations stored in ´adata.obs[cell_type_key]´, precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ or spatial coordinates stored in ´adata.obsm[spatial_key]´ and the latent representation from a model stored in ´adata.obsm[latent_key]´.

cell_type_key (str (default: 'cell_type')) – Key under which the cell type annotations are stored in ´adata.obs´.

batch_key (Optional[str] (default: None)) – Key under which the batches are stored in ´adata.obs´. If ´None´, the adata is assumed to only have one unique batch.

spatial_knng_key (str (default: 'spatial_knng')) – Key under which the spatial nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

latent_knng_key (str (default: 'nichecompass_latent_knng')) – Key under which the latent nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

spatial_key (Optional[str] (default: 'spatial')) – Key under which the spatial coordinates are stored in ´adata.obsm´.

latent_key (Optional[str] (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

n_neighbors (Optional[int] (default: 15)) – Number of neighbors used for the construction of the nearest neighbor graphs from the spatial coordinates and the latent representation from a model in case they are constructed.

n_perms (int (default: 1000)) – Number of permutations used for the neighborhood enrichment score calculation.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

cas: Matrix similarity between the latent cell type affinity matrix and the spatial (ground truth) cell type affinity matrix (or batch-aggregated spatial cell type affinity matrices) as measured by one minus the size-normalied Frobenius norm of the element-wise matrix differences.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'cell_type'
```

Example 2 (unknown):
```unknown
'spatial_knng'
```

Example 3 (unknown):
```unknown
'nichecompass_latent_knng'
```

Example 4 (unknown):
```unknown
'nichecompass_latent'
```

---

## nichecompass.utils.get_gene_annotations — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.get_gene_annotations.html

**Contents:**
- nichecompass.utils.get_gene_annotations

Get genomic annotations including chromosomal bp positions of genes by joining with a GTF file from GENCODE. The GFT file is provided but can also be downloaded from https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M32/gencode.vM32.chr_patch_hapl_scaff.annotation.gff3.gz. for example.

Parts of the implementation are adapted from Cao, Z.-J. & Gao, G. Multi-omics single-cell data integration and regulatory inference with graph-linked embedding. Nat. Biotechnol. 40, 1458–1466 (2022) -> https://github.com/gao-lab/GLUE/blob/master/scglue/data.py#L86; 14.04.23.

adata (AnnData) – AnnData rna object for which to get gene annotations.

adata_join_col_name (Optional[str] (default: None)) – Column in ´adata.var´ that is used to merge with GTF file. If ´None´, ´adata.var_names´ is used.

gtf_file_path (Optional[PathLike] (default: '../data/gene_annotations/gencode.vM25.chr_patch_hapl_scaff.annotation.gtf.gz')) – Path to the GTF file used to get gene annotations.

gtf_join_col_name (Optional[str] (default: 'gene_name')) – Column in GTF file that is used to merge with ´adata.var´, e.g. ´gene_id´, or ´gene_name´.

by_func (Optional[Callable] (default: None)) – An element-wise function used to transform merging fields, e.g. for removing suffix in gene IDs.

drop_unannotated_genes (bool (default: True)) – If ´True´, drop genes for which no annotation was found.

Tuple[AnnData, AnnData]

adata:The annotated AnnData rna object. adata_atac:The annotated AnnData atac object.

The annotated AnnData rna object.

The annotated AnnData atac object.

The genomic locations are converted to 0-based as specified in bed format rather than 1-based as specified in GTF format.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'../data/gene_annotations/gencode.vM25.chr_patch_hapl_scaff.annotation.gtf.gz'
```

Example 2 (unknown):
```unknown
'gene_name'
```

---

## nichecompass.utils.extract_gp_dict_from_nichenet_lrt_interactions — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.extract_gp_dict_from_nichenet_lrt_interactions.html

**Contents:**
- nichecompass.utils.extract_gp_dict_from_nichenet_lrt_interactions

Retrieve the NicheNet ligand receptor network and ligand target gene regulatory potential matrix as described in Browaeys, R., Saelens, W. & Saeys, Y. NicheNet: modeling intercellular communication by linking ligands to target genes. Nat. Methods 17, 159–162 (2020), and extract 1287 mouse or 1226 human gene programs of ligands with their corresponding receptors and top target genes based on NicheNet regulatory potential scores.

species (Literal['mouse', 'human']) – Species for which the gps will be extracted. The default is human and, if version is ‘v1’, human genes are mapped to mouse orthologs using a mapping file. NicheCompass contains a default mapping file stored under “<root>/data/gene_annotations/human_mouse_gene_orthologs.csv”, which was created with Ensembl BioMart (http://www.ensembl.org/info/data/biomart/index.html).

version (Literal['v1', 'v2'] (default: 'v2')) – Version of the NicheNet ligand receptor network and ligand target gene regulatory potential matrix. ´v2´ is an improved version of ´v1´, and has separate files for mouse and human.

keep_target_genes_ratio (float (default: 1.0)) – Ratio of target genes that are kept compared to total target genes. This ratio is applied over the entire matrix (not on gene program level), and determines the ´all_gps_score_keep_threshold´, which will be used to filter target genes according to their regulatory potential scores.

max_n_target_genes_per_gp (int (default: 250)) – Maximum number of target genes per gene program. If a gene program has more target genes than ´max_n_target_genes_per_gp´, only the ´max_n_target_genes_per_gp´ gene programs with the highest regulatory potential scores will be kept. Default value is chosen based on MultiNicheNet specification (s. Browaeys, R. et al. MultiNicheNet: a flexible framework for differential cell-cell communication analysis from multi-sample multi-condition single-cell transcriptomics data. bioRxiv (2023) doi:10.1101/2023.06.13.544751).

load_from_disk (bool (default: False)) – If ´True´, the NicheNet files will be loaded from disk instead of the web.

save_to_disk (bool (default: False)) – If ´True´, the NicheNet files will additionally be stored on disk.

lr_network_file_path (Optional[str] (default: 'nichenet_lr_network.csv')) – Path of the file where the NicheNet ligand receptor network will be stored (if ´save_to_disk´ is ´True´) or loaded from (if ´load_from_disk´ is ´True´).

ligand_target_matrix_file_path (Optional[str] (default: '../data/gene_programs/nichenet_ligand_target_matrix.csv')) – Path of the file where the NicheNet ligand target matrix will be stored (if ´save_to_disk´ is ´True´) or loaded from (if ´load_from_disk´ is ´True´).

gene_orthologs_mapping_file_path (Optional[str] (default: '../data/gene_annotations/human_mouse_gene_orthologs.csv')) – Path of the file where the gene orthologs mapping is stored. Relevant if version is ´v1´ and species is ´mouse´.

plot_gp_gene_count_distributions (bool (default: True)) – If ´True´, display the distribution of gene programs per number of sources and targets.

gp_gene_count_distributions_save_path (Optional[str] (default: None)) – Path of the file where the gene program gene count distribution plot will be saved if ´plot_gp_gene_count_distributions´ is ´True´.

gp_dict: Nested dictionary containing the NicheNet ligand receptor target gene programs with keys being gene program names and values being dictionaries with keys ´sources´, ´targets´, ´sources_categories´, and ´target_categories´, where ´sources´ contains the NicheNet ligands, ´targets´ contains the NicheNet receptors and target genes, ´sources_categories´ contains the categories of the sources, and ´target_categories´ contains the categories of the targets.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'nichenet_lr_network.csv'
```

Example 2 (unknown):
```unknown
'../data/gene_programs/nichenet_ligand_target_matrix.csv'
```

Example 3 (unknown):
```unknown
'../data/gene_annotations/human_mouse_gene_orthologs.csv'
```

---

## nichecompass.utils.extract_gp_dict_from_omnipath_lr_interactions — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.extract_gp_dict_from_omnipath_lr_interactions.html

**Contents:**
- nichecompass.utils.extract_gp_dict_from_omnipath_lr_interactions

Retrieve 724 human ligand-receptor interactions from OmniPath and extract them into a gene program dictionary. OmniPath is a database of molecular biology prior knowledge that combines intercellular communication data from many different resources (all resources for intercellular communication included in OmniPath can be queried via ´op.requests.Intercell.resources()´). If ´species´ is ´mouse´, orthologs from human interactions are returned.

Parts of the implementation are inspired by https://workflows.omnipathdb.org/intercell-networks-py.html (01.10.2022).

species (Literal['mouse', 'human']) – Species for which the gene programs will be extracted. The default is human. Human genes are mapped to mouse orthologs using a mapping file. NicheCompass contains a default mapping file stored under “<root>/data/gene_annotations/human_mouse_gene_orthologs.csv”, which was created with Ensembl BioMart (http://www.ensembl.org/info/data/biomart/index.html).

min_curation_effort (int (default: 2)) – Indicates how many times an interaction has to be described in a paper and mentioned in a database to be included in the retrieval.

load_from_disk (bool (default: False)) – If ´True´, the OmniPath ligand receptor interactions will be loaded from disk instead of from the OmniPath library.

save_to_disk (bool (default: False)) – If ´True´, the OmniPath ligand receptor interactions will additionally be stored on disk. Only applies if ´load_from_disk´ is ´False´.

lr_network_file_path (Optional[str] (default: '../data/gene_programs/omnipath_lr_network.csv')) – Path of the file where the OmniPath ligand receptor interactions will be stored (if ´save_to_disk´ is ´True´) or loaded from (if ´load_from_disk´ is ´True´).

gene_orthologs_mapping_file_path (Optional[str] (default: '../data/gene_annotations/human_mouse_gene_orthologs.csv')) – Path of the file where the gene orthologs mapping is stored if species is ´mouse´.

plot_gp_gene_count_distributions (bool (default: True)) – If ´True´, display the distribution of gene programs per number of source and target genes.

gp_gene_count_distributions_save_path (Optional[str] (default: None)) – Path of the file where the gene program gene count distribution plot will be saved if ´plot_gp_gene_count_distributions´ is ´True´.

gp_dict: Nested dictionary containing the OmniPath ligand-receptor interaction gene programs with keys being gene program names and values being dictionaries with keys ´sources´, ´targets´, ´sources_categories´, and ´targets_categories´, where ´sources´ contains the OmniPath ligands, ´targets´ contains the OmniPath receptors, ´sources_categories´ contains the categories of the sources, and ´targets_categories´ contains the categories of the targets.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'../data/gene_programs/omnipath_lr_network.csv'
```

Example 2 (unknown):
```unknown
'../data/gene_annotations/human_mouse_gene_orthologs.csv'
```

---

## nichecompass.benchmarking.compute_clisis — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_clisis.html

**Contents:**
- nichecompass.benchmarking.compute_clisis

Compute the Cell Type Local Inverse Simpson’s Index Similarity (CLISIS). The CLISIS measures how accurately the latent nearest neighbor graph preserves local neighborhood cell type heterogeneity from the spatial nearest neighbor graph. The CLISIS ranges between ‘0’ and ‘1’ with higher values indicating better local neighborhood cell type heterogeneity preservation. It is computed by first calculating the Cell Type Local Inverse Simpson’s Index (CLISI) as proposed by Luecken, M. D. et al. Benchmarking atlas-level data integration in single-cell genomics. Nat. Methods 19, 41–50 (2022) on the latent and spatial nearest neighbor graph(s) respectively.* Afterwards, the ratio of the two CLISI scores is taken and logarithmized as proposed by Heidari, E. et al. Supervised spatial inference of dissociated single-cell data with SageNet. bioRxiv 2022.04.14.488419 (2022) doi:10.1101/2022.04.14.488419, leveraging the properties of the log that np.log2(x/y) = -np.log2(y/x) and np.log2(x/x) = 0. At this stage, values closer to 0 indicate better local neighborhood cell type heterogeneity preservation. We then normalize the resulting value by the maximum possible value that would occur in the case of minimal local neighborhood cell type preservation to scale our metric between ‘0’ and ‘1’. Finally, we compute the median of the absolute normalized scores and subtract it from 1 so that values closer to ‘1’ indicate better local neighborhood cell type heterogeneity preservation.

If a ´batch_key´ is provided, separate spatial nearest neighbor graphs per batch will be computed and the spatial clisi scores are computed for each batch separately.

If existent, uses precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´. Alternatively, computes them on the fly using ´spatial_key´, ´latent_key´ and ´n_neighbors´, and stores them in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ respectively.

The Inverse Simpson’s Index measures the expected number of

samples needed to be sampled before two are drawn from the same category. The Local Inverse Simpson’s Index combines perplexity-based neighborhood construction with the Inverse Simpson’s Index to account for distances between neighbors. The CLISI score is the LISI applied to cell nearest neighbor graphs with cell types as categories, and indicates the effective number of different cell types represented in the local neighborhood of each cell. If the cells are well mixed, we might expect the CLISI score to be close to the number of unique cell types (e.g. neigborhoods with an equal number of cells from 2 cell types get a CLISI of 2). Note, however, that even under perfect mixing, the value would be smaller than the number of unique cell types if the absolute number of cells is different for different cell types.

adata (AnnData) – AnnData object with cell type annotations stored in ´adata.obs[cell_type_key]´, precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ or spatial coordinates stored in ´adata.obsm[spatial_key]´ and the latent representation from a model stored in ´adata.obsm[latent_key]´.

cell_type_key (str (default: 'cell_type')) – Key under which the cell type annotations are stored in ´adata.obs´.

batch_key (Optional[str] (default: None)) – Key under which the batches are stored in ´adata.obs´. If ´None´, the adata is assumed to only have one unique batch.

spatial_knng_key (str (default: 'spatial_knng')) – Key under which the spatial nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

latent_knng_key (str (default: 'nichecompass_latent_knng')) – Key under which the latent nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

spatial_key (Optional[str] (default: 'spatial')) – Key under which the spatial coordinates are stored in ´adata.obsm´.

latent_key (Optional[str] (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

n_neighbors (Optional[int] (default: 90)) – Number of neighbors used for the construction of the nearest neighbor graphs from the spatial coordinates and the latent representation from a model in case they are constructed.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

clisis: The Cell Type Local Inverse Simpson’s Index Similarity.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'cell_type'
```

Example 2 (unknown):
```unknown
'spatial_knng'
```

Example 3 (unknown):
```unknown
'nichecompass_latent_knng'
```

Example 4 (unknown):
```unknown
'nichecompass_latent'
```

---

## nichecompass.data.prepare_data — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.data.prepare_data.html

**Contents:**
- nichecompass.data.prepare_data

Prepare data for model training including edge-level and node-level train, validation, and test splits.

adata (AnnData) – AnnData object with counts stored in ´adata.layers[counts_key]´ or ´adata.X´ depending on ´counts_key´, and sparse adjacency matrix stored in ´adata.obsp[adj_key]´.

adata_atac (Optional[AnnData] (default: None)) – Additional optional AnnData object with paired spatial ATAC data.

cat_covariates_label_encoders (List[dict]) – List of categorical covariates label encoders from the model (label encoding indeces need to be aligned with the ones from the model to get the correct categorical covariates embeddings).

counts_key (Optional[str] (default: 'counts')) – Key under which the counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

cat_covariates_keys (Optional[List[str]] (default: None)) – Keys under which the categorical covariates are stored in ´adata.obs´.

edge_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on edge-level.

edge_test_ratio (float (default: 0.0)) – Fraction of the data that is used as test set on edge-level.

node_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on node-level.

node_test_ratio (float (default: 0.0)) – Fraction of the data that is used as test set on node-level.

data_dict: Dictionary containing edge-level training, validation and test PyG Data objects and node-level PyG Data object with split masks under keys ´edge_train_data´, ´edge_val_data´, ´edge_test_data´, and ´node_masked_data´ respectively. The edge-level PyG Data objects contain edges in the ´edge_label_index´ attribute and edge labels in the ´edge_label´ attribute.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_connectivities'
```

---

## nichecompass.utils.create_new_color_dict — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.create_new_color_dict.html

**Contents:**
- nichecompass.utils.create_new_color_dict

Create a dictionary of color hexcodes for a specified category.

adata – AnnData object.

cat_key – Key in ´adata.obs´ where the categories are stored for which color hexcodes will be created.

color_palette (default: 'default') – Type of color palette.

overwrite_color_dict (default: {'-1': '#E1D9D1'}) – Dictionary with overwrite values that will take precedence over the automatically created dictionary.

skip_default_colors (default: 0) – Number of colors to skip from the default color dict.

new_color_dict: The color dictionary with a hexcode for each category.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
{'-1': '#E1D9D1'}
```

---

## nichecompass.modules.compute_edge_recon_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_edge_recon_loss.html

**Contents:**
- nichecompass.modules.compute_edge_recon_loss

Compute edge reconstruction weighted binary cross entropy loss with logits using ground truth edge labels and predicted edge logits.

edge_recon_logits (Tensor) – Predicted edge reconstruction logits for both positive and negative sampled edges (dim: 2 * ´edge_batch_size´).

edge_recon_labels (Tensor) – Edge ground truth labels for both positive and negative sampled edges (dim: 2 * ´edge_batch_size´).

edge_incl (Optional[Tensor] (default: None)) – Boolean mask which indicates edges to be included in the edge recon loss (dim: 2 * ´edge_batch_size´). If ´None´, includes all edges.

edge_recon_loss: Weighted binary cross entropy loss between edge labels and predicted edge probabilities (calculated from logits for numerical stability in backpropagation).

© Copyright 2025, Sebastian Birk..

---

## nichecompass.models.utils.initialize_model — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.models.utils.initialize_model.html

**Contents:**
- nichecompass.models.utils.initialize_model

Helper to initialize a model. Adapted from https://github.com/scverse/scvi-tools/blob/master/scvi/model/base/_utils.py#L103.

adata (AnnData) – AnnData object to be used for initialization.

attr_dict (dict) – Dictionary with attributes for model initialization.

adata_atac (Optional[AnnData] (default: None)) – ATAC AnnData object to be used for initialization.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.add_multimodal_mask_to_adata — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.add_multimodal_mask_to_adata.html

**Contents:**
- nichecompass.utils.add_multimodal_mask_to_adata

Retrieve atac target and source gene program masks from the rna gene program masks stored in ´adata´. This is achieved by mapping the genes from the gene programs to the peaks defined in the mapping dictionary. Only consider peaks that are in ´adata_atac´ and store the results as sparse boolean matrices in ´adata_atac.varm´. Also store a gene peak mapping mask in ´adata´.

adata (AnnData) – AnnData rna object with rna gene program masks stored in ´adata.varm[gp_targets_mask_key]´ and ´adata.varm[gp_sources_mask_key]´, and gene program names stored in ´adata.uns[gp_names_key]´.

adata_atac (AnnData) – AnnData atac object to which the atac gene program masks will be added.

gene_peak_mapping_dict (dict) – A mapping dictionary with uppercase genes as keys and the corresponding list of peaks as values.

filter_peaks_based_on_genes (bool (default: True)) – If ´True´, filter ´adata_atac´ to only keep peaks that are mapped to genes in ´gene_peak_mapping_dict´.

filter_hvg_peaks (bool (default: False)) – If ´True´, filter ´adata_atac´ to only keep the ´n_hvg_peaks´ highly variable peaks. Is applied after gene-based peak filter.

n_hvg_peaks (int (default: 4000)) – Number of highly variable peaks to be filtered if ´filter_hvg_peaks´ is ´True´.

batch_key (bool (default: 'batch')) – Key in ´adata.obs´ where the batches for highly variable peak filtering are stored if ´filter_hvg_peaks´ is ´True´.

gene_peaks_mask_key (str (default: 'nichecompass_gene_peaks')) – Key in ´adata.varm´ where the binary mapping mask from genes to peaks will be stored.

gp_targets_mask_key (str (default: 'nichecompass_gp_targets')) – Key in ´adata.varm´ where the binary gene program mask for target genes of a gene program is stored.

gp_sources_mask_key (str (default: 'nichecompass_gp_sources')) – Key in ´adata.varm´ where the binary gene program mask for source genes of a gene program is stored.

gp_names_key (str (default: 'nichecompass_gp_names')) – Key in ´adata.uns´ where the gene program names are stored.

ca_targets_mask_key (str (default: 'nichecompass_ca_targets')) – Key in ´adata_atac.varm´ where the binary gene program mask for target peaks of a gene program will be stored.

ca_sources_mask_key (str (default: 'nichecompass_ca_sources')) – Key in ´adata_atac.varm´ where the binary gene program mask for source peaks of a gene program will be stored.

source_peaks_idx_key (str (default: 'nichecompass_source_peaks_idx')) – Key in ´adata_atac.uns´ where the index of the source peaks that are in the atac source mask will be stored.

target_peaks_idx_key (str (default: 'nichecompass_target_peaks_idx')) – Key in ´adata_atac.uns´ where the index of the target peaks that are in the atac target mask will be stored.

peaks_idx_key (str (default: 'nichecompass_peaks_idx')) – Key in ´adata_atac.uns´ where the index of a concatenated vector of target and source peaks that are in the atac masks will be stored.

Tuple[AnnData, AnnData]

adata:The modified AnnData rna object with the gene peak mask stored. adata_atac:The modified AnnData atac object with atac gene program masks stored.

The modified AnnData rna object with the gene peak mask stored.

The modified AnnData atac object with atac gene program masks stored.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'nichecompass_gene_peaks'
```

Example 2 (unknown):
```unknown
'nichecompass_gp_targets'
```

Example 3 (unknown):
```unknown
'nichecompass_gp_sources'
```

Example 4 (unknown):
```unknown
'nichecompass_gp_names'
```

Example 5 (unknown):
```unknown
'nichecompass_ca_targets'
```

Example 6 (unknown):
```unknown
'nichecompass_ca_sources'
```

Example 7 (unknown):
```unknown
'nichecompass_source_peaks_idx'
```

Example 8 (unknown):
```unknown
'nichecompass_target_peaks_idx'
```

Example 9 (unknown):
```unknown
'nichecompass_peaks_idx'
```

---

## nichecompass.nn.FCOmicsFeatureDecoder — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.FCOmicsFeatureDecoder.html

**Contents:**
- nichecompass.nn.FCOmicsFeatureDecoder
- Methods table
- Methods

Fully connected omics feature decoder class.

Takes the latent space features z as input, and has a fully connected layer to decode the parameters of the underlying omics feature distributions.

modality (Literal['rna', 'atac']) – Omics modality that is decoded. Can be either rna or atac.

entity (Literal['target', 'source']) – Entity that is decoded. Can be either target or source.

n_prior_gp_input (int) – Number of maskable prior gp input nodes to the decoder (maskable latent space dimensionality).

n_addon_gp_input (int) – Number of non-maskable add-on gp input nodes to the decoder ( non-maskable latent space dimensionality).

n_cat_covariates_embed_input (int) – Number of categorical covariates embedding input nodes to the decoder (categorical covariates embedding dimensionality).

n_output (int) – Number of output nodes from the decoder (number of omics features).

n_layers (int) – Number of fully connected layers used for decoding.

recon_loss (Literal['nb']) – The loss used for omics reconstruction. If nb, uses a negative binomial loss.

forward(z, log_library_size[, ...])

Forward pass of the fully connected omics feature decoder.

Forward pass of the fully connected omics feature decoder.

z (Tensor) – Tensor containing the latent space features.

log_library_size (Tensor) – Tensor containing the log library size of the nodes.

dynamic_mask – Dynamic mask that can change in each forward pass. Is used for atac modality. If a gene is removed by regularization in the rna decoder (its weight is set to 0), the corresponding peaks will be marked as 0 in the dynamic_mask.

cat_covariates_embed (Optional[Tensor] (default: None)) – Tensor containing the categorical covariates embedding (all categorical covariates embeddings concatenated into one embedding).

nb_means: The mean parameters of the negative binomial distribution.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
dynamic_mask
```

---

## nichecompass.modules.compute_omics_recon_nb_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_omics_recon_nb_loss.html

**Contents:**
- nichecompass.modules.compute_omics_recon_nb_loss

Compute omics reconstruction loss according to a negative binomial model, which is often used to model omics count data such as scRNA-seq or scATAC-seq data.

Parts of the implementation are adapted from Lopez, R., Regier, J., Cole, M. B., Jordan, M. I. & Yosef, N. Deep generative modeling for single-cell transcriptomics. Nat. Methods 15, 1053–1058 (2018) -> https://github.com/scverse/scvi-tools/blob/main/scvi/distributions/_negative_binomial.py#L75; 29.11.2022.

x (Tensor) – Reconstructed feature vector (dim: batch_size, n_genes; nodes that are in current batch beyond originally sampled batch_size for message passing reasons are not considered).

mu (Tensor) – Mean of the negative binomial with positive support. (dim: batch_size x n_genes)

theta (Tensor) – Inverse dispersion parameter with positive support. (dim: n_genes)

eps (float (default: 1e-08)) – Numerical stability constant.

nb_loss: Omics reconstruction loss using a negative binomial model.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.nn.MaskedLinear — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.MaskedLinear.html

**Contents:**
- nichecompass.nn.MaskedLinear
- Methods table
- Methods

Parts of the implementation are adapted from https://github.com/theislab/scarches/blob/master/scarches/models/expimap/modules.py#L9; 01.10.2022.

Uses static and dynamic binary masks to mask connections from the input layer to the output layer so that only unmasked connections can be used.

n_input (int) – Number of input nodes to the masked layer.

n_output (int) – Number of output nodes from the masked layer.

mask (Tensor) – Static mask that is used to mask the node connections from the input layer to the output layer.

bias (default: False) – If ´True´, use a bias.

forward(input[, dynamic_mask])

Forward pass of the masked linear class.

Forward pass of the masked linear class.

input (Tensor) – Tensor containing the input features to the masked linear class.

dynamic_mask (Optional[Tensor] (default: None)) – Additional optional Tensor containing a mask that changes during training.

output: Tensor containing the output of the masked linear class (linear transformation of the input by only considering unmasked connections).

© Copyright 2025, Sebastian Birk..

---

## nichecompass.modules.BaseModuleMixin — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.BaseModuleMixin.html

**Contents:**
- nichecompass.modules.BaseModuleMixin
- Methods table
- Methods

Base module mix in class containing universal module functionalities.

Parts of the implementation are adapted from https://github.com/scverse/scvi-tools/blob/master/scvi/model/base/_base_model.py#L63 (01.10.2022).

load_and_expand_state_dict(model_state_dict)

Load model state dictionary into model and expand it to account for architectural changes through e.g. add-on nodes.

Load model state dictionary into model and expand it to account for architectural changes through e.g. add-on nodes.

Parts of the implementation are adapted from https://github.com/theislab/scarches/blob/master/scarches/models/base/_base.py#L92 (01.10.2022).

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
load_and_expand_state_dict
```

---

## nichecompass.modules.compute_gp_l1_reg_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_gp_l1_reg_loss.html

**Contents:**
- nichecompass.modules.compute_gp_l1_reg_loss

Compute L1 regularization loss for the rna decoder weights of gene programs of the type ´gp_type´ to encourage gene sparsity of those gene programs.

model (Module) – The VGPGAE module.

gp_type (Literal['prior', 'addon']) – Type of gene programs to which the L1 regularization loss should be applied.

l1_targets_mask (Optional[Tensor] (default: None)) – Boolean gene program gene mask that is True for all gene program target genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

l1_sources_mask (Optional[Tensor] (default: None)) – Boolean gene program gene mask that is True for all gene program source genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

gp_l1_reg_loss: L1 regularization loss for the rna decoder weights.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.modules.compute_kl_reg_loss — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.modules.compute_kl_reg_loss.html

**Contents:**
- nichecompass.modules.compute_kl_reg_loss

Compute Kullback-Leibler divergence as per Kingma, D. P. & Welling, M. Auto-Encoding Variational Bayes. arXiv [stat.ML] (2013). Equation (10). This will encourage encodings to distribute evenly around the center of a continuous and complete latent space, producing similar (for points close in latent space) and meaningful content after decoding.

For detailed derivation, see https://stats.stackexchange.com/questions/318748/deriving-the-kl-divergence-loss-for-vaes.

mu (Tensor) – Expected values of the normal latent distribution of each node (dim: n_nodes_current_batch, n_gps).

logstd (Tensor) – Log standard deviations of the normal latent distribution of each node (dim: n_nodes_current_batch, n_gps).

kl_reg_loss: Kullback-Leibler divergence.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.utils.filter_and_combine_gp_dict_gps — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.filter_and_combine_gp_dict_gps.html

**Contents:**
- nichecompass.utils.filter_and_combine_gp_dict_gps

Filter and combine the gene programs in a gene program dictionary based on overlapping genes.

gp_dict (dict) – Nested dictionary containing the gene programs with keys being gene program names and values being dictionaries with keys ´targets´ and ´sources´, where ´targets´ contains a list of the names of genes in the gene program for the reconstruction of the gene expression of the node itself (receiving node) and ´sources´ contains a list of the names of genes in the gene program for the reconstruction of the gene expression of the node’s neighbors (transmitting nodes).

gp_filter_mode (Optional[Literal['subset', 'superset']] (default: None)) – If None (default), do not filter any gene programs. If subset, remove gene programs that are subsets of other gene programs from the gene program dictionary. If superset, remove gene programs that are supersets of other gene programs instead.

combine_overlap_gps (bool (default: True)) – If True, combine gene programs that overlap according to the defined thresholds.

overlap_thresh_source_genes (float (default: 1.0)) – If combine_overlap_gps is True, the minimum ratio of source genes that need to overlap between two gene programs for them to be combined.

overlap_thresh_target_genes (float (default: 1.0)) – If combine_overlap_gps is True, the minimum ratio of target genes that need to overlap between two gene programs for them to be combined.

overlap_thresh_genes (float (default: 1.0)) – If combine_overlap_gps is True, the minimum ratio of total genes (source genes & target genes) that need to overlap between two gene programs for them to be combined.

verbose (bool (default: False)) – If True, print gene programs that are removed and combined.

new_gp_dict: Modified gene program dictionary with gene programs filtered according to ´gp_filter_mode´ and combined according to ´combine_overlap_gps´, ´overlap_thresh_source_genes´, ´overlap_thresh_target_genes´, and ´overlap_thresh_genes´.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
combine_overlap_gps
```

Example 2 (unknown):
```unknown
combine_overlap_gps
```

Example 3 (unknown):
```unknown
combine_overlap_gps
```

---

## nichecompass.nn.OneHopGCNNormNodeLabelAggregator — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.OneHopGCNNormNodeLabelAggregator.html

**Contents:**
- nichecompass.nn.OneHopGCNNormNodeLabelAggregator
- Methods table
- Methods

One-hop GCN Norm Node Label Aggregator class that uses a symmetrically normalized sum of the omics feature vector of a node’s 1-hop neighbors to build an aggregated neighbor omics feature vector for a node. It returns a concatenation of the node’s own omics feature vector and the gcn-norm aggregated neighbor omics feature vector as node labels for the omics reconstruction task.

Omics modality that is aggregated. Can be either rna or atac.

forward(x, edge_index[, return_agg_weights])

Forward pass of the One-hop GCN Norm Node Label Aggregator.

Forward pass of the One-hop GCN Norm Node Label Aggregator.

x (Tensor) – Tensor containing the omics features of the nodes in the current node batch including sampled neighbors. (Size: n_nodes_batch_and_sampled_neighbors x n_node_features)

edge_index (Tensor) – Tensor containing the node indices of edges in the current node batch including sampled neighbors. (Size: 2 x n_edges_batch_and_sampled_neighbors)

return_agg_weights (bool (default: False)) – If ´True´, also return the aggregation weights (norm weights).

x_neighbors:Tensor containing the node labels of the nodes in the current node batch. These labels are used for the omics reconstruction task. (Size: n_nodes_batch x (2 x n_node_features)) alpha:Neighbor aggregation weights.

Tensor containing the node labels of the nodes in the current node batch. These labels are used for the omics reconstruction task. (Size: n_nodes_batch x (2 x n_node_features))

Neighbor aggregation weights.

© Copyright 2025, Sebastian Birk..

---

## nichecompass.train.Trainer — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.train.Trainer.html

**Contents:**
- nichecompass.train.Trainer
- Methods table
- Methods

Trainer class. Encapsulates all logic for NicheCompass model training preparation and model training.

Parts of the implementation are inspired by https://github.com/theislab/scarches/blob/master/scarches/trainers/trvae/trainer.py#L13 (01.10.2022)

adata (AnnData) – AnnData object with counts stored in ´adata.layers[counts_key]´ or ´adata.X´ depending on ´counts_key´ and sparse adjacency matrix stored in ´adata.obsp[adj_key]´.

adata_atac (Optional[AnnData] (default: None)) – Additional optional AnnData object with paired spatial ATAC data.

model (Module) – An NicheCompass module model instance.

counts_key (Optional[str] (default: 'counts')) – Key under which the counts are stored in ´adata.layer´. If ´None´, uses ´adata.X´ as counts.

adj_key (str (default: 'spatial_connectivities')) – Key under which the sparse adjacency matrix is stored in ´adata.obsp´.

cat_covariates_keys (Optional[List[str]] (default: None)) – Keys under which the categorical covariates are stored in ´adata.obs´.

gp_targets_mask_key (str (default: 'nichecompass_gp_targets')) – Key under which the gene program targets mask is stored in ´model.adata.varm´. This mask will only be used if no ´gp_targets_mask´ is passed explicitly to the model.

gp_sources_mask_key (str (default: 'nichecompass_gp_sources')) – Key under which the gene program sources mask is stored in ´model.adata.varm´. This mask will only be used if no ´gp_sources_mask´ is passed explicitly to the model.

edge_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on edge-level. The rest of the data will be used as training set on edge-level.

node_val_ratio (float (default: 0.1)) – Fraction of the data that is used as validation set on node-level. The rest of the data will be used as training set on edge-level.

edge_batch_size (int (default: 512)) – Batch size for the edge-level dataloaders.

node_batch_size (Optional[int] (default: None)) – Batch size for the node-level dataloaders.

n_sampled_neighbors (int (default: -1)) – Number of neighbors that are sampled during model training from the spatial neighborhood graph.

use_early_stopping (bool (default: True)) – If True, the EarlyStopping class is used to prevent overfitting.

reload_best_model (bool (default: True)) – If True, the best state of the model with respect to the early stopping criterion is reloaded at the end of training.

early_stopping_kwargs (Optional[dict] (default: None)) – Kwargs for the EarlyStopping class.

use_cuda_if_available (bool (default: True)) – If True, use cuda if available.

seed (int (default: 0)) – Random seed to get reproducible results.

monitor (bool (default: True)) – If ´True´, the progress of training will be printed after each epoch.

verbose (bool (default: False)) – If ´True´, print out detailed training progress of individual losses.

Check whether to apply early stopping, update learning rate and save best model state.

train([n_epochs, n_epochs_all_gps, ...])

Train the NicheCompass model.

End evaluation logic of NicheCompass model used after model training.

Epoch evaluation logic of NicheCompass model used during training.

Check whether to apply early stopping, update learning rate and save best model state.

stop_training: If True, stop NicheCompass model training.

Train the NicheCompass model.

n_epochs (int (default: 100)) – Number of epochs.

n_epochs_all_gps (int (default: 25)) – Number of epochs during which all gene programs are used for model training. After that only active gene programs are retained.

n_epochs_no_edge_recon (int (default: 0)) – Number of epochs without edge reconstruction loss for gene expression decoder pretraining.

lr (float (default: 0.001)) – Learning rate.

weight_decay (float (default: 0.0)) – Weight decay (L2 penalty).

lambda_edge_recon (Optional[float] (default: 500000.0)) – Lambda (weighting factor) for the edge reconstruction loss. If ´>0´, this will enforce gene programs to be meaningful for edge reconstruction and, hence, to preserve spatial colocalization information.

lambda_cat_covariates_contrastive (Optional[float] (default: 0.0)) – Lambda (weighting factor) for the categorical covariates contrastive loss. If ´>0´, this will enforce observations with different categorical covariates categories with very similar latent representations to become more similar, and observations with different latent representations to become more different.

contrastive_logits_pos_ratio (Optional[float] (default: 0.125)) – Ratio for determining the logits threshold of positive contrastive examples of node pairs from different categorical covariates categories. The top (´contrastive_logits_pos_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as positive labels for the contrastive loss.

contrastive_logits_neg_ratio (Optional[float] (default: 0.125)) – Ratio for determining the logits threshold of negative contrastive examples of node pairs from different categorical covariates categories. The bottom (´contrastive_logits_neg_ratio´ * 100)% logits of node pairs from different categorical covariates categories serve as negative labels for the contrastive loss.

lambda_gene_expr_recon (float (default: 100.0)) – Lambda (weighting factor) for the gene expression reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct gene expression.

lambda_chrom_access_recon (float (default: 10.0)) – Lambda (weighting factor) for the chromatin accessibility reconstruction loss. If ´>0´, this will enforce interpretable gene programs that can be combined in a linear way to reconstruct chromatin accessibility.

lambda_group_lasso (float (default: 0.0)) – Lambda (weighting factor) for the group lasso regularization loss of gene programs. If ´>0´, this will enforce sparsity of gene programs.

lambda_l1_masked (float (default: 0.0)) – Lambda (weighting factor) for the L1 regularization loss of genes in masked gene programs. If ´>0´, this will enforce sparsity of genes in masked gene programs.

l1_targets_mask (Optional[Tensor] (default: None)) – Boolean gene program gene mask that is True for all gene program target genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

l1_sources_mask (Optional[Tensor] (default: None)) – Boolean gene program gene mask that is True for all gene program source genes to which the L1 regularization loss should be applied (dim: n_genes, n_gps).

lambda_l1_addon (float (default: 0.0)) – Lambda (weighting factor) for the L1 regularization loss of genes in addon gene programs. If ´>0´, this will enforce sparsity of genes in addon gene programs.

mlflow_experiment_id (Optional[str] (default: None)) – ID of the mlflow experiment that will be used for tracking.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_connectivities'
```

Example 2 (unknown):
```unknown
'nichecompass_gp_targets'
```

Example 3 (unknown):
```unknown
'nichecompass_gp_sources'
```

Example 4 (unknown):
```unknown
is_early_stopping
```

---

## nichecompass.nn.Encoder — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.nn.Encoder.html

**Contents:**
- nichecompass.nn.Encoder
- Methods table
- Methods

Takes the input space features x and the edge indices as input, first computes fully connected layers and then uses message passing layers to output mu and logstd of the latent space normal distribution.

n_input (int) – Number of input nodes (omics features) to the encoder.

n_cat_covariates_embed_input (int) – Number of categorical covariates embedding input nodes to the encoder.

n_hidden (int) – Number of hidden nodes outputted after the fully connected layers and intermediate message passing layers.

n_latent (int) – Number of output nodes (prior gps) from the encoder, making up the first part of the latent space features z.

n_addon_latent (int (default: 100)) – Number of add-on nodes in the latent space (new gps), making up the second part of the latent space features z.

n_fc_layers (int (default: 1)) – Number of fully connected layers before the message passing layers.

conv_layer (Literal['gcnconv', 'gatv2conv'] (default: 'gatv2conv')) – Message passing layer used.

n_layers (int (default: 1)) – Number of message passing layers.

cat_covariates_embed_mode (Literal['input', 'hidden'] (default: 'input')) – Indicates where to inject the categorical covariates embedding if injected.

n_attention_heads (int (default: 4)) – Only relevant if ´conv_layer == gatv2conv´. Number of attention heads used.

dropout_rate (float (default: 0.0)) – Probability of nodes to be dropped in the hidden layer during training.

activation (Module (default: torch.nn.ReLU)) – Activation function used after the fully connected layers and intermediate message passing layers.

use_bn (bool (default: True)) – If ´True´, use a batch normalization layer at the end to normalize ´mu´.

forward(x, edge_index[, cat_covariates_embed])

Forward pass of the encoder.

Forward pass of the encoder.

x (Tensor) – Tensor containing the omics features.

edge_index (Tensor) – Tensor containing the edge indices for message passing.

cat_covariates_embed (Optional[Tensor] (default: None)) – Tensor containing the categorical covariates embedding (all categorical covariates embeddings concatenated into one embedding).

Tuple[Tensor, Tensor]

mu:Tensor containing the expected values of the latent space normal distribution. logstd:Tensor containing the log standard deviations of the latent space normal distribution.

Tensor containing the expected values of the latent space normal distribution.

Tensor containing the log standard deviations of the latent space normal distribution.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'gatv2conv'
```

Example 2 (unknown):
```unknown
'gatv2conv'
```

Example 3 (unknown):
```unknown
torch.nn.ReLU
```

---

## nichecompass.benchmarking.compute_gcs — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.compute_gcs.html

**Contents:**
- nichecompass.benchmarking.compute_gcs

Compute the graph connectivity similarity (GCS). The GCS measures how accurately the latent nearest neighbor graph preserves edges and non-edges from the spatial (ground truth) nearest neighbor graph. A value of ‘1’ indicates perfect graph similarity and a value of ‘0’ indicates no graph connectivity similarity at all.

If a ´batch_key´ is provided, the GCS will be computed on each batch separately, and the average across all batches is returned.

If existent, uses precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´. Alternatively, computes them on the fly using ´spatial_key´, ´latent_key´ and ´n_neighbors´, and stores them in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ respectively.

adata (AnnData) – AnnData object with precomputed nearest neighbor graphs stored in ´adata.obsp[spatial_knng_key + ‘_connectivities’]´ and ´adata.obsp[latent_knng_key + ‘_connectivities’]´ or spatial coordinates stored in ´adata.obsm[spatial_key]´ and the latent representation from a model stored in ´adata.obsm[latent_key]´.

batch_key (Optional[str] (default: None)) – Key under which the batches are stored in ´adata.obs´.

spatial_knng_key (str (default: 'spatial_knng')) – Key under which the spatial nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

latent_knng_key (str (default: 'nichecompass_latent_knng')) – Key under which the latent nearest neighbor graph is / will be stored in ´adata.obsp´ with the suffix ‘_connectivities’.

spatial_key (Optional[str] (default: 'spatial')) – Key under which the spatial coordinates are stored in ´adata.obsm´.

latent_key (Optional[str] (default: 'nichecompass_latent')) – Key under which the latent representation from a model is stored in ´adata.obsm´.

n_neighbors (Optional[int] (default: 15)) – Number of neighbors used for the construction of the nearest neighbor graphs from the spatial coordinates and the latent representation from a model in case they are constructed.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

seed (int (default: 0)) – Random seed for reproducibility.

gcs: Normalized matrix similarity between the spatial nearest neighbor graph and the latent nearest neighbor graph as measured by one minus the size-normalized Frobenius norm of the element-wise matrix differences.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'spatial_knng'
```

Example 2 (unknown):
```unknown
'nichecompass_latent_knng'
```

Example 3 (unknown):
```unknown
'nichecompass_latent'
```

---

## nichecompass.benchmarking.utils.compute_knn_graph_connectivities_and_distances — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.benchmarking.utils.compute_knn_graph_connectivities_and_distances.html

**Contents:**
- nichecompass.benchmarking.utils.compute_knn_graph_connectivities_and_distances

Compute approximate k-nearest-neighbors graph.

adata (AnnData) – AnnData object with the features for knn graph computation stored in ´adata.obsm[feature_key]´.

feature_key (str (default: 'nichecompass_latent')) – Key in ´adata.obsm´ that will be used to compute the knn graph.

knng_key (str (default: 'nichecompass_latent_15knng')) – Key under which the knn graph connectivities will be stored in ´adata.obsp´ with the suffix ‘_connectivities’, the knn graph distances will be stored in ´adata.obsp´ with the suffix ‘_distances’, and the number of neighbors will be stored in ´adata.uns with the suffix ‘_n_neighbors’ .

n_neighbors (int (default: 15)) – Number of neighbors of the knn graph.

random_state (int (default: 0)) – Random state for reproducibility.

n_jobs (int (default: 1)) – Number of jobs to use for parallelization of neighbor search.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
'nichecompass_latent'
```

Example 2 (unknown):
```unknown
'nichecompass_latent_15knng'
```

---

## nichecompass.utils.generate_enriched_gp_info_plots — NicheCompass

**URL:** http://127.0.0.1:9167/en/latest/api/generated/nichecompass.utils.generate_enriched_gp_info_plots.html

**Contents:**
- nichecompass.utils.generate_enriched_gp_info_plots

Generate info plots of enriched gene programs. These show the enriched category, the gp activities, as well as the counts (or log normalized counts) of the top genes and/or peaks in a specified feature space.

plot_label (str) – Main label of the plots.

model (NicheCompass) – A trained NicheCompass model.

sample_key (str) – Key in ´adata.obs´ where the samples are stored.

differential_gp_test_results_key (str) – Key in ´adata.uns´ where the results of the differential gene program testing are stored.

cat_key (str) – Key in ´adata.obs´ where the categories that are used as colors for the enriched category plot are stored.

cat_palette (dict) – Dictionary of colors that are used to highlight the categories, where the category is the key of the dictionary and the color is the value.

n_top_enriched_gp_start_idx (int (default: 0)) – Number of top enriched gene program from which to start the creation of plots.

n_top_enriched_gp_end_idx (int (default: 10)) – Number of top enriched gene program at which to stop the creation of plots.

feature_spaces (list (default: ['latent'])) – List of feature spaces used for the info plots. Can be ´latent´ to use the latent embeddings for the plots, or it can be any of the samples stored in ´adata.obs[sample_key]´ to use the respective physical feature space for the plots.

n_top_genes_per_gp (int (default: 3)) – Number of top genes per gp to be considered in the info plots.

n_top_peaks_per_gp (int (default: 0)) – Number of top peaks per gp to be considered in the info plots. If ´>0´, requires the model to be trained inlcuding ATAC modality.

scale_omics_ft (bool (default: False)) – If ´True´, scale genes and peaks before plotting.

save_figs (bool (default: False)) – If ´True´, save the figures.

figure_folder_path (str (default: '')) – Folder path where the figures will be saved.

file_format (str (default: 'png')) – Format with which the figures will be saved.

spot_size (float (default: 30.0)) – Spot size used for the spatial plots.

© Copyright 2025, Sebastian Birk..

**Examples:**

Example 1 (unknown):
```unknown
NicheCompass
```

---
