# Scvitools-Docs-Truly-Complete - Tutorials Advanced

**Pages:** 8

---

## MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/Tahoe100_mrVI_lamin.html

**Contents:**
- MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader
- Contents
- MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader#
- Get the data#
- Train mrVI with LaminDB#
- Compare results#

MrVI (Multi-resolution Variational Inference) is a model for analyzing multi-sample single-cell RNA-seq data. This tutorial show how to do run MrVI in PyTorch version over the Tahoe100M cells dataset and perform basic analysis, using Lamin custom dataloader.

We start by downloading the model from its hub in order to use its metadata Note that the model is very large therefore it will take time to being download.

In the next part we are creating artifacts from a subset of 1M cells per plate (and 5 plates) from the dataset and unite them to a collection. Artifacts and collections are the ways lamindb interactes with the data. From this point forward we will not use adatas again. The tutorial assumed those files were already ready (see for how to here)

we can now define the batch and data loader which replaces the default AnnDataloder of and use that on MRVI model.

We will initialize the MRVI model with its “pytorch” backend. A JAX backend version can be also be used using backend=”jax”.

We removed the count layer from the adata therefore we cant run PCA like before

We also didnt use the metadata

Train a scVI model using Anncollection dataloader wrapper

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import gc
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
from scvi.dataloaders import MappedCollectionDataModule
from scvi.external import MRVI

run_autotune = False
```

Example 4 (python):
```python
import gc
import tempfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import scvi.hub
import seaborn as sns
import torch
from scvi.dataloaders import MappedCollectionDataModule
from scvi.external import MRVI

run_autotune = False
```

Example 5 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 6 (python):
```python
# import inspect
# print(inspect.getsource(MRVI))
```

Example 7 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 8 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 9 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 10 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection
```

Example 11 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 12 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 13 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 14 (unknown):
```unknown
Last run with scvi-tools version: 1.3.3
```

Example 15 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 16 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 17 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 18 (python):
```python
pd.set_option("display.max_rows", 50)
pd.set_option("display.max_columns", 50)
pd.set_option("display.width", 1000)
```

Example 19 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 20 (unknown):
```unknown
# get the hub data
tahoe_hubmodel = scvi.hub.HubModel.pull_from_huggingface_hub(
    repo_name="vevotx/Tahoe-100M-SCVI-v1", cache_dir="."
)
```

Example 21 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 22 (python):
```python
tahoe_hubmodel.model.adata.obs.head()
```

Example 23 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 24 (unknown):
```unknown
INFO     Loading model...                                                                                          
INFO     File ./models--vevotx--Tahoe-100M-SCVI-v1/snapshots/b5283a73fbbed812a95264ace360da538b20af89/model.pt     
         already downloaded
```

Example 25 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 26 (python):
```python
# Load Cell Line Metadata
cell_lines = pd.read_csv(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/cell_line_metadata.h5ad"
)
cell_lines.head()
```

Example 27 (unknown):
```unknown
# Init Lamin instance
ln.track()
```

Example 28 (unknown):
```unknown
# Init Lamin instance
ln.track()
```

Example 29 (unknown):
```unknown
→ loaded Transform('GMYJf4FqDHnZ0000'), re-started Run('5FGprgCv...') at 2025-08-20 15:14:06 UTC
• recommendation: to identify the notebook across renames, pass the uid: ln.track("GMYJf4FqDHnZ")
```

Example 30 (unknown):
```unknown
→ loaded Transform('GMYJf4FqDHnZ0000'), re-started Run('5FGprgCv...') at 2025-08-20 15:14:06 UTC
• recommendation: to identify the notebook across renames, pass the uid: ln.track("GMYJf4FqDHnZ")
```

Example 31 (python):
```python
# We make a collection of artifactos from files that are stored on disk
artifact1 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate1.h5ad",
    key="part_1.h5ad",
).save()
artifact2 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate2.h5ad",
    key="part_2.h5ad",
).save()
artifact3 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate3.h5ad",
    key="part_3.h5ad",
).save()
artifact4 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate4.h5ad",
    key="part_4.h5ad",
).save()
artifact5 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_rand.h5ad",
    key="part_5.h5ad",
).save()
```

Example 32 (python):
```python
# We make a collection of artifactos from files that are stored on disk
artifact1 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate1.h5ad",
    key="part_1.h5ad",
).save()
artifact2 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate2.h5ad",
    key="part_2.h5ad",
).save()
artifact3 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate3.h5ad",
    key="part_3.h5ad",
).save()
artifact4 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_plate4.h5ad",
    key="part_4.h5ad",
).save()
artifact5 = ln.Artifact.from_anndata(
    "/home/access/PycharmProjects/scvi-tools/Tahoe100M/tahoe100m_sample_1000000_rand.h5ad",
    key="part_5.h5ad",
).save()
```

Example 33 (unknown):
```unknown
! calling anonymously, will miss private instances
→ returning existing artifact with same hash: Artifact(uid='sBdR09Afz0MqbLu50002', is_latest=True, key='part_1.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17933581240, hash='fmr6LyB4ySH0Q7vA_zCZMy', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:38 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='6PuwYTVC0rc8ik9h0002', is_latest=True, key='part_2.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=19205241784, hash='Kd0DjdW_GFI2QXzeaFePJ2', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:49 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='Y4Ht6CkaiGsXWWTJ0000', is_latest=True, key='part_3.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15146243320, hash='f3_p_AkcSfh-P2aKlmOkeC', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:00 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='GBKhWVRoRltw7UZk0001', is_latest=True, key='part_4.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15207127144, hash='rJLJdKpkSvkvB-ks7A2z3e', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:11 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='NBFiWx43U3hNm4dR0001', is_latest=True, key='part_5.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17240836184, hash='7RX84cxLdX92Sb9Cu74ZjF', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:20 UTC); to track this artifact as an input, use: ln.Artifact.get()
```

Example 34 (unknown):
```unknown
! calling anonymously, will miss private instances
→ returning existing artifact with same hash: Artifact(uid='sBdR09Afz0MqbLu50002', is_latest=True, key='part_1.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17933581240, hash='fmr6LyB4ySH0Q7vA_zCZMy', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:38 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='6PuwYTVC0rc8ik9h0002', is_latest=True, key='part_2.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=19205241784, hash='Kd0DjdW_GFI2QXzeaFePJ2', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:24:49 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='Y4Ht6CkaiGsXWWTJ0000', is_latest=True, key='part_3.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15146243320, hash='f3_p_AkcSfh-P2aKlmOkeC', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:00 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='GBKhWVRoRltw7UZk0001', is_latest=True, key='part_4.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=15207127144, hash='rJLJdKpkSvkvB-ks7A2z3e', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:11 UTC); to track this artifact as an input, use: ln.Artifact.get()
→ returning existing artifact with same hash: Artifact(uid='NBFiWx43U3hNm4dR0001', is_latest=True, key='part_5.h5ad', suffix='.h5ad', kind='dataset', otype='AnnData', size=17240836184, hash='7RX84cxLdX92Sb9Cu74ZjF', n_observations=1000000, branch_id=1, space_id=1, storage_id=1, run_id=2, created_by_id=1, created_at=2025-08-07 13:25:20 UTC); to track this artifact as an input, use: ln.Artifact.get()
```

Example 35 (unknown):
```unknown
collection = ln.Collection([artifact1, artifact2, artifact3, artifact4, artifact5], key="gather")
collection.save()
```

Example 36 (unknown):
```unknown
collection = ln.Collection([artifact1, artifact2, artifact3, artifact4, artifact5], key="gather")
collection.save()
```

Example 37 (unknown):
```unknown
! returning existing collection with same hash: Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC); if you intended to query to track this collection as an input, use: ln.Collection.get()
```

Example 38 (unknown):
```unknown
! returning existing collection with same hash: Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC); if you intended to query to track this collection as an input, use: ln.Collection.get()
```

Example 39 (unknown):
```unknown
Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC)
```

Example 40 (unknown):
```unknown
Collection(uid='6IASvDXmFbji3Uzu000Q', is_latest=True, key='gather', hash='5K17S6WOKo9udA6RiGW4Lw', branch_id=1, space_id=1, created_by_id=1, run_id=2, created_at=2025-08-07 13:25:33 UTC)
```

Example 41 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 42 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 43 (unknown):
```unknown
datamodule = MappedCollectionDataModule(
    collection,
    batch_key="plate",
    sample_key="sample",
    batch_size=1024,
    shuffle=True,
    join="inner",
    model_name="TorchMRVI",
    collection_val=collection,
)
```

Example 44 (unknown):
```unknown
datamodule = MappedCollectionDataModule(
    collection,
    batch_key="plate",
    sample_key="sample",
    batch_size=1024,
    shuffle=True,
    join="inner",
    model_name="TorchMRVI",
    collection_val=collection,
)
```

Example 45 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 46 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 47 (unknown):
```unknown
5000000 62710 14
```

Example 48 (unknown):
```unknown
5000000 62710 14
```

Example 49 (unknown):
```unknown
# Init the model
model = MRVI(registry=datamodule.registry, backend="torch")
```

Example 50 (unknown):
```unknown
# Init the model
model = MRVI(registry=datamodule.registry, backend="torch")
```

Example 51 (python):
```python
# Training the model (for 5M cells will take 1 day+ with early stopping - better to cancel it)
import time

gc.collect()
start = time.time()
model.train(
    max_epochs=50,
    # early_stopping=True,
    plan_kwargs={"lr": 1e-3, "n_epochs_kl_warmup": 40},
    datamodule=datamodule,
    batch_size=1024,
    # early_stopping_patience=5,
    # check_val_every_n_epoch=1,
    # datasplitter_kwargs={
    #    "external_indexing": [np.array(train_ind), np.array(valid_ind)]
    # }
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 52 (python):
```python
# Training the model (for 5M cells will take 1 day+ with early stopping - better to cancel it)
import time

gc.collect()
start = time.time()
model.train(
    max_epochs=50,
    # early_stopping=True,
    plan_kwargs={"lr": 1e-3, "n_epochs_kl_warmup": 40},
    datamodule=datamodule,
    batch_size=1024,
    # early_stopping_patience=5,
    # check_val_every_n_epoch=1,
    # datasplitter_kwargs={
    #    "external_indexing": [np.array(train_ind), np.array(valid_ind)]
    # }
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 53 (unknown):
```unknown
Elapsed time: 75375.09 seconds
```

Example 54 (unknown):
```unknown
Elapsed time: 75375.09 seconds
```

Example 55 (unknown):
```unknown
model.history.keys()
```

Example 56 (unknown):
```unknown
model.history.keys()
```

Example 57 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'validation_loss', 'elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation', 'kl_global_validation', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 58 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'validation_loss', 'elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation', 'kl_global_validation', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 59 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 60 (python):
```python
plt.plot(model.history["elbo_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation ELBO")
plt.show()
```

Example 61 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 62 (python):
```python
plt.plot(model.history["reconstruction_loss_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation reconstruction_loss")
plt.show()
```

Example 63 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 64 (python):
```python
plt.plot(model.history["kl_local_validation"])
plt.xlabel("Epoch")
plt.ylabel("Validation KL")
plt.show()
```

Example 65 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 66 (python):
```python
plt.plot(model.history["elbo_train"])
plt.xlabel("Epoch")
plt.ylabel("Training ELBO")
plt.show()
```

Example 67 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 68 (python):
```python
plt.plot(model.history["kl_local_train"])
plt.xlabel("Epoch")
plt.ylabel("Training KL")
plt.show()
```

Example 69 (unknown):
```unknown
# Save the model
model.save(
    "mrvi_torch_tahoe100_lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule
)
```

Example 70 (unknown):
```unknown
# Save the model
model.save(
    "mrvi_torch_tahoe100_lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule
)
```

Example 71 (python):
```python
# Load the model
# model = MRVI.load("mrvi_torch_tahoe100_lamin_model", adata=False)
```

Example 72 (python):
```python
# Load the model
# model = MRVI.load("mrvi_torch_tahoe100_lamin_model", adata=False)
```

Example 73 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
adata
```

Example 74 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
adata
```

Example 75 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 76 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 77 (python):
```python
adata.obs.plate.value_counts()
```

Example 78 (python):
```python
adata.obs.plate.value_counts()
```

Example 79 (unknown):
```unknown
plate
plate4     1141125
plate2     1084672
plate3     1056448
plate1     1028224
plate5      125045
plate10     112896
plate12     112896
plate11      84672
plate9       56450
plate7       56450
plate14      56448
plate6       28225
plate8       28225
plate13      28224
Name: count, dtype: int64
```

Example 80 (unknown):
```unknown
plate
plate4     1141125
plate2     1084672
plate3     1056448
plate1     1028224
plate5      125045
plate10     112896
plate12     112896
plate11      84672
plate9       56450
plate7       56450
plate14      56448
plate6       28225
plate8       28225
plate13      28224
Name: count, dtype: int64
```

Example 81 (python):
```python
# merge metadata (will add memory)
# adata.obs = adata.obs.merge(tahoe_hubmodel.model.adata.obs[["Cell_Name_Vevo",
# "dataset","phase","observed_lib_size","S_score","G2M_score","sublibrary"]],
# how='left', left_on='BARCODE_SUB_LIB_ID', right_index=True)
```

Example 82 (python):
```python
# merge metadata (will add memory)
# adata.obs = adata.obs.merge(tahoe_hubmodel.model.adata.obs[["Cell_Name_Vevo",
# "dataset","phase","observed_lib_size","S_score","G2M_score","sublibrary"]],
# how='left', left_on='BARCODE_SUB_LIB_ID', right_index=True)
```

Example 83 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 84 (unknown):
```unknown
AnnData object with n_obs × n_vars = 5000000 × 62710
    obs: 'drug', 'sample', 'BARCODE_SUB_LIB_ID', 'cell_line_id', 'moa-fine', 'canonical_smiles', 'pubchem_cid', 'plate', 'mean_gene_count', 'mean_tscp_count', 'mean_mread_count', 'mean_pcnt_mito', 'drugname_drugconc', 'targets', 'moa-broad', 'human-approved', 'clinical-trials', 'gpt-notes-approval', 'artifact_uid'
```

Example 85 (python):
```python
# In order to save memory for the sake of this tutorial we drop the
# count matrix from this adata (like done during minification)
from scipy.sparse import csr_matrix

del adata.raw
adata.X = csr_matrix(adata.X.shape)
```

Example 86 (python):
```python
# In order to save memory for the sake of this tutorial we drop the
# count matrix from this adata (like done during minification)
from scipy.sparse import csr_matrix

del adata.raw
adata.X = csr_matrix(adata.X.shape)
```

Example 87 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader(
    batch_size=1024, parallel_cpu_count=5, shuffle=False
)
```

Example 88 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader(
    batch_size=1024, parallel_cpu_count=5, shuffle=False
)
```

Example 89 (unknown):
```unknown
gc.collect()
```

Example 90 (unknown):
```unknown
gc.collect()
```

Example 91 (unknown):
```unknown
latent_representation = model.get_latent_representation(
    give_z=False, dataloader=inference_dataloader
)
```

Example 92 (unknown):
```unknown
latent_representation = model.get_latent_representation(
    give_z=False, dataloader=inference_dataloader
)
```

Example 93 (python):
```python
latent_representation.shape
```

Example 94 (python):
```python
latent_representation.shape
```

Example 95 (unknown):
```unknown
(5000000, 10)
```

Example 96 (unknown):
```unknown
(5000000, 10)
```

Example 97 (python):
```python
# adata.layers["counts"] = adata.X.copy()  # preserve counts
# sc.pp.normalize_total(adata, target_sum=1e4)
# sc.pp.log1p(adata)
# adata.raw = adata  # freeze the state in `.raw`
```

Example 98 (python):
```python
# adata.layers["counts"] = adata.X.copy()  # preserve counts
# sc.pp.normalize_total(adata, target_sum=1e4)
# sc.pp.log1p(adata)
# adata.raw = adata  # freeze the state in `.raw`
```

Example 99 (python):
```python
# run PCA then generate UMAP plots
# sc.tl.pca(adata)
# sc.pp.neighbors(adata)
# sc.tl.umap(adata, min_dist=0.1)
```

Example 100 (python):
```python
# run PCA then generate UMAP plots
# sc.tl.pca(adata)
# sc.pp.neighbors(adata)
# sc.tl.umap(adata, min_dist=0.1)
```

Example 101 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["plate", "cell_line_id"],
#    ncols=2,
#    frameon=False,
# )
```

Example 102 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["plate", "cell_line_id"],
#    ncols=2,
#    frameon=False,
# )
```

Example 103 (python):
```python
adata.obsm["X_mrVI_Torch_Lamin"] = latent_representation
```

Example 104 (python):
```python
adata.obsm["X_mrVI_Torch_Lamin"] = latent_representation
```

Example 105 (python):
```python
# Subsample the adata to save time and memory
adata_subsampled = adata[
    list(np.random.choice(np.arange(adata.n_obs), size=100000, replace=False)), :
].copy()
```

Example 106 (python):
```python
# Subsample the adata to save time and memory
adata_subsampled = adata[
    list(np.random.choice(np.arange(adata.n_obs), size=100000, replace=False)), :
].copy()
```

Example 107 (python):
```python
adata_subsampled.obsm["X_mrVI_Torch_Lamin"].shape
```

Example 108 (python):
```python
adata_subsampled.obsm["X_mrVI_Torch_Lamin"].shape
```

Example 109 (unknown):
```unknown
(100000, 10)
```

Example 110 (unknown):
```unknown
(100000, 10)
```

Example 111 (python):
```python
sc.pp.neighbors(adata_subsampled, use_rep="X_mrVI_Torch_Lamin")
sc.tl.umap(adata_subsampled, min_dist=0.3)
```

Example 112 (python):
```python
sc.pp.neighbors(adata_subsampled, use_rep="X_mrVI_Torch_Lamin")
sc.tl.umap(adata_subsampled, min_dist=0.3)
```

Example 113 (python):
```python
sc.pl.umap(
    adata_subsampled,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 114 (python):
```python
sc.pl.umap(
    adata_subsampled,
    color=["plate", "cell_line_id"],
    frameon=False,
    ncols=2,
)
```

Example 115 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["moa-broad","phase"],
#    frameon=False,
#    ncols=2,
# )
```

Example 116 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["moa-broad","phase"],
#    frameon=False,
#    ncols=2,
# )
```

Example 117 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["observed_lib_size","S_score","G2M_score"],
#    frameon=False,
#    ncols=3,
# )
```

Example 118 (python):
```python
# sc.pl.umap(
#    adata,
#    color=["observed_lib_size","S_score","G2M_score"],
#    frameon=False,
#    ncols=3,
# )
```

Example 119 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 120 (python):
```python
from scib_metrics.benchmark import BatchCorrection, Benchmarker, BioConservation
```

Example 121 (python):
```python
bm = Benchmarker(
    adata[list(np.random.choice(np.arange(adata.n_obs), size=10000, replace=False)), :],
    batch_key="plate",
    bio_conservation_metrics=BioConservation(
        isolated_labels=True,
        nmi_ari_cluster_labels_leiden=True,
        silhouette_label=True,
        clisi_knn=True,
        nmi_ari_cluster_labels_kmeans=True,
    ),
    batch_correction_metrics=BatchCorrection(
        bras=True,
        pcr_comparison=True,
        kbet_per_label=True,
        graph_connectivity=False,
        ilisi_knn=True,
    ),
    label_key="cell_line_id",
    embedding_obsm_keys=["X_mrVI_Torch_Lamin"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 122 (python):
```python
bm = Benchmarker(
    adata[list(np.random.choice(np.arange(adata.n_obs), size=10000, replace=False)), :],
    batch_key="plate",
    bio_conservation_metrics=BioConservation(
        isolated_labels=True,
        nmi_ari_cluster_labels_leiden=True,
        silhouette_label=True,
        clisi_knn=True,
        nmi_ari_cluster_labels_kmeans=True,
    ),
    batch_correction_metrics=BatchCorrection(
        bras=True,
        pcr_comparison=True,
        kbet_per_label=True,
        graph_connectivity=False,
        ilisi_knn=True,
    ),
    label_key="cell_line_id",
    embedding_obsm_keys=["X_mrVI_Torch_Lamin"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 123 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 124 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

---

## Constructing a high-level model — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/dev/model_user_guide.html

**Contents:**
- Constructing a high-level model
- Contents
- Constructing a high-level model#
- A simple model class#
  - Sketch of BaseModelClass#
  - Baseline version of SCVI class#
  - More AnnDataManager Details#
  - The train method#
  - Using External Indices#
  - Save and load#
- Writing methods to query the model#
- Mixing in pre-coded features#
- Summary#

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

At this point we have covered

Data registration via setup_anndata and dataloaders via AnnDataLoader

Building a probabilistic model by subclassing BaseModuleClass

In this tutorial, we will cover the highest-level classes in scvi-tools: the model classes. The main purpose of these classes (e.g., scvi.model.SCVI) is to wrap the actions of module instantiation, training, and subsequent posterior queries of our module into a convenient interface. These model classes are the fundamental objects driving scientific analysis of data with scvi-tools. Out of convention, we will refer to these objects as “models” and the lower-level objects presented in the previous tutorial as “modules”.

Here we will walkthrough an example of building the scvi.model.SCVI class. We will progressively add functionality to the class.

Let us start by providing a high level overview of BaseModelClass that we will inherit. Note that this is pseudocode to provide intuition. We see that BaseModelClass contains some unverisally applicable methods, and some private methods (conventionally starting with _ in Python) that will become useful after training the model.

Let’s now create the simplest possible version of the SCVI class. We inherit the BaseModelClass, and write our __init__ method.

We take care to do the following:

Set the module attribute to be equal to our VAE module, which here is the torch-level version of scVI.

Add a _model_summary_string attr, which will be used as a representation for the model.

Run self.init_params_ = self._get_init_params(locals()), which stores the arguments used to initialize the model, facilitating saving/loading of the model later.

To initialize the VAE, we can use the information in self.summary_stats, which is information that was stored in the anndata object at setup_anndata() time. In this example, we have only exposed n_latent to users through SCVI. In practice, we try to expose only the most relevant parameters, as all other parameters can be accessed by passing model_kwargs.

Finally, we write the setup_anndata class method, which is used to register the appropriate matrices inside the anndata that we will use to load data into the model. This method uses the AnnDataManager class to orchestrate the data registration process. More details about the AnnDataManager can be learned in our data handling tutorial.

Now we explore what we can and cannot do with this model. Let’s get some data and initialize a SCVI instance. Of note, for testing purposes we like to use scvi.data.synthetic_iid() which returns a simple, small anndata object that was already run through setup_anndata().

Above we saw in the setup_anndata() implementation that we ended the function with cls.register_manager(adata_manager). This function stores the newly created AnnDataManager instance in a class-specific dictionary called _setup_adata_manager_store. Specifically, this maps from UUIDs (specific to each AnnData object; stored on adata.uns["_scvi_uuid"]) to AnnDataManager instances instantiated by that class’s setup_anndata() function.

On model initialization, the model instance retrieves the AnnDataManager object specific to the passed in adata.

The AnnDataManager class stores state on data registered with scvi-tools. Since each manager is specific to a single AnnData, each model instance has an AnnDataManager instance for every AnnData object it has interfaced with. In addition to setup_anndata(), new AnnDataManager objects are created via the _validate_anndata() method when called on new AnnData objects (not the AnnData the model instance was initialized with). _validate_anndata() should be called in any method that references data on the AnnData object, via the scvi-tools data handling strategy (e.g. get_latent_representation()). Any instance-specific AnnDataManager objects are stored in a separate class-specific manager store called _per_instance_manager_store, which maps model instance UUIDs (assigned on initialization) and AnnData UUIDs to AnnDataManager instances. This avoids the issue of incorrect AnnDataManager retrieval when working with two model instances working over the same AnnData object.

Additionally, the data registration process can modify or add data on the AnnData object directly. As a result, if calls between two models are interleaved, it is possible that we refer to fields created by another model instance’s data registration incorrectly. In order to avoid this, _validate_anndata() additionally checks the AnnData object for an AnnDataManager-specific UUID stored in adata.uns['_scvi_manager_uuid']. If this UUID is inconsistent with the AnnDataManager fetched from the manager store, this means the data registration must be replayed on the AnnData object before referencing any data on the AnnData. This is automatically done in _validate_anndata().

As a result, we can interleave method calls on two model instances without worrying about this clobbering issue.

A model can be trained simply by calling the train method.

We were able to train this model, as this method is inherited in the class. Let us now take a look at psedocode of the train method of UnsupervisedTrainingMixin. The function of each of these objects is described in the API reference.

We notice two new things:

A training plan (training_plan)

A train runner (runner)

The TrainRunner is a lightweight wrapper of the PyTorch lightning’s Trainer, which is a completely black-box method once a TrainingPlan is defined. So what does the TrainingPlan do?

Configures optimizers (e.g., Adam), learning rate schedulers.

Defines the training step, which runs a minibatch of data through the model and records the loss.

Defines the validation step, same as training step, but for validation data.

Records relevant metrics, such as the ELBO.

In scvi-tools we have scvi.lightning.TrainingPlan, which should cover many use cases, from VAEs and VI, to MLE and MAP estimation. Developers may find that they need a custom TrainingPlan for e.g,. multiple optimizers and complex training scheme. These can be written and used by the model class.

Developers may also overwrite this train method to add custom functionality like Early Stopping (see TOTALVI’s train method). In most cases the higher-level train method can call super().train(), which would be the BaseModelClass train method.

In the previous example, we saw that by selecting the train size proportion in our data, as well as maybe the validation size of it, we automatically got the train / valid/ test splits that will be used during our model training and inference.

However, this is not always the case and we might want to pre-specified our splitting indices. This can be the case for reproducibility reasons or if we want to increase the abundance of rare cell types so we will converge quicker. So it actually matters to have custom indices on a limited compute budget.

There are 2 options to use external indices during model train:

By creating a DataSplitter pre model train

Directly as input to model train using the model datasplitter_kwargs Both methods are practically the same

The input of it is a list of 3 np.arrays (train/valid/test) of integer indices of the data. The train split is always mandatory but the validation and test splits are not (and can be left empty or None), and in any case there must not be duplicates and it should cover the whole data.

If external indices are used it will bypass any tain or valid size or proportion.

train_ind=np.array([1,2,3]) valid_ind=np.array([4,5,6]) test_ind=np.array(None)

We can also save and load this model object, as it follows the expected structure.

So we have a model that wraps a module that has been trained. How can we get information out of the module and present in cleanly to our users? Let’s implement a simple example: getting the latent representation out of the VAE.

This method has the following structure:

Validate the user-supplied data

Iterate over the data loader and feed into the VAE, getting the tensor of interest out of the VAE.

Validating the anndata is critical to the user experience. If None is passed it just returns the anndata used to initialize the model, but if a different object is passed, it checks that this new object is equivalent in structure to the anndata passed to the model. We took great care in engineering this function so as to allow passing anndata objects with potentially missing categories (e.g., model was trained on batches ["A", "B", "C"], but the passed anndata only has ["B", "C"]). These sorts of checks will ensure that your module will see data that it expects, and the user will get the results they expect without advanced data manipulations.

As a convention, we like to keep the module code as bare as possible and leave all posterior manipulation of module tensors to the model class methods. However, it would have been possible to write a get_z method in the module, and just have the model class that method.

We have a number of Mixin classes that can add functionality to your model through inheritance. Here we demonstrate the VAEMixin class.

Let’s try to get the latent representation from the object we already created.

This method becomes avaialble once the VAEMixin is inherited. Here’s an overview of the mixin methods, which are coded generally enough that they should be broadly useful to those building VAEs.

Let’s now inherit the mixin into our SCVI class.

We learned the structure of the high-level model classes in scvi-tools, and learned how a simple version of SCVI is implemented.

Questions? Comments? Keep the discussion going on our forum

Constructing a probabilistic module

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
BaseModelClass
```

Example 2 (unknown):
```unknown
AnnDataManager
```

Example 3 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 4 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 5 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 6 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 7 (python):
```python
import os
import tempfile
from collections.abc import Sequence

import numpy as np
import scvi
import torch
from anndata import AnnData
from scvi import REGISTRY_KEYS
from scvi.data import AnnDataManager
from scvi.data.fields import (
    CategoricalJointObsField,
    CategoricalObsField,
    LayerField,
    NumericalJointObsField,
    NumericalObsField,
)
from scvi.model.base import BaseModelClass, UnsupervisedTrainingMixin, VAEMixin
from scvi.module import VAE
```

Example 8 (python):
```python
import os
import tempfile
from collections.abc import Sequence

import numpy as np
import scvi
import torch
from anndata import AnnData
from scvi import REGISTRY_KEYS
from scvi.data import AnnDataManager
from scvi.data.fields import (
    CategoricalJointObsField,
    CategoricalObsField,
    LayerField,
    NumericalJointObsField,
    NumericalObsField,
)
from scvi.model.base import BaseModelClass, UnsupervisedTrainingMixin, VAEMixin
from scvi.module import VAE
```

Example 9 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 10 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 11 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 12 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 13 (unknown):
```unknown
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 14 (unknown):
```unknown
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 15 (unknown):
```unknown
setup_anndata
```

Example 16 (unknown):
```unknown
AnnDataLoader
```

Example 17 (unknown):
```unknown
BaseModuleClass
```

Example 18 (unknown):
```unknown
scvi.model.SCVI
```

Example 19 (unknown):
```unknown
scvi.model.SCVI
```

Example 20 (unknown):
```unknown
BaseModelClass
```

Example 21 (unknown):
```unknown
BaseModelClass
```

Example 22 (unknown):
```unknown
BaseModelClass
```

Example 23 (python):
```python
class MyModel(UnsupervisedTrainingMixin, BaseModelClass):
    def __init__(self, adata):
        # sets some basic attributes like is_trained_
        # record the setup_dict registered in the adata
        self.adata = adata
        self.scvi_setup_dict_ = adata.uns["_scvi"]
        self.summary_stats = self.scvi_setup_dict_["summary_stats"]

    def _validate_anndata(self, adata):
        # check that anndata is equivalent by comparing
        # to the initial setup_dict
        pass

    def _make_dataloader(self, adata):
        # return a dataloader to iterate over adata
        pass

    def train(self):
        # Universal train method provided by UnsupservisedTrainingMixin
        # BaseModelClass does not come with train
        # In general train methods are straightforward to compose manually
        pass

    def save(self):
        # universal save method
        # saves modules, anndata setup dict, and attributes ending with _
        pass

    def load(self):
        # universal load method
        pass

    @classmethod
    def setup_anndata(cls, adata):
        # anndata registration method
        pass
```

Example 24 (python):
```python
class MyModel(UnsupervisedTrainingMixin, BaseModelClass):
    def __init__(self, adata):
        # sets some basic attributes like is_trained_
        # record the setup_dict registered in the adata
        self.adata = adata
        self.scvi_setup_dict_ = adata.uns["_scvi"]
        self.summary_stats = self.scvi_setup_dict_["summary_stats"]

    def _validate_anndata(self, adata):
        # check that anndata is equivalent by comparing
        # to the initial setup_dict
        pass

    def _make_dataloader(self, adata):
        # return a dataloader to iterate over adata
        pass

    def train(self):
        # Universal train method provided by UnsupservisedTrainingMixin
        # BaseModelClass does not come with train
        # In general train methods are straightforward to compose manually
        pass

    def save(self):
        # universal save method
        # saves modules, anndata setup dict, and attributes ending with _
        pass

    def load(self):
        # universal load method
        pass

    @classmethod
    def setup_anndata(cls, adata):
        # anndata registration method
        pass
```

Example 25 (unknown):
```unknown
BaseModelClass
```

Example 26 (unknown):
```unknown
_model_summary_string
```

Example 27 (unknown):
```unknown
self.init_params_ = self._get_init_params(locals())
```

Example 28 (unknown):
```unknown
self.summary_stats
```

Example 29 (unknown):
```unknown
setup_anndata()
```

Example 30 (unknown):
```unknown
model_kwargs
```

Example 31 (unknown):
```unknown
setup_anndata
```

Example 32 (unknown):
```unknown
AnnDataManager
```

Example 33 (unknown):
```unknown
AnnDataManager
```

Example 34 (python):
```python
class SCVI(UnsupervisedTrainingMixin, BaseModelClass):
    """single-cell Variational Inference [Lopez18]_."""

    def __init__(
        self,
        adata: AnnData,
        n_latent: int = 10,
        **model_kwargs,
    ):
        super().__init__(adata)

        self.module = VAE(
            n_input=self.summary_stats["n_vars"],
            n_batch=self.summary_stats["n_batch"],
            n_latent=n_latent,
            **model_kwargs,
        )
        self._model_summary_string = (
            f"SCVI Model with the following params: \nn_latent: {n_latent}"
        )
        self.init_params_ = self._get_init_params(locals())

    @classmethod
    def setup_anndata(
        cls,
        adata: AnnData,
        batch_key: str | None = None,
        layer: str | None = None,
        **kwargs,
    ) -> AnnData | None:
        setup_method_args = cls._get_setup_method_args(**locals())
        anndata_fields = [
            LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
            CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
            # Dummy fields required for VAE class.
            CategoricalObsField(REGISTRY_KEYS.LABELS_KEY, None),
            NumericalObsField(REGISTRY_KEYS.SIZE_FACTOR_KEY, None, required=False),
            CategoricalJointObsField(REGISTRY_KEYS.CAT_COVS_KEY, None),
            NumericalJointObsField(REGISTRY_KEYS.CONT_COVS_KEY, None),
        ]
        adata_manager = AnnDataManager(fields=anndata_fields, setup_method_args=setup_method_args)
        adata_manager.register_fields(adata, **kwargs)
        cls.register_manager(adata_manager)
```

Example 35 (python):
```python
class SCVI(UnsupervisedTrainingMixin, BaseModelClass):
    """single-cell Variational Inference [Lopez18]_."""

    def __init__(
        self,
        adata: AnnData,
        n_latent: int = 10,
        **model_kwargs,
    ):
        super().__init__(adata)

        self.module = VAE(
            n_input=self.summary_stats["n_vars"],
            n_batch=self.summary_stats["n_batch"],
            n_latent=n_latent,
            **model_kwargs,
        )
        self._model_summary_string = (
            f"SCVI Model with the following params: \nn_latent: {n_latent}"
        )
        self.init_params_ = self._get_init_params(locals())

    @classmethod
    def setup_anndata(
        cls,
        adata: AnnData,
        batch_key: str | None = None,
        layer: str | None = None,
        **kwargs,
    ) -> AnnData | None:
        setup_method_args = cls._get_setup_method_args(**locals())
        anndata_fields = [
            LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
            CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
            # Dummy fields required for VAE class.
            CategoricalObsField(REGISTRY_KEYS.LABELS_KEY, None),
            NumericalObsField(REGISTRY_KEYS.SIZE_FACTOR_KEY, None, required=False),
            CategoricalJointObsField(REGISTRY_KEYS.CAT_COVS_KEY, None),
            NumericalJointObsField(REGISTRY_KEYS.CONT_COVS_KEY, None),
        ]
        adata_manager = AnnDataManager(fields=anndata_fields, setup_method_args=setup_method_args)
        adata_manager.register_fields(adata, **kwargs)
        cls.register_manager(adata_manager)
```

Example 36 (unknown):
```unknown
scvi.data.synthetic_iid()
```

Example 37 (unknown):
```unknown
setup_anndata()
```

Example 38 (python):
```python
adata = scvi.data.synthetic_iid()
adata
```

Example 39 (python):
```python
adata = scvi.data.synthetic_iid()
adata
```

Example 40 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'
```

Example 41 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels'
    uns: 'protein_names'
    obsm: 'protein_expression', 'accessibility'
```

Example 42 (unknown):
```unknown
setup_anndata()
```

Example 43 (python):
```python
cls.register_manager(adata_manager)
```

Example 44 (unknown):
```unknown
AnnDataManager
```

Example 45 (python):
```python
_setup_adata_manager_store
```

Example 46 (python):
```python
adata.uns["_scvi_uuid"]
```

Example 47 (unknown):
```unknown
AnnDataManager
```

Example 48 (unknown):
```unknown
setup_anndata()
```

Example 49 (unknown):
```unknown
AnnDataManager
```

Example 50 (python):
```python
SCVI.setup_anndata(adata, batch_key="batch")
print(f"adata UUID (assigned by setup_anndata): {adata.uns['_scvi_uuid']}")
print(f"AnnDataManager: {SCVI._setup_adata_manager_store[adata.uns['_scvi_uuid']]}")
model = SCVI(adata)
model
```

Example 51 (python):
```python
SCVI.setup_anndata(adata, batch_key="batch")
print(f"adata UUID (assigned by setup_anndata): {adata.uns['_scvi_uuid']}")
print(f"AnnDataManager: {SCVI._setup_adata_manager_store[adata.uns['_scvi_uuid']]}")
model = SCVI(adata)
model
```

Example 52 (python):
```python
adata UUID (assigned by setup_anndata): 7a3f9a64-8a46-485d-861e-f568f03d23d1
AnnDataManager: <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>
```

Example 53 (python):
```python
adata UUID (assigned by setup_anndata): 7a3f9a64-8a46-485d-861e-f568f03d23d1
AnnDataManager: <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>
```

Example 54 (unknown):
```unknown
SCVI Model with the following params: 
n_latent: 10
Training status: Not Trained
```

Example 55 (unknown):
```unknown
AnnDataManager
```

Example 56 (unknown):
```unknown
AnnDataManager
```

Example 57 (unknown):
```unknown
AnnDataManager
```

Example 58 (unknown):
```unknown
setup_anndata()
```

Example 59 (unknown):
```unknown
AnnDataManager
```

Example 60 (unknown):
```unknown
_validate_anndata()
```

Example 61 (unknown):
```unknown
_validate_anndata()
```

Example 62 (unknown):
```unknown
get_latent_representation()
```

Example 63 (unknown):
```unknown
AnnDataManager
```

Example 64 (unknown):
```unknown
_per_instance_manager_store
```

Example 65 (unknown):
```unknown
AnnDataManager
```

Example 66 (unknown):
```unknown
AnnDataManager
```

Example 67 (python):
```python
print(f"model instance UUID: {model.id}")
print(f"adata UUID: {adata.uns['_scvi_uuid']}")
print(
    "AnnDataManager for adata: "
    f"{SCVI._per_instance_manager_store[model.id][adata.uns['_scvi_uuid']]}"
)  # { model instance UUID: { adata UUID: AnnDataManager } }
```

Example 68 (python):
```python
print(f"model instance UUID: {model.id}")
print(f"adata UUID: {adata.uns['_scvi_uuid']}")
print(
    "AnnDataManager for adata: "
    f"{SCVI._per_instance_manager_store[model.id][adata.uns['_scvi_uuid']]}"
)  # { model instance UUID: { adata UUID: AnnDataManager } }
```

Example 69 (python):
```python
model instance UUID: bf94f90a-2ad9-4586-a049-c155dba65c74
adata UUID: 7a3f9a64-8a46-485d-861e-f568f03d23d1
AnnDataManager for adata: <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>
```

Example 70 (python):
```python
model instance UUID: bf94f90a-2ad9-4586-a049-c155dba65c74
adata UUID: 7a3f9a64-8a46-485d-861e-f568f03d23d1
AnnDataManager for adata: <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>
```

Example 71 (python):
```python
adata2 = scvi.data.synthetic_iid()
model._validate_anndata(adata2)
```

Example 72 (python):
```python
adata2 = scvi.data.synthetic_iid()
model._validate_anndata(adata2)
```

Example 73 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 74 (unknown):
```unknown
INFO     Input AnnData not setup with scvi-tools. attempting to transfer AnnData setup
```

Example 75 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch', '_scvi_labels'
    uns: 'protein_names', '_scvi_uuid', '_scvi_manager_uuid'
    obsm: 'protein_expression', 'accessibility'
```

Example 76 (unknown):
```unknown
AnnData object with n_obs × n_vars = 400 × 100
    obs: 'batch', 'labels', '_scvi_batch', '_scvi_labels'
    uns: 'protein_names', '_scvi_uuid', '_scvi_manager_uuid'
    obsm: 'protein_expression', 'accessibility'
```

Example 77 (python):
```python
print(f"adata2 UUID: {adata.uns['_scvi_uuid']}")
print(
    f"Model instance specific manager store: {SCVI._per_instance_manager_store[model.id]}"
)  # { model instance UUID: { adata UUID: AnnDataManager } }
```

Example 78 (python):
```python
print(f"adata2 UUID: {adata.uns['_scvi_uuid']}")
print(
    f"Model instance specific manager store: {SCVI._per_instance_manager_store[model.id]}"
)  # { model instance UUID: { adata UUID: AnnDataManager } }
```

Example 79 (python):
```python
adata2 UUID: 7a3f9a64-8a46-485d-861e-f568f03d23d1
Model instance specific manager store: {'7a3f9a64-8a46-485d-861e-f568f03d23d1': <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>, 'd5f035c9-8fbb-4f78-b41f-9c24797f1d12': <scvi.data._manager.AnnDataManager object at 0x708dee1bb560>}
```

Example 80 (python):
```python
adata2 UUID: 7a3f9a64-8a46-485d-861e-f568f03d23d1
Model instance specific manager store: {'7a3f9a64-8a46-485d-861e-f568f03d23d1': <scvi.data._manager.AnnDataManager object at 0x708dedb56c00>, 'd5f035c9-8fbb-4f78-b41f-9c24797f1d12': <scvi.data._manager.AnnDataManager object at 0x708dee1bb560>}
```

Example 81 (unknown):
```unknown
_validate_anndata()
```

Example 82 (unknown):
```unknown
AnnDataManager
```

Example 83 (python):
```python
adata.uns['_scvi_manager_uuid']
```

Example 84 (unknown):
```unknown
AnnDataManager
```

Example 85 (unknown):
```unknown
_validate_anndata()
```

Example 86 (python):
```python
SCVI.setup_anndata(adata, batch_key=None)  # No batch correction.
model2 = SCVI(adata)
print(f"Manager UUID: {model2.adata_manager.id}")
print(f"Last setup with manager UUID: {adata.uns['_scvi_manager_uuid']}")
print(f"Encoded batch obs field: {adata.obs['_scvi_batch']}")
```

Example 87 (python):
```python
SCVI.setup_anndata(adata, batch_key=None)  # No batch correction.
model2 = SCVI(adata)
print(f"Manager UUID: {model2.adata_manager.id}")
print(f"Last setup with manager UUID: {adata.uns['_scvi_manager_uuid']}")
print(f"Encoded batch obs field: {adata.obs['_scvi_batch']}")
```

Example 88 (unknown):
```unknown
Manager UUID: 5892a091-1c7f-4db0-9562-2f38cf71631e
Last setup with manager UUID: 5892a091-1c7f-4db0-9562-2f38cf71631e
Encoded batch obs field: 0      0
1      0
2      0
3      0
4      0
      ..
395    0
396    0
397    0
398    0
399    0
Name: _scvi_batch, Length: 400, dtype: int8
```

Example 89 (unknown):
```unknown
Manager UUID: 5892a091-1c7f-4db0-9562-2f38cf71631e
Last setup with manager UUID: 5892a091-1c7f-4db0-9562-2f38cf71631e
Encoded batch obs field: 0      0
1      0
2      0
3      0
4      0
      ..
395    0
396    0
397    0
398    0
399    0
Name: _scvi_batch, Length: 400, dtype: int8
```

Example 90 (python):
```python
model._validate_anndata(adata)  # Replays registration on adata
print(f"Manager UUID: {model.adata_manager.id}")
print(f"Last setup with manager UUID: {adata.uns['_scvi_manager_uuid']}")
print(f"Encoded batch obs field: {adata.obs['_scvi_batch']}")
```

Example 91 (python):
```python
model._validate_anndata(adata)  # Replays registration on adata
print(f"Manager UUID: {model.adata_manager.id}")
print(f"Last setup with manager UUID: {adata.uns['_scvi_manager_uuid']}")
print(f"Encoded batch obs field: {adata.obs['_scvi_batch']}")
```

Example 92 (unknown):
```unknown
Manager UUID: 7283c013-a663-41a5-91ef-4ffdc885e51e
Last setup with manager UUID: 7283c013-a663-41a5-91ef-4ffdc885e51e
Encoded batch obs field: 0      0
1      0
2      0
3      0
4      0
      ..
395    1
396    1
397    1
398    1
399    1
Name: _scvi_batch, Length: 400, dtype: int8
```

Example 93 (unknown):
```unknown
Manager UUID: 7283c013-a663-41a5-91ef-4ffdc885e51e
Last setup with manager UUID: 7283c013-a663-41a5-91ef-4ffdc885e51e
Encoded batch obs field: 0      0
1      0
2      0
3      0
4      0
      ..
395    1
396    1
397    1
398    1
399    1
Name: _scvi_batch, Length: 400, dtype: int8
```

Example 94 (unknown):
```unknown
model.train(max_epochs=20)
```

Example 95 (unknown):
```unknown
model.train(max_epochs=20)
```

Example 96 (unknown):
```unknown
UnsupervisedTrainingMixin
```

Example 97 (python):
```python
def train(
    self,
    max_epochs: Optional[int] = 100,
    train_size: float = 0.9,
    **kwargs,
):
    """Train the model."""
    # object to make train/test/val dataloaders
    data_splitter = DataSplitter(
        self.adata,
        train_size=train_size,
        validation_size=validation_size,
        batch_size=batch_size,
    )
    # defines optimizers, training step, val step, logged metrics
    training_plan = TrainingPlan(
        self.module,
        len(data_splitter.train_idx),
    )
    # creates Trainer, pre and post training procedures (Trainer.fit())
    runner = TrainRunner(
        self,
        training_plan=training_plan,
        data_splitter=data_splitter,
        max_epochs=max_epochs,
        **kwargs,
    )
    return runner()
```

Example 98 (python):
```python
def train(
    self,
    max_epochs: Optional[int] = 100,
    train_size: float = 0.9,
    **kwargs,
):
    """Train the model."""
    # object to make train/test/val dataloaders
    data_splitter = DataSplitter(
        self.adata,
        train_size=train_size,
        validation_size=validation_size,
        batch_size=batch_size,
    )
    # defines optimizers, training step, val step, logged metrics
    training_plan = TrainingPlan(
        self.module,
        len(data_splitter.train_idx),
    )
    # creates Trainer, pre and post training procedures (Trainer.fit())
    runner = TrainRunner(
        self,
        training_plan=training_plan,
        data_splitter=data_splitter,
        max_epochs=max_epochs,
        **kwargs,
    )
    return runner()
```

Example 99 (unknown):
```unknown
training_plan
```

Example 100 (unknown):
```unknown
TrainRunner
```

Example 101 (unknown):
```unknown
TrainingPlan
```

Example 102 (unknown):
```unknown
TrainingPlan
```

Example 103 (unknown):
```unknown
scvi.lightning.TrainingPlan
```

Example 104 (unknown):
```unknown
TrainingPlan
```

Example 105 (unknown):
```unknown
super().train()
```

Example 106 (unknown):
```unknown
BaseModelClass
```

Example 107 (unknown):
```unknown
# object to make train/test/val dataloaders with external indices
data_splitter = DataSplitter(
    external_indexing=[train_ind, valid_ind, test_ind]
)
model.train(datamodule=datamodule)

#Or insert indices directly in train with datasplitter_kwargs 
model.train(
    datasplitter_kwargs={
        "external_indexing": [train_ind, valid_ind, test_ind]
    },
)
```

Example 108 (unknown):
```unknown
# object to make train/test/val dataloaders with external indices
data_splitter = DataSplitter(
    external_indexing=[train_ind, valid_ind, test_ind]
)
model.train(datamodule=datamodule)

#Or insert indices directly in train with datasplitter_kwargs 
model.train(
    datasplitter_kwargs={
        "external_indexing": [train_ind, valid_ind, test_ind]
    },
)
```

Example 109 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "saved_model")

model.save(model_dir, save_anndata=True)
model = SCVI.load(model_dir)
```

Example 110 (unknown):
```unknown
model_dir = os.path.join(save_dir.name, "saved_model")

model.save(model_dir, save_anndata=True)
model = SCVI.load(model_dir)
```

Example 111 (unknown):
```unknown
INFO     File /tmp/tmpq2za144r/saved_model/model.pt already downloaded
```

Example 112 (unknown):
```unknown
INFO     File /tmp/tmpq2za144r/saved_model/model.pt already downloaded
```

Example 113 (python):
```python
@torch.inference_mode()
def get_latent_representation(
    self,
    adata: AnnData | None = None,
    indices: Sequence[int] | None = None,
    batch_size: int | None = None,
) -> np.ndarray:
    r"""Return the latent representation for each cell.

    Parameters
    ----------
    adata
        AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the
        AnnData object used to initialize the model.
    indices
        Indices of cells in adata to use. If `None`, all cells are used.
    batch_size
        Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

    Returns
    -------
    latent_representation : np.ndarray
        Low-dimensional representation for each cell
    """
    if self.is_trained_ is False:
        raise RuntimeError("Please train the model first.")

    adata = self._validate_anndata(adata)
    dataloader = self._make_dataloader(adata=adata, indices=indices, batch_size=batch_size)
    latent = []
    for tensors in dataloader:
        inference_inputs = self.module._get_inference_input(tensors)
        outputs = self.module.inference(**inference_inputs)
        qz_m = outputs["qz_m"]

        latent += [qz_m.cpu()]
    return torch.cat(latent).numpy()
```

Example 114 (python):
```python
@torch.inference_mode()
def get_latent_representation(
    self,
    adata: AnnData | None = None,
    indices: Sequence[int] | None = None,
    batch_size: int | None = None,
) -> np.ndarray:
    r"""Return the latent representation for each cell.

    Parameters
    ----------
    adata
        AnnData object with equivalent structure to initial AnnData. If `None`, defaults to the
        AnnData object used to initialize the model.
    indices
        Indices of cells in adata to use. If `None`, all cells are used.
    batch_size
        Minibatch size for data loading into model. Defaults to `scvi.settings.batch_size`.

    Returns
    -------
    latent_representation : np.ndarray
        Low-dimensional representation for each cell
    """
    if self.is_trained_ is False:
        raise RuntimeError("Please train the model first.")

    adata = self._validate_anndata(adata)
    dataloader = self._make_dataloader(adata=adata, indices=indices, batch_size=batch_size)
    latent = []
    for tensors in dataloader:
        inference_inputs = self.module._get_inference_input(tensors)
        outputs = self.module.inference(**inference_inputs)
        qz_m = outputs["qz_m"]

        latent += [qz_m.cpu()]
    return torch.cat(latent).numpy()
```

Example 115 (unknown):
```unknown
["A", "B", "C"]
```

Example 116 (python):
```python
try:
    model.get_latent_representation()
except AttributeError:
    print("This function does not exist")
```

Example 117 (python):
```python
try:
    model.get_latent_representation()
except AttributeError:
    print("This function does not exist")
```

Example 118 (unknown):
```unknown
This function does not exist
```

Example 119 (unknown):
```unknown
This function does not exist
```

Example 120 (python):
```python
class VAEMixin:
    @torch.inference_mode()
    def get_elbo(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        batch_size: Optional[int] = None,
    ) -> float:
        pass

    @torch.inference_mode()
    def get_marginal_ll(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        n_mc_samples: int = 1000,
        batch_size: Optional[int] = None,
    ) -> float:
        pass

    @torch.inference_mode()
    def get_reconstruction_error(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        batch_size: Optional[int] = None,
    ) -> Union[float, Dict[str, float]]:
        pass

    @torch.inference_mode()
    def get_latent_representation(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        give_mean: bool = True,
        mc_samples: int = 5000,
        batch_size: Optional[int] = None,
    ) -> np.ndarray:
        pass
```

Example 121 (python):
```python
class VAEMixin:
    @torch.inference_mode()
    def get_elbo(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        batch_size: Optional[int] = None,
    ) -> float:
        pass

    @torch.inference_mode()
    def get_marginal_ll(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        n_mc_samples: int = 1000,
        batch_size: Optional[int] = None,
    ) -> float:
        pass

    @torch.inference_mode()
    def get_reconstruction_error(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        batch_size: Optional[int] = None,
    ) -> Union[float, Dict[str, float]]:
        pass

    @torch.inference_mode()
    def get_latent_representation(
        self,
        adata: Optional[AnnData] = None,
        indices: Optional[Sequence[int]] = None,
        give_mean: bool = True,
        mc_samples: int = 5000,
        batch_size: Optional[int] = None,
    ) -> np.ndarray:
        pass
```

Example 122 (python):
```python
class SCVI(VAEMixin, UnsupervisedTrainingMixin, BaseModelClass):
    """single-cell Variational Inference [Lopez18]_."""

    def __init__(
        self,
        adata: AnnData,
        n_latent: int = 10,
        **model_kwargs,
    ):
        super().__init__(adata)

        self.module = VAE(
            n_input=self.summary_stats["n_vars"],
            n_batch=self.summary_stats["n_batch"],
            n_latent=n_latent,
            **model_kwargs,
        )
        self._model_summary_string = (
            f"SCVI Model with the following params: \nn_latent: {n_latent}"
        )
        self.init_params_ = self._get_init_params(locals())

    @classmethod
    def setup_anndata(
        cls,
        adata: AnnData,
        batch_key: str | None = None,
        layer: str | None = None,
        **kwargs,
    ) -> AnnData | None:
        setup_method_args = cls._get_setup_method_args(**locals())
        anndata_fields = [
            LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
            CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
            # Dummy fields required for VAE class.
            CategoricalObsField(REGISTRY_KEYS.LABELS_KEY, None),
            NumericalObsField(REGISTRY_KEYS.SIZE_FACTOR_KEY, None, required=False),
            CategoricalJointObsField(REGISTRY_KEYS.CAT_COVS_KEY, None),
            NumericalJointObsField(REGISTRY_KEYS.CONT_COVS_KEY, None),
        ]
        adata_manager = AnnDataManager(fields=anndata_fields, setup_method_args=setup_method_args)
        adata_manager.register_fields(adata, **kwargs)
        cls.register_manager(adata_manager)
```

Example 123 (python):
```python
class SCVI(VAEMixin, UnsupervisedTrainingMixin, BaseModelClass):
    """single-cell Variational Inference [Lopez18]_."""

    def __init__(
        self,
        adata: AnnData,
        n_latent: int = 10,
        **model_kwargs,
    ):
        super().__init__(adata)

        self.module = VAE(
            n_input=self.summary_stats["n_vars"],
            n_batch=self.summary_stats["n_batch"],
            n_latent=n_latent,
            **model_kwargs,
        )
        self._model_summary_string = (
            f"SCVI Model with the following params: \nn_latent: {n_latent}"
        )
        self.init_params_ = self._get_init_params(locals())

    @classmethod
    def setup_anndata(
        cls,
        adata: AnnData,
        batch_key: str | None = None,
        layer: str | None = None,
        **kwargs,
    ) -> AnnData | None:
        setup_method_args = cls._get_setup_method_args(**locals())
        anndata_fields = [
            LayerField(REGISTRY_KEYS.X_KEY, layer, is_count_data=True),
            CategoricalObsField(REGISTRY_KEYS.BATCH_KEY, batch_key),
            # Dummy fields required for VAE class.
            CategoricalObsField(REGISTRY_KEYS.LABELS_KEY, None),
            NumericalObsField(REGISTRY_KEYS.SIZE_FACTOR_KEY, None, required=False),
            CategoricalJointObsField(REGISTRY_KEYS.CAT_COVS_KEY, None),
            NumericalJointObsField(REGISTRY_KEYS.CONT_COVS_KEY, None),
        ]
        adata_manager = AnnDataManager(fields=anndata_fields, setup_method_args=setup_method_args)
        adata_manager.register_fields(adata, **kwargs)
        cls.register_manager(adata_manager)
```

Example 124 (python):
```python
SCVI.setup_anndata(adata, batch_key="batch")
model = SCVI(adata)
model.train(10)
model.get_latent_representation()
```

Example 125 (python):
```python
SCVI.setup_anndata(adata, batch_key="batch")
model = SCVI(adata)
model.train(10)
model.get_latent_representation()
```

Example 126 (unknown):
```unknown
array([[-0.01358991,  0.2463032 ,  1.3018458 , ...,  0.15423407,
         0.13985793,  0.5880161 ],
       [-0.04745985,  0.07056575,  0.38987082, ...,  0.7768178 ,
         0.17563158,  0.48764873],
       [ 0.14927816,  0.6222273 ,  0.18821259, ...,  0.30647755,
         0.41570258,  0.70970905],
       ...,
       [ 0.08683999,  0.42102924,  0.75469166, ...,  0.5070312 ,
         0.27193406,  0.78777564],
       [ 0.34360352,  0.06666685,  0.37773454, ...,  0.98677754,
         0.15776074,  0.38280302],
       [ 0.15096335,  0.16478238,  1.1584861 , ...,  0.6572803 ,
         0.6501334 ,  0.5580437 ]], dtype=float32)
```

Example 127 (unknown):
```unknown
array([[-0.01358991,  0.2463032 ,  1.3018458 , ...,  0.15423407,
         0.13985793,  0.5880161 ],
       [-0.04745985,  0.07056575,  0.38987082, ...,  0.7768178 ,
         0.17563158,  0.48764873],
       [ 0.14927816,  0.6222273 ,  0.18821259, ...,  0.30647755,
         0.41570258,  0.70970905],
       ...,
       [ 0.08683999,  0.42102924,  0.75469166, ...,  0.5070312 ,
         0.27193406,  0.78777564],
       [ 0.34360352,  0.06666685,  0.37773454, ...,  0.98677754,
         0.15776074,  0.38280302],
       [ 0.15096335,  0.16478238,  1.1584861 , ...,  0.6572803 ,
         0.6501334 ,  0.5580437 ]], dtype=float32)
```

Example 128 (unknown):
```unknown
BaseModelClass
```

Example 129 (unknown):
```unknown
AnnDataManager
```

---

## Train a scVI model using Anncollection dataloader wrapper — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/ann_collection.html

**Contents:**
- Train a scVI model using Anncollection dataloader wrapper
- Contents
- Train a scVI model using Anncollection dataloader wrapper#
- Preprocessing of the data#
- Reload data after preprocessing into an AnndataCollection#
  - Build a wrapper AnnData around the collection#
- Compare results#

In this tutorial we will show how to apply the annCollection wrapper in scvi-tools to load and train SCANVI model on several adata’s that are stored on disk

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

We will use 2 types of datasets : PBMC and Covid data, both from SCVI datasets repo

Note covid datasets has more genes than the pbmc. We manualy inersect the correct genes.

But in this case we will run HVG selection first for both adatas together

we will do the usuall HVG selection and count transformation on the data

We can now save the adatas to disk to be used in anncollection

Note that our count data is in a sparse form, which is the only one supported currently when using the AnnCollection Wrapper in SCVI-Tools

Generate predictions that will include the covid unknown cells types

Lets compare the PCA vs SCANVI Integrations UMAP results. In order to show the UMAP’s we will save the generated embeddings in the adatas object.

And for SCANVI Intgeration

Train a scVI model using Lamin

MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import tempfile
from pathlib import Path

import anndata
import gdown
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
from anndata.experimental import AnnCollection
from scipy import sparse as sp
from scvi.dataloaders import CollectionAdapter
```

Example 4 (python):
```python
import tempfile
from pathlib import Path

import anndata
import gdown
import numpy as np
import pandas as pd
import scanpy as sc
import scvi
import seaborn as sns
import torch
from anndata.experimental import AnnCollection
from scipy import sparse as sp
from scvi.dataloaders import CollectionAdapter
```

Example 5 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 6 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 7 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 8 (unknown):
```unknown
Last run with scvi-tools version: 1.3.2
```

Example 9 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 10 (python):
```python
sc.set_figure_params(figsize=(6, 6), frameon=False)
sns.set_theme()
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 11 (python):
```python
# the data is from this scvi reproducibility notebook
# https://yoseflab.github.io/scvi-tools-reproducibility/scarches_totalvi_seurat_data/
if Path("./pbmc_seurat_v4.h5ad").exists() and Path("./covid_cite.h5ad").exists():
    print("Data already downloaded")
else:
    gdown.download(
        url="https://drive.google.com/uc?id=1X5N9rOaIqiGxZRyr1fyZ6NpDPeATXoaC",
        output="pbmc_seurat_v4.h5ad",
        quiet=False,
    )
    gdown.download(
        url="https://drive.google.com/uc?id=1JgaXNwNeoEqX7zJL-jJD3cfXDGurMrq9",
        output="covid_cite.h5ad",
        quiet=False,
    )
```

Example 12 (python):
```python
# the data is from this scvi reproducibility notebook
# https://yoseflab.github.io/scvi-tools-reproducibility/scarches_totalvi_seurat_data/
if Path("./pbmc_seurat_v4.h5ad").exists() and Path("./covid_cite.h5ad").exists():
    print("Data already downloaded")
else:
    gdown.download(
        url="https://drive.google.com/uc?id=1X5N9rOaIqiGxZRyr1fyZ6NpDPeATXoaC",
        output="pbmc_seurat_v4.h5ad",
        quiet=False,
    )
    gdown.download(
        url="https://drive.google.com/uc?id=1JgaXNwNeoEqX7zJL-jJD3cfXDGurMrq9",
        output="covid_cite.h5ad",
        quiet=False,
    )
```

Example 13 (unknown):
```unknown
Data already downloaded
```

Example 14 (unknown):
```unknown
Data already downloaded
```

Example 15 (python):
```python
covid = sc.read("covid_cite.h5ad")
pbmc = sc.read("pbmc_seurat_v4.h5ad")
```

Example 16 (python):
```python
covid = sc.read("covid_cite.h5ad")
pbmc = sc.read("pbmc_seurat_v4.h5ad")
```

Example 17 (unknown):
```unknown
pbmc.obs["dataset"] = "pbmc"
```

Example 18 (unknown):
```unknown
pbmc.obs["dataset"] = "pbmc"
```

Example 19 (unknown):
```unknown
covid.obs["dataset"] = "covid"
```

Example 20 (unknown):
```unknown
covid.obs["dataset"] = "covid"
```

Example 21 (python):
```python
# take annotations from the `pbmc` dataset and leave annotations in `covid` as an Unknown (test)
covid.obs["celltype.l1"] = "Unknown"
```

Example 22 (python):
```python
# take annotations from the `pbmc` dataset and leave annotations in `covid` as an Unknown (test)
covid.obs["celltype.l1"] = "Unknown"
```

Example 23 (unknown):
```unknown
covid = covid[:, list(pbmc.var.index)]
```

Example 24 (unknown):
```unknown
covid = covid[:, list(pbmc.var.index)]
```

Example 25 (unknown):
```unknown
# create a fake counts layer to test training
covid.layers["test"] = covid.X.copy()
pbmc.layers["test"] = pbmc.X.copy()
covid.raw = covid
pbmc.raw = pbmc
```

Example 26 (unknown):
```unknown
# create a fake counts layer to test training
covid.layers["test"] = covid.X.copy()
pbmc.layers["test"] = pbmc.X.copy()
covid.raw = covid
pbmc.raw = pbmc
```

Example 27 (unknown):
```unknown
AnnData object with n_obs × n_vars = 57669 × 20729
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'RNA_snn_res.0.4', 'seurat_clusters', 'set', 'Resp', 'disease', 'subj_code', 'covidpt_orhealth', 'mito', 'ncount', 'nfeat', 'bust_21', 'og_clust', 'severmod_other', 'og_clusts', 'nCount_ADT', 'nFeature_ADT', 'UMAP1', 'UMAP2', 'final_clust', 'final_clust_v2', 'new_pt_id', 'Resp_og', 'final_clust_withnum', 'final_clust_review', 'Age', 'Gender', 'Gender_num', 'dataset', 'celltype.l1'
    obsm: 'pro_exp'
    layers: 'test'
```

Example 28 (unknown):
```unknown
AnnData object with n_obs × n_vars = 57669 × 20729
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'RNA_snn_res.0.4', 'seurat_clusters', 'set', 'Resp', 'disease', 'subj_code', 'covidpt_orhealth', 'mito', 'ncount', 'nfeat', 'bust_21', 'og_clust', 'severmod_other', 'og_clusts', 'nCount_ADT', 'nFeature_ADT', 'UMAP1', 'UMAP2', 'final_clust', 'final_clust_v2', 'new_pt_id', 'Resp_og', 'final_clust_withnum', 'final_clust_review', 'Age', 'Gender', 'Gender_num', 'dataset', 'celltype.l1'
    obsm: 'pro_exp'
    layers: 'test'
```

Example 29 (unknown):
```unknown
AnnData object with n_obs × n_vars = 161764 × 20729
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'dataset'
    obsm: 'protein_counts'
    layers: 'test'
```

Example 30 (unknown):
```unknown
AnnData object with n_obs × n_vars = 161764 × 20729
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'dataset'
    obsm: 'protein_counts'
    layers: 'test'
```

Example 31 (python):
```python
# create an AnnCollection on a subset of the data
# we're subsetting purely for speed
adata = AnnCollection(
    [covid, pbmc],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
adata
```

Example 32 (python):
```python
# create an AnnCollection on a subset of the data
# we're subsetting purely for speed
adata = AnnCollection(
    [covid, pbmc],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
adata
```

Example 33 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 34 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 35 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 36 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 37 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 38 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 20729
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 39 (python):
```python
collection_adapter.adatas[0].X
```

Example 40 (python):
```python
collection_adapter.adatas[0].X
```

Example 41 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float32'
	with 119919378 stored elements and shape (57669, 20729)>
```

Example 42 (unknown):
```unknown
<Compressed Sparse Row sparse matrix of dtype 'float32'
	with 119919378 stored elements and shape (57669, 20729)>
```

Example 43 (python):
```python
# have an object of 2 adatas from the collection concatenated together
adatas = anndata.concat([collection_adapter.adatas[0], collection_adapter.adatas[1]])
```

Example 44 (python):
```python
# have an object of 2 adatas from the collection concatenated together
adatas = anndata.concat([collection_adapter.adatas[0], collection_adapter.adatas[1]])
```

Example 45 (python):
```python
sc.pp.filter_genes(adatas, min_counts=3)
```

Example 46 (python):
```python
sc.pp.filter_genes(adatas, min_counts=3)
```

Example 47 (python):
```python
sc.pp.normalize_total(adatas, target_sum=1e4)
sc.pp.log1p(adatas)
```

Example 48 (python):
```python
sc.pp.normalize_total(adatas, target_sum=1e4)
sc.pp.log1p(adatas)
```

Example 49 (python):
```python
sc.pp.highly_variable_genes(
    adatas,
    n_top_genes=1000,
    subset=True,
    layer="test",
    flavor="seurat_v3",
    batch_key="dataset",
)
```

Example 50 (python):
```python
sc.pp.highly_variable_genes(
    adatas,
    n_top_genes=1000,
    subset=True,
    layer="test",
    flavor="seurat_v3",
    batch_key="dataset",
)
```

Example 51 (unknown):
```unknown
AnnData object with n_obs × n_vars = 219433 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 52 (unknown):
```unknown
AnnData object with n_obs × n_vars = 219433 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 53 (python):
```python
adatas[adatas.obs.dataset == "covid"]
```

Example 54 (python):
```python
adatas[adatas.obs.dataset == "covid"]
```

Example 55 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 57669 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 56 (unknown):
```unknown
View of AnnData object with n_obs × n_vars = 57669 × 1000
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
    var: 'n_counts', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'log1p', 'hvg'
    layers: 'test'
```

Example 57 (python):
```python
adatas[adatas.obs.dataset == "pbmc"].write("pbmc_subset.h5ad")
```

Example 58 (python):
```python
adatas[adatas.obs.dataset == "pbmc"].write("pbmc_subset.h5ad")
```

Example 59 (python):
```python
adatas[adatas.obs.dataset == "covid"].write("covid_subset.h5ad")
```

Example 60 (python):
```python
adatas[adatas.obs.dataset == "covid"].write("covid_subset.h5ad")
```

Example 61 (python):
```python
# we load the adataq in backed disk mode
covid_subset = sc.read("covid_subset.h5ad", backed="r")
pbmc_subset = sc.read("pbmc_subset.h5ad", backed="r")
```

Example 62 (python):
```python
# we load the adataq in backed disk mode
covid_subset = sc.read("covid_subset.h5ad", backed="r")
pbmc_subset = sc.read("pbmc_subset.h5ad", backed="r")
```

Example 63 (python):
```python
# create an AnnCollection on a subset of the adata's
adata = AnnCollection(
    [covid_subset, pbmc_subset],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
print(adata)
```

Example 64 (python):
```python
# create an AnnCollection on a subset of the adata's
adata = AnnCollection(
    [covid_subset, pbmc_subset],
    join_vars="inner",
    join_obs="inner",
    label="dataset",
)
print(adata)
```

Example 65 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 66 (python):
```python
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 67 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 68 (python):
```python
collection_adapter = CollectionAdapter(adata)
collection_adapter
```

Example 69 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 70 (python):
```python
Adapter for:
AnnCollection object with n_obs × n_vars = 219433 × 1000
  constructed from 2 AnnData objects
    view of layers: 'test'
    obs: 'orig.ident', 'nCount_RNA', 'nFeature_RNA', 'nCount_ADT', 'nFeature_ADT', 'dataset', 'celltype.l1'
```

Example 71 (unknown):
```unknown
sp.issparse(collection_adapter.layers["test"])
```

Example 72 (unknown):
```unknown
sp.issparse(collection_adapter.layers["test"])
```

Example 73 (unknown):
```unknown
scvi.model.SCANVI.setup_anndata(
    collection_adapter,
    layer="test",
    batch_key="dataset",
    labels_key="celltype.l1",
    unlabeled_category="Unknown",
)
```

Example 74 (unknown):
```unknown
scvi.model.SCANVI.setup_anndata(
    collection_adapter,
    layer="test",
    batch_key="dataset",
    labels_key="celltype.l1",
    unlabeled_category="Unknown",
)
```

Example 75 (unknown):
```unknown
model = scvi.model.SCANVI(collection_adapter, n_latent=10)
```

Example 76 (unknown):
```unknown
model = scvi.model.SCANVI(collection_adapter, n_latent=10)
```

Example 77 (unknown):
```unknown
# we're only training for a few epochs to show it works
model.train(max_epochs=25, early_stopping=True)
```

Example 78 (unknown):
```unknown
# we're only training for a few epochs to show it works
model.train(max_epochs=25, early_stopping=True)
```

Example 79 (unknown):
```unknown
INFO     Training for 5 epochs.
```

Example 80 (unknown):
```unknown
INFO     Training for 5 epochs.
```

Example 81 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
latent = model.get_latent_representation()
latent.shape
```

Example 82 (python):
```python
SCANVI_LATENT_KEY = "X_scanVI"
latent = model.get_latent_representation()
latent.shape
```

Example 83 (unknown):
```unknown
(219433, 10)
```

Example 84 (unknown):
```unknown
(219433, 10)
```

Example 85 (python):
```python
adatas.obsm[SCANVI_LATENT_KEY] = latent
```

Example 86 (python):
```python
adatas.obsm[SCANVI_LATENT_KEY] = latent
```

Example 87 (unknown):
```unknown
predictions = model.predict(collection_adapter)
```

Example 88 (unknown):
```unknown
predictions = model.predict(collection_adapter)
```

Example 89 (python):
```python
adatas.obs["predictions_scanvi"] = predictions
```

Example 90 (python):
```python
adatas.obs["predictions_scanvi"] = predictions
```

Example 91 (python):
```python
adata.obs["predictions_scanvi"] = predictions
```

Example 92 (python):
```python
adata.obs["predictions_scanvi"] = predictions
```

Example 93 (unknown):
```unknown
collection_adapter.obs["predictions_scanvi"] = predictions
```

Example 94 (unknown):
```unknown
collection_adapter.obs["predictions_scanvi"] = predictions
```

Example 95 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adatas)
sc.pp.neighbors(adatas, n_pcs=30, n_neighbors=20)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 96 (python):
```python
# run PCA then generate UMAP plots
sc.tl.pca(adatas)
sc.pp.neighbors(adatas, n_pcs=30, n_neighbors=20)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 97 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 98 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 99 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adatas, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 100 (python):
```python
# use scVI latent space for UMAP generation
sc.pp.neighbors(adatas, use_rep=SCANVI_LATENT_KEY)
sc.tl.umap(adatas, min_dist=0.3)
```

Example 101 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 102 (python):
```python
sc.pl.umap(
    adatas,
    color=["predictions_scanvi", "dataset"],
    frameon=False,
)
```

Example 103 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adatas, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 104 (python):
```python
# neighbors were already computed using scVI
SCVI_CLUSTERS_KEY = "leiden_scVI"
sc.tl.leiden(adatas, key_added=SCVI_CLUSTERS_KEY, resolution=0.5)
```

Example 105 (python):
```python
sc.pl.umap(
    adatas,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 106 (python):
```python
sc.pl.umap(
    adatas,
    color=[SCVI_CLUSTERS_KEY],
    frameon=False,
)
```

Example 107 (python):
```python
df = adatas.obs.groupby(["celltype.l1", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 108 (python):
```python
df = adatas.obs.groupby(["celltype.l1", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 109 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 110 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 111 (python):
```python
pd.crosstab(adatas.obs["celltype.l1"], adatas.obs["predictions_scanvi"])
```

Example 112 (python):
```python
pd.crosstab(adatas.obs["celltype.l1"], adatas.obs["predictions_scanvi"])
```

Example 113 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adatas[list(np.random.choice(np.arange(adatas.n_obs), size=10000, replace=False)), :],
    batch_key="dataset",
    label_key="predictions_scanvi",
    embedding_obsm_keys=["X_pca", "X_scanVI"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 114 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adatas[list(np.random.choice(np.arange(adatas.n_obs), size=10000, replace=False)), :],
    batch_key="dataset",
    label_key="predictions_scanvi",
    embedding_obsm_keys=["X_pca", "X_scanVI"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 115 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 116 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 117 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 118 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 119 (unknown):
```unknown
<plottable.table.Table at 0x7bd284b92990>
```

Example 120 (unknown):
```unknown
<plottable.table.Table at 0x7bd284b92990>
```

Example 121 (python):
```python
model.save("model_scanvi_anncollection", save_anndata=False, overwrite=True)

# Load model again
loaded_model = scvi.model.SCANVI.load("model_scanvi_anncollection", adata=collection_adapter)
loaded_model
```

Example 122 (python):
```python
model.save("model_scanvi_anncollection", save_anndata=False, overwrite=True)

# Load model again
loaded_model = scvi.model.SCANVI.load("model_scanvi_anncollection", adata=collection_adapter)
loaded_model
```

Example 123 (unknown):
```unknown
INFO     File model_scanvi_anncollection/model.pt already downloaded
```

Example 124 (unknown):
```unknown
INFO     File model_scanvi_anncollection/model.pt already downloaded
```

Example 125 (python):
```python
ScanVI Model with the following params: 
unlabeled_category: Unknown, n_hidden: 128, n_latent: 10, n_layers: 1, dropout_rate: 0.1, dispersion: gene, 
gene_likelihood: zinb
Training status: Trained
Model's adata is minified?: False
```

Example 126 (unknown):
```unknown
# We can continue training the loaded model
loaded_model.train(max_epochs=1)
```

Example 127 (unknown):
```unknown
# We can continue training the loaded model
loaded_model.train(max_epochs=1)
```

Example 128 (unknown):
```unknown
INFO     Training for 1 epochs.
```

Example 129 (unknown):
```unknown
INFO     Training for 1 epochs.
```

Example 130 (unknown):
```unknown
# loaded_model.registry
```

Example 131 (unknown):
```unknown
# loaded_model.registry
```

---

## Train a scVI model using Lamin — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/lamin.html

**Contents:**
- Train a scVI model using Lamin
- Contents
- Train a scVI model using Lamin#
- Preprocessing of the data#
- scanvi#
- Run regulary using adata and compare#
- scanvi (regular)#
- Compare results#

This notebook demonstrates a scalable approach to training an scVI model on Census data using Lamin dataloader. LaminDB is a database system based on its MappedCollection designed to support efficient storage, management, and querying of scientific data, particularly in machine learning, bioinformatics, and data science applications. It allows for the easy organization, sharing, and querying of complex datasets, such as those involved in research, experiments, or models. See here for more information

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Well start by init the lamindb backend and read the known PBMC data

In this case we read 2 PBMC data so that we will later show the integration power. We will select the intersection of those 2 datasets gene names, and consolidate cell types names so that they will be alligned

The list of different cell types for the first dataaset can be seen

We will repeat for the other dataset

In the next part we are creating artifacts from those adata’s and unite them to a collection. Artifacts and collections are the ways lamindb interactes with the data. From this point forward we will not use adatas again.

we can now define the batch and data loader which replaces the default AnnDataloder of SCVI.

From here we continue like always, define the model (with the registry and not AnnDataManager ) and train it

164084 rows × 3 columns

We will repeat the process just did for SCVI to run a SCANVI model

Beucase its a scanvi model we can also produce the cell type predictions now

We will use the adata we already extracted and train an SCVI and SCANVI models under the same conditions as was done for Lamin, in order to compare the results

164084 rows × 4 columns

We can see that under same conditions, lamin training was faster by about 10% than using the AnnDataLoader

Compute integration metrics

As expected SCANVI outperforms the SCVI using the labels data, however as can be seen the regular use of Anndataloader dataloader gives 5% better integration results comparing to the lamin dataloader

Train a scVI model using Census data

Train a scVI model using Anncollection dataloader wrapper

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import time

import scanpy as sc
import scvi
from scvi.dataloaders import MappedCollectionDataModule
```

Example 4 (python):
```python
import time

import scanpy as sc
import scvi
from scvi.dataloaders import MappedCollectionDataModule
```

Example 5 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 6 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 7 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 10 (python):
```python
# os.system("lamin init --storage ./lamindb_collection")
import lamindb as ln
# ln.setup.init()
```

Example 11 (unknown):
```unknown
pbmc_dataset = scvi.data.pbmc_dataset(
    save_path=".",
    remove_extracted_data=True,
)
```

Example 12 (unknown):
```unknown
pbmc_dataset = scvi.data.pbmc_dataset(
    save_path=".",
    remove_extracted_data=True,
)
```

Example 13 (python):
```python
INFO     File ./gene_info_pbmc.csv already downloaded                                                              
INFO     File ./pbmc_metadata.pickle already downloaded                                                            
INFO     File ./pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc8k/filtered_gene_bc_matrices                                             
INFO     File ./pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc4k/filtered_gene_bc_matrices
```

Example 14 (python):
```python
INFO     File ./gene_info_pbmc.csv already downloaded                                                              
INFO     File ./pbmc_metadata.pickle already downloaded                                                            
INFO     File ./pbmc8k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc8k/filtered_gene_bc_matrices                                             
INFO     File ./pbmc4k/filtered_gene_bc_matrices.tar.gz already downloaded                                         
INFO     Extracting tar file                                                                                       
INFO     Removing extracted data at ./pbmc4k/filtered_gene_bc_matrices
```

Example 15 (unknown):
```unknown
pbmc_seurat_v4_cite_seq = scvi.data.pbmc_seurat_v4_cite_seq(save_path=".")
```

Example 16 (unknown):
```unknown
pbmc_seurat_v4_cite_seq = scvi.data.pbmc_seurat_v4_cite_seq(save_path=".")
```

Example 17 (unknown):
```unknown
INFO     File ./pbmc_seurat_v4.h5ad already downloaded
```

Example 18 (unknown):
```unknown
INFO     File ./pbmc_seurat_v4.h5ad already downloaded
```

Example 19 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs.Phase
```

Example 20 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs.Phase
```

Example 21 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs["batch"].astype("str")
pbmc_dataset.obs["batch"] = pbmc_dataset.obs["batch"].astype("str")
```

Example 22 (unknown):
```unknown
pbmc_seurat_v4_cite_seq.obs["batch"] = pbmc_seurat_v4_cite_seq.obs["batch"].astype("str")
pbmc_dataset.obs["batch"] = pbmc_dataset.obs["batch"].astype("str")
```

Example 23 (python):
```python
import numpy as np

gene_intersection = np.intersect1d(
    pbmc_dataset.var.gene_symbols.values, pbmc_seurat_v4_cite_seq.var.index.values
)
pbmc_dataset_filtered = pbmc_dataset[:, pbmc_dataset.var["gene_symbols"].isin(gene_intersection)]
pbmc_seurat_v4_cite_seq_filtered = pbmc_seurat_v4_cite_seq[
    :, pbmc_seurat_v4_cite_seq.var_names.isin(gene_intersection)
]
```

Example 24 (python):
```python
import numpy as np

gene_intersection = np.intersect1d(
    pbmc_dataset.var.gene_symbols.values, pbmc_seurat_v4_cite_seq.var.index.values
)
pbmc_dataset_filtered = pbmc_dataset[:, pbmc_dataset.var["gene_symbols"].isin(gene_intersection)]
pbmc_seurat_v4_cite_seq_filtered = pbmc_seurat_v4_cite_seq[
    :, pbmc_seurat_v4_cite_seq.var_names.isin(gene_intersection)
]
```

Example 25 (python):
```python
pbmc_dataset_filtered.var_names = pbmc_dataset_filtered.var["gene_symbols"].values
```

Example 26 (python):
```python
pbmc_dataset_filtered.var_names = pbmc_dataset_filtered.var["gene_symbols"].values
```

Example 27 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"] = pbmc_dataset_filtered.obs["str_labels"].astype("str")
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "FCGR3A+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "CD14+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "Megakaryocytes", "cell_type"
] = "Other"
```

Example 28 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"] = pbmc_dataset_filtered.obs["str_labels"].astype("str")
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "FCGR3A+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "CD14+ Monocytes", "cell_type"
] = "Monocytes"
pbmc_dataset_filtered.obs.loc[
    pbmc_dataset_filtered.obs["cell_type"] == "Megakaryocytes", "cell_type"
] = "Other"
```

Example 29 (unknown):
```unknown
pbmc_dataset_filtered
```

Example 30 (unknown):
```unknown
pbmc_dataset_filtered
```

Example 31 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3315
    obs: 'n_counts', 'batch', 'labels', 'str_labels', 'cell_type'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
```

Example 32 (unknown):
```unknown
AnnData object with n_obs × n_vars = 11990 × 3315
    obs: 'n_counts', 'batch', 'labels', 'str_labels', 'cell_type'
    var: 'gene_symbols', 'n_counts-0', 'n_counts-1', 'n_counts'
    uns: 'cell_types'
    obsm: 'design', 'raw_qc', 'normalized_qc', 'qc_pc'
```

Example 33 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"].value_counts()
```

Example 34 (unknown):
```unknown
pbmc_dataset_filtered.obs["cell_type"].value_counts()
```

Example 35 (unknown):
```unknown
cell_type
CD4 T cells        4996
Monocytes          2578
B cells            1621
CD8 T cells        1448
Other               551
NK cells            457
Dendritic Cells     339
Name: count, dtype: int64
```

Example 36 (unknown):
```unknown
cell_type
CD4 T cells        4996
Monocytes          2578
B cells            1621
CD8 T cells        1448
Other               551
NK cells            457
Dendritic Cells     339
Name: count, dtype: int64
```

Example 37 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] = pbmc_seurat_v4_cite_seq_filtered.obs[
    "celltype.l1"
].astype("str")
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "other", "cell_type"
] = "Other"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "B", "cell_type"
] = "B cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "DC", "cell_type"
] = "Dendritic Cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "NK", "cell_type"
] = "NK cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD4 T", "cell_type"
] = "CD4 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD8 T", "cell_type"
] = "CD8 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "Mono", "cell_type"
] = "Monocytes"
```

Example 38 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] = pbmc_seurat_v4_cite_seq_filtered.obs[
    "celltype.l1"
].astype("str")
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "other", "cell_type"
] = "Other"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "B", "cell_type"
] = "B cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "DC", "cell_type"
] = "Dendritic Cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "NK", "cell_type"
] = "NK cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD4 T", "cell_type"
] = "CD4 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "CD8 T", "cell_type"
] = "CD8 T cells"
pbmc_seurat_v4_cite_seq_filtered.obs.loc[
    pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"] == "Mono", "cell_type"
] = "Monocytes"
```

Example 39 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered
```

Example 40 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered
```

Example 41 (unknown):
```unknown
AnnData object with n_obs × n_vars = 152094 × 3315
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'Protein log library size', 'Number proteins detected', 'RNA log library size', 'batch', 'cell_type'
    var: 'mt'
    obsm: 'protein_counts'
```

Example 42 (unknown):
```unknown
AnnData object with n_obs × n_vars = 152094 × 3315
    obs: 'nCount_ADT', 'nFeature_ADT', 'nCount_RNA', 'nFeature_RNA', 'orig.ident', 'lane', 'donor', 'time', 'celltype.l1', 'celltype.l2', 'celltype.l3', 'Phase', 'nCount_SCT', 'nFeature_SCT', 'X_index', 'total_counts', 'total_counts_mt', 'pct_counts_mt', 'Protein log library size', 'Number proteins detected', 'RNA log library size', 'batch', 'cell_type'
    var: 'mt'
    obsm: 'protein_counts'
```

Example 43 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"].value_counts()
```

Example 44 (unknown):
```unknown
pbmc_seurat_v4_cite_seq_filtered.obs["cell_type"].value_counts()
```

Example 45 (unknown):
```unknown
cell_type
Monocytes          47217
CD4 T cells        40245
CD8 T cells        24399
NK cells           15384
B cells            13192
other T             5828
Dendritic Cells     3488
Other               2341
Name: count, dtype: int64
```

Example 46 (unknown):
```unknown
cell_type
Monocytes          47217
CD4 T cells        40245
CD8 T cells        24399
NK cells           15384
B cells            13192
other T             5828
Dendritic Cells     3488
Other               2341
Name: count, dtype: int64
```

Example 47 (unknown):
```unknown
→ created Transform('hUtoQ4gffICo0000'), started new Run('miLp7BSR...') at 2025-05-08 09:03:42 UTC
```

Example 48 (unknown):
```unknown
→ created Transform('hUtoQ4gffICo0000'), started new Run('miLp7BSR...') at 2025-05-08 09:03:42 UTC
```

Example 49 (unknown):
```unknown
artifact1 = ln.Artifact.from_anndata(pbmc_dataset_filtered, key="part_one1.h5ad").save()
artifact2 = ln.Artifact.from_anndata(pbmc_seurat_v4_cite_seq_filtered, key="part_two1.h5ad").save()

collection = ln.Collection([artifact1, artifact2], key="gather")
collection.save()
```

Example 50 (unknown):
```unknown
artifact1 = ln.Artifact.from_anndata(pbmc_dataset_filtered, key="part_one1.h5ad").save()
artifact2 = ln.Artifact.from_anndata(pbmc_seurat_v4_cite_seq_filtered, key="part_two1.h5ad").save()

collection = ln.Collection([artifact1, artifact2], key="gather")
collection.save()
```

Example 51 (unknown):
```unknown
Collection(uid='WYhawczHOi6K1dYG0004', is_latest=True, key='gather', hash='wPM0DpO-bWnuNH5Kqd1zEA', space_id=1, created_by_id=1, run_id=1, created_at=2025-05-08 09:03:45 UTC)
```

Example 52 (unknown):
```unknown
Collection(uid='WYhawczHOi6K1dYG0004', is_latest=True, key='gather', hash='wPM0DpO-bWnuNH5Kqd1zEA', space_id=1, created_by_id=1, run_id=1, created_at=2025-05-08 09:03:45 UTC)
```

Example 53 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 54 (unknown):
```unknown
# We load the collection to see it consists of many h5ad files
artifacts = collection.artifacts.all()
artifacts.df()
```

Example 55 (unknown):
```unknown
batch_keys = "batch"
datamodule = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    batch_size=1024,
    shuffle=True,
    join="inner",
)
```

Example 56 (unknown):
```unknown
batch_keys = "batch"
datamodule = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    batch_size=1024,
    shuffle=True,
    join="inner",
)
```

Example 57 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 58 (python):
```python
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 59 (unknown):
```unknown
164084 3315 5
```

Example 60 (unknown):
```unknown
164084 3315 5
```

Example 61 (unknown):
```unknown
# Init the model
model = scvi.model.SCVI(registry=datamodule.registry)
```

Example 62 (unknown):
```unknown
# Init the model
model = scvi.model.SCVI(registry=datamodule.registry)
```

Example 63 (python):
```python
# Training the model
import gc

gc.collect()
start = time.time()
model.train(
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 0.003, "compile": False},
    early_stopping=False,
    datamodule=datamodule.inference_dataloader(),
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 64 (python):
```python
# Training the model
import gc

gc.collect()
start = time.time()
model.train(
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 0.003, "compile": False},
    early_stopping=False,
    datamodule=datamodule.inference_dataloader(),
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 65 (unknown):
```unknown
Elapsed time: 485.27 seconds
```

Example 66 (unknown):
```unknown
Elapsed time: 485.27 seconds
```

Example 67 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 68 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 69 (unknown):
```unknown
# Save the model
model.save("lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 70 (unknown):
```unknown
# Save the model
model.save("lamin_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 71 (unknown):
```unknown
model.history.keys()
```

Example 72 (unknown):
```unknown
model.history.keys()
```

Example 73 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 74 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 75 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader()
latent = model.get_latent_representation(dataloader=inference_dataloader)
```

Example 76 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_dataloader = datamodule.inference_dataloader()
latent = model.get_latent_representation(dataloader=inference_dataloader)
```

Example 77 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
```

Example 78 (python):
```python
# We extract the adata of the model, to be able to use it for plot umaps
# To save time we could also select a sub set of it
adata = collection.load(join="inner")
```

Example 79 (python):
```python
adata.obsm["scvi"] = latent
```

Example 80 (python):
```python
adata.obsm["scvi"] = latent
```

Example 81 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 82 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 83 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCVI")
```

Example 84 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCVI")
```

Example 85 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI")
```

Example 86 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI")
```

Example 87 (unknown):
```unknown
labels_keys = "cell_type"
datamodule_scanvi = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    label_key=labels_keys,
    batch_size=1024,
    shuffle=True,
    model_name="SCANVI",
    join="inner",
)
```

Example 88 (unknown):
```unknown
labels_keys = "cell_type"
datamodule_scanvi = MappedCollectionDataModule(
    collection,
    batch_key=batch_keys,
    label_key=labels_keys,
    batch_size=1024,
    shuffle=True,
    model_name="SCANVI",
    join="inner",
)
```

Example 89 (unknown):
```unknown
164084 3315 5 9
```

Example 90 (unknown):
```unknown
164084 3315 5 9
```

Example 91 (python):
```python
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 92 (python):
```python
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 93 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup(stage="train")
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    datamodule=datamodule_scanvi,
)
```

Example 94 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup(stage="train")
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    datamodule=datamodule_scanvi,
)
```

Example 95 (python):
```python
# Training the model
import gc

gc.collect()
start3 = time.time()
model_scanvi.train(
    max_epochs=20,
    batch_size=1024,
    plan_kwargs={"lr": 0.01, "compile": False},
    early_stopping=False,
    n_samples_per_label=100,
    datamodule=datamodule_scanvi,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 96 (python):
```python
# Training the model
import gc

gc.collect()
start3 = time.time()
model_scanvi.train(
    max_epochs=20,
    batch_size=1024,
    plan_kwargs={"lr": 0.01, "compile": False},
    early_stopping=False,
    n_samples_per_label=100,
    datamodule=datamodule_scanvi,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 97 (unknown):
```unknown
INFO     Training for 20 epochs.
Elapsed time: 135.02 seconds
```

Example 98 (unknown):
```unknown
INFO     Training for 20 epochs.
Elapsed time: 135.02 seconds
```

Example 99 (unknown):
```unknown
# Save the model
model_scanvi.save(
    "lamin_scanvi_model", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 100 (unknown):
```unknown
# Save the model
model_scanvi.save(
    "lamin_scanvi_model", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 101 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 102 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 103 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 104 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 105 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 106 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 107 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_scanvi_dataloader = datamodule_scanvi.inference_dataloader()
latent_scanvi = model_scanvi.get_latent_representation(dataloader=inference_scanvi_dataloader)
```

Example 108 (unknown):
```unknown
# The way to extract the internal model analysis is by the inference_dataloader
# Datamodule will always require to pass it into all downstream functions.
inference_scanvi_dataloader = datamodule_scanvi.inference_dataloader()
latent_scanvi = model_scanvi.get_latent_representation(dataloader=inference_scanvi_dataloader)
```

Example 109 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 110 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 111 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 112 (python):
```python
# We can now generate the neighbors and the UMAP.
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 113 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCANVI")
```

Example 114 (python):
```python
sc.pl.umap(adata, color=batch_keys, title="batch_SCANVI")
```

Example 115 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCANVI")
```

Example 116 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCANVI")
```

Example 117 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_scanvi_dataloader, batch_size=1024
)
```

Example 118 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_scanvi_dataloader, batch_size=1024
)
```

Example 119 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 120 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 121 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 122 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 123 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 124 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 125 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key="batch", layer="counts")
```

Example 126 (python):
```python
scvi.model.SCVI.setup_anndata(adata, batch_key="batch", layer="counts")
```

Example 127 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 128 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 129 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 130 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 131 (unknown):
```unknown
Elapsed time: 548.92 seconds
```

Example 132 (unknown):
```unknown
Elapsed time: 548.92 seconds
```

Example 133 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 134 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 135 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 136 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 137 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 138 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 139 (python):
```python
sc.pl.umap(adata, color="batch", title="batch_SCVI_adata")
```

Example 140 (python):
```python
sc.pl.umap(adata, color="batch", title="batch_SCVI_adata")
```

Example 141 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI_adata")
```

Example 142 (python):
```python
sc.pl.umap(adata, color="cell_type", title="cell_type_SCVI_adata")
```

Example 143 (unknown):
```unknown
AnnData object with n_obs × n_vars = 164084 × 3315
    obs: 'batch', 'cell_type', 'artifact_uid', 'predictions_scanvi', '_scvi_batch', '_scvi_labels'
    uns: 'scvi', 'umap', 'batch_colors', 'cell_type_colors', 'scanvi', 'log1p', '_scvi_uuid', '_scvi_manager_uuid', 'scvi_non_dataloder'
    obsm: 'scvi', 'X_umap', 'scanvi', 'scvi_non_dataloder'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities', 'scanvi_distances', 'scanvi_connectivities', 'scvi_non_dataloder_distances', 'scvi_non_dataloder_connectivities'
```

Example 144 (unknown):
```unknown
AnnData object with n_obs × n_vars = 164084 × 3315
    obs: 'batch', 'cell_type', 'artifact_uid', 'predictions_scanvi', '_scvi_batch', '_scvi_labels'
    uns: 'scvi', 'umap', 'batch_colors', 'cell_type_colors', 'scanvi', 'log1p', '_scvi_uuid', '_scvi_manager_uuid', 'scvi_non_dataloder'
    obsm: 'scvi', 'X_umap', 'scanvi', 'scvi_non_dataloder'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities', 'scanvi_distances', 'scanvi_connectivities', 'scvi_non_dataloder_distances', 'scvi_non_dataloder_connectivities'
```

Example 145 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    batch_key=batch_keys,
)
```

Example 146 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    batch_key=batch_keys,
)
```

Example 147 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 148 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 149 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 150 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 151 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 1110.17 seconds
```

Example 152 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 1110.17 seconds
```

Example 153 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 154 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 155 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 156 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 157 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 158 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 159 (python):
```python
sc.pl.umap(adata, color=["batch"], title=["SCANVI__non_dataloder_" + x for x in ["batch"]])
```

Example 160 (python):
```python
sc.pl.umap(adata, color=["batch"], title=["SCANVI__non_dataloder_" + x for x in ["batch"]])
```

Example 161 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 162 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 163 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 164 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 165 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 166 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 167 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 168 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 169 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scanvi", "scvi_non_dataloder", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 170 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scanvi", "scvi_non_dataloder", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 171 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 172 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 173 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 174 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 175 (unknown):
```unknown
<plottable.table.Table at 0x7438a6749940>
```

Example 176 (unknown):
```unknown
<plottable.table.Table at 0x7438a6749940>
```

---

## Custom Data Loaders — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_custom_dl.html

**Contents:**
- Custom Data Loaders
- Custom Data Loaders#
    - Train a scVI model using Census data
    - Train a scVI model using Lamin
    - Train a scVI model using Anncollection dataloader wrapper
    - MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader

Train a scVI model using Census data Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data. Custom Data Loaders

Learn a scalable approach using TileDBDataModule dataloader to training an scVI model on Census data.

Train a scVI model using Lamin Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the Lamin MappedCollectionDataModule for a scalable approach to training an scVI model on multiple adata's.

Train a scVI model using Anncollection dataloader wrapper Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's. Custom Data Loaders

Use the AnnCollection dataloader for a scalable approach to training an scVI model on multiple adata's.

MrVI analysis over Tahoe100M cells dataset using LaminDB Custom Dataloader Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset Custom Data Loaders

Use the Lamin Custom Dataloader to train mrVI torch model over Tahoe100M cells dataset

Train a scVI model using multiGPU

Train a scVI model using Census data

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Constructing a probabilistic module — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/dev/module_user_guide.html

**Contents:**
- Constructing a probabilistic module
- Contents
- Constructing a probabilistic module#
- A simpler scVI model and its inference recipe#
  - The generative model#
  - The inference mechanism#
- Drafting the inner components (neural nets)#
- Crafting the Module in vanilla PyTorch#
- Crafting the Module in Pyro#

In our previous tutorial, we went over the principle of a dataloader, and how scvi-tools interacts natively with AnnData. In this tutorial, we will go in further details towards the creation of a novel statistical method for single-cell omics data. The gist of a method is essentially summarized in two components:

A generative model, that aims at efficiently mimicking the underlying data distribution. Ideally, a generative model fits the data well, while making use of informative and interpretable latent variables that summarize certain aspects of the data. For example, scVI aims at summarizing the biological signal of the gene expression \(x_{n}\) of a cell \(n\) into a latent variable \(z_n\) that represents cell-specific transcriptomic states.

An inference method, that aims at “guessing” the latent variables (and/or the parameters of the model), based on the data.

scvi-tools proposes two different backends for the developement of such probabilistic programs, both being built on top of PyTorch Lightning:

A vanilla PyTorch interface, on which most of the models are implemented. We expect this interface to be useful when the objective function (likelihood or evidence lower bound) may be easily written in PyTorch, or when ad-hoc stochastic variational inference procedures are needed.

A Pyro interface, which we expect to be useful when working with large hierarchical Bayesian models or when the inference used relies on a clear algorithmic recipe (ADVI, VAEs).

In this tutorial, we shall present how to create a new Module to reimplement a simple version of scVI from scratch. We will proceed as follow:

Brief introduction to the scVI model and its inference recipe

Drafting the inner components (neural nets and likelihood functions)

Crafting the Module in vanilla PyTorch

Crafting the Module in Pyro

We work here with a simpler version of scVI to highlight how easy it is to craft new modules inside of scvi-tools.

be a latent random vector representing the transcriptomic state of cell \(n\), tyipically low-dimensional (e.g., dimension 10). Let \(l_{n}\) be the number of captured unique molecule identifier in cell \(n\), that we assume to be an observed random variable. The gene expression of a gene \(g\) in a cell \(n\), \(x_{ng}\) is obtained as:

where \(f\) is a function mapping the latent space to the simplex of the gene expression space. \(\theta_g\) is a positive parameter to be learned: the dispersion parameter of the negative binomial distribution.

The scvi-tools codebase is expected to work with many different inference mecanisms (e.g., AEVB, VI, EM, MAP, MLE, etc.). In this precise tutorial, we focus on auto-encoding variational Bayes. AEVB is part of the family of variational inference recipes, in which one seeks to maximize a lower-bound of the likelihood (when the likelihood itself is intractable).

In our case, we aim at finding the parameters \(\Theta = \{\theta, f\}\) that maximize the log-likelihood of the data \(\log p_\Theta(x)\) (we identify the function \(f\) to its parameters). As the likelihood is intractable, we optimize instead a lower-bound:

in which the distribution \(q(z \mid x)\) is named the variational distribution.

There are two important things to mention. First, we must specify a parameterization for the variational distribution. In AEVB, \(q(z \mid x)\) is specified via a pair of neural networks:

Second, optimizing the lower bound cannot be done in closed-form. Instead, gradients are approximated by sampling from the variational distribution using the reparameterization trick.

A great advantage of the Pyro API is that only the specification of the parameterization of the inference networks is required (this is called the guide), while our vanilla pytorch API requires the implementation of the reparameterization trick, as well as the evidence lower bound.

Great, now let’s start coding!

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

You can modify save_dir below to change where the data files for this tutorial are saved.

We aim here at creating all the elementary stochastic computation units needed to describe the generative model, as well as performing inference. We will then craft those units together into a Module (either in vanilla Pytorch or in Pyro).

Our model includes one neural network, that we will refer to as the decoder. Our inference recipe includes two neural networks (the encoders). Because each neural network will have a specific output non-linearity to handle the different cases, we will create a generic class. The class inherits from the torch.nn.Module class so that it’s parameters are automatically optimized during inference.

We can instantiate and immediately test out this elementary unit, that may be used for any of the three neural networks needed for our implementation.

All of our vanilla Pytorch modules inherit from the BaseModuleClass, and must implement the following methods:

_get_generative_input(): selecting the registered tensors from the AnnData, as well as the latent variables (from inference) used in the model

generative(): mapping the generative inputs to the parameters of the data likelihood function

_get_inference_input(): selecting the registered tensors from the AnnData used in the inference

inference(): mapping the inference inputs to the parameters of the variational distribution

loss(): the log-likelihood or its lower bound

sample() [Optional]: this signature may be used to sample new datapoints (prior predictive or posterior predictive), outside of this tutorial’s topic

The BaseModuleClass has already implemented a .forward() method that will be used by the Trainer. The schematic of the method is as follows:

Get the tensors for inference, and feed them through the inference method to recover the latent variables

Get the tensors used for describing the generative model, and feed the through the generative method to recover the parameters of the data likelihood

Evaluate the data fit in the loss method.

The Trainer then calculates the gradients of the loss with respect to the model and the inference parameters to update them.

You’ll notice that the return type of the loss method is LossOutput, which is a dataclass that contains the loss and the tensors that are used to calculate the loss. While we define keys that are generally used for AEVB (the reconstruction loss and KL divergence), additional loss terms can be added with the extra_metrics key.

The Pyro Module has less code, as it is not needed to write the evidence lower bound. Still, one must implement the following to inherit from our PyroModuleClass:

A static method _get_fn_args_from_batch(): a function that extracts the necessary tensors to be sent to the generative model and the inference (called a guide in Pyro). In the Pyro case, both functions must have the same signature.

A model() method: that simulates the data generating process using the Pyro syntax.

A guide() method: that explicitly tells Pyro how to perform inference. Pyro has some automatic guides in the context of ADVI, but for AEVB we will write our own guide with neural networks.

Let’s sum up what we learned:

How does the Module work in scvi-tools

How is Pyro integrated into scvi-tools

In the next tutorial, you will learn how to train these modules, by wrapping them into a Model!

Data handling in scvi-tools

Constructing a high-level model

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 4 (unknown):
```unknown
WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable.It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
```

Example 5 (python):
```python
import tempfile
from typing import Literal

import pyro
import pyro.distributions as dist
import scvi
import torch
from scvi import REGISTRY_KEYS
from scvi.module.base import (
    BaseModuleClass,
    LossOutput,
    PyroBaseModuleClass,
    auto_move_data,
)
from torch.distributions import NegativeBinomial, Normal
from torch.distributions import kl_divergence as kl
```

Example 6 (python):
```python
import tempfile
from typing import Literal

import pyro
import pyro.distributions as dist
import scvi
import torch
from scvi import REGISTRY_KEYS
from scvi.module.base import (
    BaseModuleClass,
    LossOutput,
    PyroBaseModuleClass,
    auto_move_data,
)
from torch.distributions import NegativeBinomial, Normal
from torch.distributions import kl_divergence as kl
```

Example 7 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 10 (unknown):
```unknown
Last run with scvi-tools version: 1.2.0
```

Example 11 (unknown):
```unknown
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 12 (unknown):
```unknown
torch.set_float32_matmul_precision("high")
save_dir = tempfile.TemporaryDirectory()

%config InlineBackend.print_figure_kwargs={"facecolor": "w"}
%config InlineBackend.figure_format="retina"
```

Example 13 (python):
```python
class MyNeuralNet(torch.nn.Module):
    def __init__(
        self,
        n_input: int,
        n_output: int,
        link_var: Literal["exp", "none", "softmax"],
    ):
        """Encodes data of ``n_input`` dimensions into a space of ``n_output`` dimensions.

        Uses a one layer fully-connected neural network with 128 hidden nodes.

        Parameters
        ----------
        n_input
            The dimensionality of the input.
        n_output
            The dimensionality of the output.
        link_var
            The final non-linearity.
        """
        super().__init__()
        self.neural_net = torch.nn.Sequential(
            torch.nn.Linear(n_input, 128),
            torch.nn.ReLU(),
            torch.nn.Linear(128, n_output),
        )
        self.transformation = None
        if link_var == "softmax":
            self.transformation = torch.nn.Softmax(dim=-1)
        elif link_var == "exp":
            self.transformation = torch.exp

    def forward(self, x: torch.Tensor):
        output = self.neural_net(x)
        if self.transformation:
            output = self.transformation(output)
        return output
```

Example 14 (python):
```python
class MyNeuralNet(torch.nn.Module):
    def __init__(
        self,
        n_input: int,
        n_output: int,
        link_var: Literal["exp", "none", "softmax"],
    ):
        """Encodes data of ``n_input`` dimensions into a space of ``n_output`` dimensions.

        Uses a one layer fully-connected neural network with 128 hidden nodes.

        Parameters
        ----------
        n_input
            The dimensionality of the input.
        n_output
            The dimensionality of the output.
        link_var
            The final non-linearity.
        """
        super().__init__()
        self.neural_net = torch.nn.Sequential(
            torch.nn.Linear(n_input, 128),
            torch.nn.ReLU(),
            torch.nn.Linear(128, n_output),
        )
        self.transformation = None
        if link_var == "softmax":
            self.transformation = torch.nn.Softmax(dim=-1)
        elif link_var == "exp":
            self.transformation = torch.exp

    def forward(self, x: torch.Tensor):
        output = self.neural_net(x)
        if self.transformation:
            output = self.transformation(output)
        return output
```

Example 15 (unknown):
```unknown
my_neural_net = MyNeuralNet(100, 10, "softmax")
my_neural_net
```

Example 16 (unknown):
```unknown
my_neural_net = MyNeuralNet(100, 10, "softmax")
my_neural_net
```

Example 17 (unknown):
```unknown
MyNeuralNet(
  (neural_net): Sequential(
    (0): Linear(in_features=100, out_features=128, bias=True)
    (1): ReLU()
    (2): Linear(in_features=128, out_features=10, bias=True)
  )
  (transformation): Softmax(dim=-1)
)
```

Example 18 (unknown):
```unknown
MyNeuralNet(
  (neural_net): Sequential(
    (0): Linear(in_features=100, out_features=128, bias=True)
    (1): ReLU()
    (2): Linear(in_features=128, out_features=10, bias=True)
  )
  (transformation): Softmax(dim=-1)
)
```

Example 19 (unknown):
```unknown
# observe that the output sums to 1 and are positive!
x = torch.randn((2, 100))
my_neural_net(x)
```

Example 20 (unknown):
```unknown
# observe that the output sums to 1 and are positive!
x = torch.randn((2, 100))
my_neural_net(x)
```

Example 21 (unknown):
```unknown
tensor([[0.1203, 0.0992, 0.1047, 0.0845, 0.1103, 0.1159, 0.1152, 0.0656, 0.1012,
         0.0830],
        [0.1076, 0.0793, 0.1483, 0.0515, 0.0989, 0.0877, 0.1139, 0.0826, 0.0830,
         0.1473]], grad_fn=<SoftmaxBackward0>)
```

Example 22 (unknown):
```unknown
tensor([[0.1203, 0.0992, 0.1047, 0.0845, 0.1103, 0.1159, 0.1152, 0.0656, 0.1012,
         0.0830],
        [0.1076, 0.0793, 0.1483, 0.0515, 0.0989, 0.0877, 0.1139, 0.0826, 0.0830,
         0.1473]], grad_fn=<SoftmaxBackward0>)
```

Example 23 (unknown):
```unknown
BaseModuleClass
```

Example 24 (unknown):
```unknown
_get_generative_input()
```

Example 25 (unknown):
```unknown
generative()
```

Example 26 (unknown):
```unknown
_get_inference_input()
```

Example 27 (unknown):
```unknown
inference()
```

Example 28 (unknown):
```unknown
BaseModuleClass
```

Example 29 (unknown):
```unknown
extra_metrics
```

Example 30 (python):
```python
class MyModule(BaseModuleClass):
    """Skeleton Variational auto-encoder model.

    Here we implement a basic version of scVI's underlying VAE [Lopez18]_.
    This implementation is for instructional purposes only.

    Parameters
    ----------
    n_input
        Number of input genes.
    n_latent
        Dimensionality of the latent space.
    """

    def __init__(
        self,
        n_input: int,
        n_latent: int = 10,
    ):
        super().__init__()
        # in the init, we create the parameters of our elementary stochastic computation unit.

        # First, we setup the parameters of the generative model
        self.decoder = MyNeuralNet(n_latent, n_input, "softmax")
        self.log_theta = torch.nn.Parameter(torch.randn(n_input))

        # Second, we setup the parameters of the variational distribution
        self.mean_encoder = MyNeuralNet(n_input, n_latent, "none")
        self.var_encoder = MyNeuralNet(n_input, n_latent, "exp")

    def _get_inference_input(self, tensors: dict[str, torch.Tensor]) -> dict[str, torch.Tensor]:
        """Parse the dictionary to get appropriate args"""
        # let us fetch the raw counts, and add them to the dictionary
        return {"x": tensors[REGISTRY_KEYS.X_KEY]}

    @auto_move_data
    def inference(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        """
        High level inference method.

        Runs the inference (encoder) model.
        """
        # log the input to the variational distribution for numerical stability
        x_ = torch.log1p(x)
        # get variational parameters via the encoder networks
        qz_m = self.mean_encoder(x_)
        qz_v = self.var_encoder(x_)
        # get one sample to feed to the generative model
        # under the hood here is the Reparametrization trick (Rsample)
        z = Normal(qz_m, torch.sqrt(qz_v)).rsample()

        return {"qz_m": qz_m, "qz_v": qz_v, "z": z}

    def _get_generative_input(
        self, tensors: dict[str, torch.Tensor], inference_outputs: dict[str, torch.Tensor]
    ) -> dict[str, torch.Tensor]:
        return {
            "z": inference_outputs["z"],
            "library": torch.sum(tensors[REGISTRY_KEYS.X_KEY], dim=1, keepdim=True),
        }

    @auto_move_data
    def generative(self, z: torch.Tensor, library: torch.Tensor) -> dict[str, torch.Tensor]:
        """Runs the generative model."""
        # get the "normalized" mean of the negative binomial
        px_scale = self.decoder(z)
        # get the mean of the negative binomial
        px_rate = library * px_scale
        # get the dispersion parameter
        theta = torch.exp(self.log_theta)

        return {
            "px_scale": px_scale,
            "theta": theta,
            "px_rate": px_rate,
        }

    def loss(
        self,
        tensors: dict[str, torch.Tensor],
        inference_outputs: dict[str, torch.Tensor],
        generative_outputs: dict[str, torch.Tensor],
    ) -> LossOutput:
        # here, we would like to form the ELBO. There are two terms:
        #   1. one that pertains to the likelihood of the data
        #   2. one that pertains to the variational distribution
        # so we extract all the required information
        x = tensors[REGISTRY_KEYS.X_KEY]
        px_rate = generative_outputs["px_rate"]
        theta = generative_outputs["theta"]
        qz_m = inference_outputs["qz_m"]
        qz_v = inference_outputs["qz_v"]

        # term 1
        # the pytorch NB distribution uses a different parameterization
        # so we must apply a quick transformation (included in scvi-tools, but here we use the
        # pytorch code)
        nb_logits = (px_rate + 1e-4).log() - (theta + 1e-4).log()
        log_lik = NegativeBinomial(total_count=theta, logits=nb_logits).log_prob(x).sum(dim=-1)

        # term 2
        prior_dist = Normal(torch.zeros_like(qz_m), torch.ones_like(qz_v))
        var_post_dist = Normal(qz_m, torch.sqrt(qz_v))
        kl_divergence = kl(var_post_dist, prior_dist).sum(dim=1)

        elbo = log_lik - kl_divergence
        loss = torch.mean(-elbo)
        return LossOutput(
            loss=loss,
            reconstruction_loss=-log_lik,
            kl_local=kl_divergence,
            kl_global=0.0,
        )
```

Example 31 (python):
```python
class MyModule(BaseModuleClass):
    """Skeleton Variational auto-encoder model.

    Here we implement a basic version of scVI's underlying VAE [Lopez18]_.
    This implementation is for instructional purposes only.

    Parameters
    ----------
    n_input
        Number of input genes.
    n_latent
        Dimensionality of the latent space.
    """

    def __init__(
        self,
        n_input: int,
        n_latent: int = 10,
    ):
        super().__init__()
        # in the init, we create the parameters of our elementary stochastic computation unit.

        # First, we setup the parameters of the generative model
        self.decoder = MyNeuralNet(n_latent, n_input, "softmax")
        self.log_theta = torch.nn.Parameter(torch.randn(n_input))

        # Second, we setup the parameters of the variational distribution
        self.mean_encoder = MyNeuralNet(n_input, n_latent, "none")
        self.var_encoder = MyNeuralNet(n_input, n_latent, "exp")

    def _get_inference_input(self, tensors: dict[str, torch.Tensor]) -> dict[str, torch.Tensor]:
        """Parse the dictionary to get appropriate args"""
        # let us fetch the raw counts, and add them to the dictionary
        return {"x": tensors[REGISTRY_KEYS.X_KEY]}

    @auto_move_data
    def inference(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        """
        High level inference method.

        Runs the inference (encoder) model.
        """
        # log the input to the variational distribution for numerical stability
        x_ = torch.log1p(x)
        # get variational parameters via the encoder networks
        qz_m = self.mean_encoder(x_)
        qz_v = self.var_encoder(x_)
        # get one sample to feed to the generative model
        # under the hood here is the Reparametrization trick (Rsample)
        z = Normal(qz_m, torch.sqrt(qz_v)).rsample()

        return {"qz_m": qz_m, "qz_v": qz_v, "z": z}

    def _get_generative_input(
        self, tensors: dict[str, torch.Tensor], inference_outputs: dict[str, torch.Tensor]
    ) -> dict[str, torch.Tensor]:
        return {
            "z": inference_outputs["z"],
            "library": torch.sum(tensors[REGISTRY_KEYS.X_KEY], dim=1, keepdim=True),
        }

    @auto_move_data
    def generative(self, z: torch.Tensor, library: torch.Tensor) -> dict[str, torch.Tensor]:
        """Runs the generative model."""
        # get the "normalized" mean of the negative binomial
        px_scale = self.decoder(z)
        # get the mean of the negative binomial
        px_rate = library * px_scale
        # get the dispersion parameter
        theta = torch.exp(self.log_theta)

        return {
            "px_scale": px_scale,
            "theta": theta,
            "px_rate": px_rate,
        }

    def loss(
        self,
        tensors: dict[str, torch.Tensor],
        inference_outputs: dict[str, torch.Tensor],
        generative_outputs: dict[str, torch.Tensor],
    ) -> LossOutput:
        # here, we would like to form the ELBO. There are two terms:
        #   1. one that pertains to the likelihood of the data
        #   2. one that pertains to the variational distribution
        # so we extract all the required information
        x = tensors[REGISTRY_KEYS.X_KEY]
        px_rate = generative_outputs["px_rate"]
        theta = generative_outputs["theta"]
        qz_m = inference_outputs["qz_m"]
        qz_v = inference_outputs["qz_v"]

        # term 1
        # the pytorch NB distribution uses a different parameterization
        # so we must apply a quick transformation (included in scvi-tools, but here we use the
        # pytorch code)
        nb_logits = (px_rate + 1e-4).log() - (theta + 1e-4).log()
        log_lik = NegativeBinomial(total_count=theta, logits=nb_logits).log_prob(x).sum(dim=-1)

        # term 2
        prior_dist = Normal(torch.zeros_like(qz_m), torch.ones_like(qz_v))
        var_post_dist = Normal(qz_m, torch.sqrt(qz_v))
        kl_divergence = kl(var_post_dist, prior_dist).sum(dim=1)

        elbo = log_lik - kl_divergence
        loss = torch.mean(-elbo)
        return LossOutput(
            loss=loss,
            reconstruction_loss=-log_lik,
            kl_local=kl_divergence,
            kl_global=0.0,
        )
```

Example 32 (unknown):
```unknown
# try creating a module and see the description:
MyModule(100, 10)
```

Example 33 (unknown):
```unknown
# try creating a module and see the description:
MyModule(100, 10)
```

Example 34 (unknown):
```unknown
MyModule(
  (decoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
    (transformation): Softmax(dim=-1)
  )
  (mean_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
  )
  (var_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
  )
)
```

Example 35 (unknown):
```unknown
MyModule(
  (decoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
    (transformation): Softmax(dim=-1)
  )
  (mean_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
  )
  (var_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
  )
)
```

Example 36 (unknown):
```unknown
PyroModuleClass
```

Example 37 (unknown):
```unknown
_get_fn_args_from_batch()
```

Example 38 (python):
```python
class MyPyroModule(PyroBaseModuleClass):
    def __init__(self, n_input, n_latent):
        super().__init__()
        self.n_latent = n_latent
        self.n_input = n_input
        # in the init, we create the parameters of our elementary stochastic computation unit.

        # First, we setup the parameters of the generative model
        self.decoder = MyNeuralNet(n_latent, n_input, "softmax")
        self.log_theta = torch.nn.Parameter(torch.randn(n_input))

        # Second, we setup the parameters of the variational distribution
        self.mean_encoder = MyNeuralNet(n_input, n_latent, "none")
        self.var_encoder = MyNeuralNet(n_input, n_latent, "exp")

    @staticmethod
    def _get_fn_args_from_batch(tensor_dict):
        x = tensor_dict[REGISTRY_KEYS.X_KEY]
        library = torch.sum(x, dim=1, keepdim=True)
        return (x, library), {}

    def model(self, x, library):
        # register PyTorch module `decoder` with Pyro
        pyro.module("scvi", self)
        with pyro.plate("data", x.shape[0]):
            # setup hyperparameters for prior p(z)
            z_loc = x.new_zeros(torch.Size((x.shape[0], self.n_latent)))
            z_scale = x.new_ones(torch.Size((x.shape[0], self.n_latent)))
            # sample from prior (value will be sampled by guide when computing the ELBO)
            z = pyro.sample("latent", dist.Normal(z_loc, z_scale).to_event(1))
            # get the "normalized" mean of the negative binomial
            px_scale = self.decoder(z)
            # get the mean of the negative binomial
            px_rate = library * px_scale
            # get the dispersion parameter
            theta = torch.exp(self.log_theta)
            # build count distribution
            nb_logits = (px_rate + 1e-4).log() - (theta + 1e-4).log()
            x_dist = dist.NegativeBinomial(total_count=theta, logits=nb_logits)
            # score against actual counts
            pyro.sample("obs", x_dist.to_event(1), obs=x)

    def guide(self, x, log_library):
        # define the guide (i.e. variational distribution) q(z|x)
        pyro.module("scvi", self)
        with pyro.plate("data", x.shape[0]):
            # use the encoder to get the parameters used to define q(z|x)
            x_ = torch.log(1 + x)
            qz_m = self.mean_encoder(x_)
            qz_v = self.var_encoder(x_)
            # sample the latent code z
            pyro.sample("latent", dist.Normal(qz_m, torch.sqrt(qz_v)).to_event(1))
```

Example 39 (python):
```python
class MyPyroModule(PyroBaseModuleClass):
    def __init__(self, n_input, n_latent):
        super().__init__()
        self.n_latent = n_latent
        self.n_input = n_input
        # in the init, we create the parameters of our elementary stochastic computation unit.

        # First, we setup the parameters of the generative model
        self.decoder = MyNeuralNet(n_latent, n_input, "softmax")
        self.log_theta = torch.nn.Parameter(torch.randn(n_input))

        # Second, we setup the parameters of the variational distribution
        self.mean_encoder = MyNeuralNet(n_input, n_latent, "none")
        self.var_encoder = MyNeuralNet(n_input, n_latent, "exp")

    @staticmethod
    def _get_fn_args_from_batch(tensor_dict):
        x = tensor_dict[REGISTRY_KEYS.X_KEY]
        library = torch.sum(x, dim=1, keepdim=True)
        return (x, library), {}

    def model(self, x, library):
        # register PyTorch module `decoder` with Pyro
        pyro.module("scvi", self)
        with pyro.plate("data", x.shape[0]):
            # setup hyperparameters for prior p(z)
            z_loc = x.new_zeros(torch.Size((x.shape[0], self.n_latent)))
            z_scale = x.new_ones(torch.Size((x.shape[0], self.n_latent)))
            # sample from prior (value will be sampled by guide when computing the ELBO)
            z = pyro.sample("latent", dist.Normal(z_loc, z_scale).to_event(1))
            # get the "normalized" mean of the negative binomial
            px_scale = self.decoder(z)
            # get the mean of the negative binomial
            px_rate = library * px_scale
            # get the dispersion parameter
            theta = torch.exp(self.log_theta)
            # build count distribution
            nb_logits = (px_rate + 1e-4).log() - (theta + 1e-4).log()
            x_dist = dist.NegativeBinomial(total_count=theta, logits=nb_logits)
            # score against actual counts
            pyro.sample("obs", x_dist.to_event(1), obs=x)

    def guide(self, x, log_library):
        # define the guide (i.e. variational distribution) q(z|x)
        pyro.module("scvi", self)
        with pyro.plate("data", x.shape[0]):
            # use the encoder to get the parameters used to define q(z|x)
            x_ = torch.log(1 + x)
            qz_m = self.mean_encoder(x_)
            qz_v = self.var_encoder(x_)
            # sample the latent code z
            pyro.sample("latent", dist.Normal(qz_m, torch.sqrt(qz_v)).to_event(1))
```

Example 40 (unknown):
```unknown
# try creating an object
MyPyroModule(10, 100)
```

Example 41 (unknown):
```unknown
# try creating an object
MyPyroModule(10, 100)
```

Example 42 (unknown):
```unknown
MyPyroModule(
  (decoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
    (transformation): Softmax(dim=-1)
  )
  (mean_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
  )
  (var_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
  )
)
```

Example 43 (unknown):
```unknown
MyPyroModule(
  (decoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=100, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=10, bias=True)
    )
    (transformation): Softmax(dim=-1)
  )
  (mean_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
  )
  (var_encoder): MyNeuralNet(
    (neural_net): Sequential(
      (0): Linear(in_features=10, out_features=128, bias=True)
      (1): ReLU()
      (2): Linear(in_features=128, out_features=100, bias=True)
    )
  )
)
```

---

## Development — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/index_dev.html

**Contents:**
- Development
- Development#
    - Data handling in scvi-tools
    - Constructing a probabilistic module
    - Constructing a high-level model

This section features tutorials to guide through the construction of a model with scvi-tools. For an example of how scvi-tools can be used in an independent package, see the simple-scvi [example].

For questions about developing with scvi-tools, please use the [forum] or [zulip].

Data handling in scvi-tools Learn about how data is handled in scvi-tools Development

Learn about how data is handled in scvi-tools

Constructing a probabilistic module Implement a novel statistical method for single-cell omics data as a module Development

Implement a novel statistical method for single-cell omics data as a module

Constructing a high-level model Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects Development

Implement an scvi-tools model class to provide a convenient interface for the lower-level module objects

Multi-resolution deconvolution of spatial transcriptomics in R

Data handling in scvi-tools

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Train a scVI model using Census data — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/tutorials/notebooks/custom_dl/tiledb.html

**Contents:**
- Train a scVI model using Census data
- Contents
- Train a scVI model using Census data#
- Plan for this tutorial#
- Training the model#
- Generate cell embeddings#
- Analyzing the results#
- SCANVI#
- Compare to regular SCANVI#
- Compute integration metrics#

This notebook demonstrates a scalable approach to training an scVI model on Census data. The scvi-tools library is built around PyTorch Lightning. TileDB-SOMA-ML assists with streaming Census query results to PyTorch in batches, allowing for training datasets larger than available RAM.

Generate cell embeddings

Analyzing the results

Running the following cell will install tutorial dependencies on Google Colab only. It will have no effect on environments other than Google Colab.

Let’s start by importing the necessary dependencies.

We’ll now prepare the necessary parameters for running a training pass of the model.

For this notebook, we’ll use a stable version of the Census:

We’ll also do two types of filtering.

For cells, we will apply a filter to only select primary cells, with at least 300 expressed genes (nnz >= 300). For notebook demonstration purposes, we will also apply a tissue filtering so that the training can happen on a laptop. The same approach can be used on datasets much larger than available RAM. (A GPU is recommended, though.)

For genes, we will apply a filter so that only the top highly variable genes (HVG) are included in the training. This is a commonly used dimensionality reduction approach and is recommended on production models as well.

Let’s define a few parameters:

We define the batch to be a multivariate parameters

For HVG, we can use the highly_variable_genes function provided in cellxgene_census, which can compute HVGs in constant memory:

Once we know the id’s of the HVG’s we can select only them using the tiledb query mechanism

We will now introduce a helper class TileDBDataModule to connect SCVI with TileDB-SOMA-ML with PyTorch Lightning. It subclasses LightningDataModule and:

Uses TileDB-SOMA-ML to prepare a DataLoader for the results of a SOMA ExperimentAxisQuery on the Census.

Derives each cell’s scVI batch label as a tuple of obs attributes: dataset_id, donor_id.

Don’t confuse each cell’s label for scVI “batch” integration with a training data “batch” generated by the DataLoader.

Converts the RNA counts and batch labels to a dict of tensors for each training data batch, as scVI expects.

Most parameters to TileDBDataModule are passed through to the tiledbsoma_ml.ExperimentDataset initializer; see that documentation to understand how it can be tuned.

In particular, here are some parameters of interest:

shuffle: shuffles the result cell order, which is often advisable for model training.

batch_size: controls the size (number of cells) in each training data batch, in turn controlling memory usage.

dataloader_kwargs: DataLoader tuning, for example controlling parallelization.

We can now create the scVI model object:

Then, we can invoke the .train method which will start the training loop.

We can now save the trained model. As of the current writing, scvi-tools doesn’t support saving a model that wasn’t generated through an AnnData loader, so we’ll use some custom code:

We will now load the model back and use it to generate cell embeddings (the latent space), which can then be used for further analysis. Loading the model similarly involves some custom code.

We will now generate the cell embeddings for this model, using the get_latent_representation function available in scvi-tools.

We can use another instance of the SCVIDataModule for the forward pass, so we don’t need to load the whole dataset in memory. This will have shuffling disabled to make it easier to join the embeddings later. We also want to restore the list of scVI batch labels from the training data, ensuring our forward pass will map batch labels to tensors in the expected way (although this specific example would work regardless, since it reuses the same query).

To feed the data to get_latent_representation, we operate inference_datamodule as PyTorch Lightning would during training:

We successfully trained the model and generated embeddings using limited memory. Even on the full Census, this has been tested to run with less than 30G of memory.

We will now take a look at the UMAP for the generated embedding. Note that we need to extract the adata out of the census data.

In order to do this, we’ll use scanpy which accepts an AnnData object, so we’ll generate one using the get_anndata utility function:

Add the generated embedding (stored in latent) in the obsm slot of the AnnData object:

We can now generate the neighbors and the UMAP.

lets train the actual adata that we extracted the normal way in order to see the integration

We will repeat the same analysis, but this time with SCANVI model for predicting cell type labels

Extracting Embedding and creaTing UMAPs

Calculate Predictions

As expected SCANVI outperforms the SCVI using the labels data, however as can be seen the regular use of Anndataloader dataloader gives 5% better integration results that the census dataloader

Train a scVI model using Lamin

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 2 (python):
```python
!pip install --quiet scvi-colab
from scvi_colab import install

install()
```

Example 3 (python):
```python
import warnings

import cellxgene_census
import numpy as np
import scanpy as sc
import scvi
import tiledbsoma as soma
from cellxgene_census.experimental.pp import highly_variable_genes
from scvi.dataloaders import TileDBDataModule

warnings.filterwarnings("ignore")
```

Example 4 (python):
```python
import warnings

import cellxgene_census
import numpy as np
import scanpy as sc
import scvi
import tiledbsoma as soma
from cellxgene_census.experimental.pp import highly_variable_genes
from scvi.dataloaders import TileDBDataModule

warnings.filterwarnings("ignore")
```

Example 5 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 6 (unknown):
```unknown
→ connected lamindb: anonymous/lamindb_collection_scanvi
```

Example 7 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 8 (python):
```python
scvi.settings.seed = 0
print("Last run with scvi-tools version:", scvi.__version__)
```

Example 9 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 10 (unknown):
```unknown
census = cellxgene_census.open_soma(census_version="2023-12-15")
```

Example 11 (unknown):
```unknown
experiment_name = "mus_musculus"
```

Example 12 (unknown):
```unknown
experiment_name = "mus_musculus"
```

Example 13 (unknown):
```unknown
obs_val_filt = (
    "is_primary_data == True and "
    'cell_type in ["B cell", "T cell", "macrophage", "fibroblast", "endothelial", '
    '"myeloid", "lymphocyte", "natural killer cell", "CD4-positive, alpha-beta T cell", '
    '"CD8-positive, alpha-beta T cell"] and '
    'donor_id not in ["pooled"] and '
    'dataset_id in ["58b01044-c5e5-4b0f-8a2d-6ebf951e01ff", '
    '"48b37086-25f7-4ecd-be66-f5bb378e3aea"] and '
    'tissue_general not in ["vasculature", "skeletal system", "skin of body"] and '
    "nnz >= 300"
)
```

Example 14 (unknown):
```unknown
obs_val_filt = (
    "is_primary_data == True and "
    'cell_type in ["B cell", "T cell", "macrophage", "fibroblast", "endothelial", '
    '"myeloid", "lymphocyte", "natural killer cell", "CD4-positive, alpha-beta T cell", '
    '"CD8-positive, alpha-beta T cell"] and '
    'donor_id not in ["pooled"] and '
    'dataset_id in ["58b01044-c5e5-4b0f-8a2d-6ebf951e01ff", '
    '"48b37086-25f7-4ecd-be66-f5bb378e3aea"] and '
    'tissue_general not in ["vasculature", "skeletal system", "skin of body"] and '
    "nnz >= 300"
)
```

Example 15 (unknown):
```unknown
batch_keys = [
    "dataset_id",
    "donor_id",
    "assay",
    "tissue_general",
]
```

Example 16 (unknown):
```unknown
batch_keys = [
    "dataset_id",
    "donor_id",
    "assay",
    "tissue_general",
]
```

Example 17 (unknown):
```unknown
highly_variable_genes
```

Example 18 (unknown):
```unknown
cellxgene_census
```

Example 19 (unknown):
```unknown
top_n_hvg = 5000
hvgs_df = highly_variable_genes(
    census["census_data"][experiment_name].axis_query(
        measurement_name="RNA", obs_query=soma.AxisQuery(value_filter=obs_val_filt)
    ),
    n_top_genes=top_n_hvg,
    batch_key=batch_keys,
)
hv = hvgs_df.highly_variable
hv_idx = hv[hv].index
```

Example 20 (unknown):
```unknown
top_n_hvg = 5000
hvgs_df = highly_variable_genes(
    census["census_data"][experiment_name].axis_query(
        measurement_name="RNA", obs_query=soma.AxisQuery(value_filter=obs_val_filt)
    ),
    n_top_genes=top_n_hvg,
    batch_key=batch_keys,
)
hv = hvgs_df.highly_variable
hv_idx = hv[hv].index
```

Example 21 (unknown):
```unknown
hvg_query = census["census_data"][experiment_name].axis_query(
    measurement_name="RNA",
    obs_query=soma.AxisQuery(value_filter=obs_val_filt),
    var_query=soma.AxisQuery(coords=(list(hv_idx),)),
)
```

Example 22 (unknown):
```unknown
hvg_query = census["census_data"][experiment_name].axis_query(
    measurement_name="RNA",
    obs_query=soma.AxisQuery(value_filter=obs_val_filt),
    var_query=soma.AxisQuery(coords=(list(hv_idx),)),
)
```

Example 23 (unknown):
```unknown
TileDBDataModule
```

Example 24 (unknown):
```unknown
LightningDataModule
```

Example 25 (unknown):
```unknown
ExperimentAxisQuery
```

Example 26 (python):
```python
datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=1024,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
    accelerator="gpu",
    device=1,
    return_sparse_X=False,
)
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 27 (python):
```python
datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=1024,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
    accelerator="gpu",
    device=1,
    return_sparse_X=False,
)
print(datamodule.n_obs, datamodule.n_vars, datamodule.n_batch)
```

Example 28 (unknown):
```unknown
99861 5000 148
```

Example 29 (unknown):
```unknown
99861 5000 148
```

Example 30 (unknown):
```unknown
TileDBDataModule
```

Example 31 (unknown):
```unknown
tiledbsoma_ml.ExperimentDataset
```

Example 32 (unknown):
```unknown
dataloader_kwargs
```

Example 33 (python):
```python
n_layers = 1
n_latent = 10
datamodule.setup()
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    n_layers=n_layers,
    n_latent=n_latent,
)
```

Example 34 (python):
```python
n_layers = 1
n_latent = 10
datamodule.setup()
model = scvi.model.SCVI(
    adata=None,
    registry=datamodule.registry,
    n_layers=n_layers,
    n_latent=n_latent,
)
```

Example 35 (python):
```python
import gc

gc.collect()
```

Example 36 (python):
```python
import gc

gc.collect()
```

Example 37 (python):
```python
import time

start = time.time()
model.train(
    datamodule=datamodule,
    max_epochs=40,
    batch_size=1024,
    plan_kwargs={"lr": 2e-2},
    early_stopping=False,
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 38 (python):
```python
import time

start = time.time()
model.train(
    datamodule=datamodule,
    max_epochs=40,
    batch_size=1024,
    plan_kwargs={"lr": 2e-2},
    early_stopping=False,
)
end = time.time()
print(f"Elapsed time: {end - start:.2f} seconds")
```

Example 39 (unknown):
```unknown
Elapsed time: 11299.79 seconds
```

Example 40 (unknown):
```unknown
Elapsed time: 11299.79 seconds
```

Example 41 (unknown):
```unknown
model.history.keys()
```

Example 42 (unknown):
```unknown
model.history.keys()
```

Example 43 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 44 (unknown):
```unknown
dict_keys(['kl_weight', 'train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train'])
```

Example 45 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 46 (unknown):
```unknown
model.history["elbo_train"].tail()
```

Example 47 (unknown):
```unknown
model.save("census_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 48 (unknown):
```unknown
model.save("census_model", save_anndata=False, overwrite=True, datamodule=datamodule)
```

Example 49 (python):
```python
# scvi.model.SCVI.load("census_model", adata=False)
```

Example 50 (python):
```python
# scvi.model.SCVI.load("census_model", adata=False)
```

Example 51 (unknown):
```unknown
get_latent_representation
```

Example 52 (unknown):
```unknown
SCVIDataModule
```

Example 53 (unknown):
```unknown
inference_datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule.setup()
```

Example 54 (unknown):
```unknown
inference_datamodule = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule.setup()
```

Example 55 (unknown):
```unknown
get_latent_representation
```

Example 56 (unknown):
```unknown
inference_datamodule
```

Example 57 (python):
```python
latent = model.get_latent_representation(dataloader=inference_datamodule.inference_dataloader())
latent.shape
```

Example 58 (python):
```python
latent = model.get_latent_representation(dataloader=inference_datamodule.inference_dataloader())
latent.shape
```

Example 59 (unknown):
```unknown
(99861, 10)
```

Example 60 (unknown):
```unknown
(99861, 10)
```

Example 61 (unknown):
```unknown
get_anndata
```

Example 62 (python):
```python
adata = cellxgene_census.get_anndata(
    census,
    organism=experiment_name,
    obs_value_filter=obs_val_filt,
)
```

Example 63 (python):
```python
adata = cellxgene_census.get_anndata(
    census,
    organism=experiment_name,
    obs_value_filter=obs_val_filt,
)
```

Example 64 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]), inference_datamodule.train_dataset.query_ids.obs_joinids
)

adata.obsm["scvi"] = latent
```

Example 65 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]), inference_datamodule.train_dataset.query_ids.obs_joinids
)

adata.obsm["scvi"] = latent
```

Example 66 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 67 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi", key_added="scvi")
sc.tl.umap(adata, neighbors_key="scvi")
```

Example 68 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 69 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 70 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 71 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 72 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI")
```

Example 73 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI")
```

Example 74 (python):
```python
adata.obs["batch"] = adata.obs[batch_keys].agg("//".join, axis=1).astype("category")
```

Example 75 (python):
```python
adata.obs["batch"] = adata.obs[batch_keys].agg("//".join, axis=1).astype("category")
```

Example 76 (python):
```python
adata.obs["batch"].nunique()
```

Example 77 (python):
```python
adata.obs["batch"].nunique()
```

Example 78 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 79 (python):
```python
adata.layers["counts"] = adata.X.copy()  # preserve counts
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
adata.raw = adata  # freeze the state in `.raw`
```

Example 80 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=top_n_hvg,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="dataset_id",
)
```

Example 81 (python):
```python
sc.pp.highly_variable_genes(
    adata,
    n_top_genes=top_n_hvg,
    subset=True,
    layer="counts",
    flavor="seurat_v3",
    batch_key="dataset_id",
)
```

Example 82 (unknown):
```unknown
AnnData object with n_obs × n_vars = 99861 × 5000
    obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch'
    var: 'soma_joinid', 'feature_id', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'scvi', 'umap', 'dataset_id_colors', 'donor_id_colors', 'assay_colors', 'tissue_general_colors', 'cell_type_colors', 'log1p', 'hvg'
    obsm: 'scvi', 'X_umap'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities'
```

Example 83 (unknown):
```unknown
AnnData object with n_obs × n_vars = 99861 × 5000
    obs: 'soma_joinid', 'dataset_id', 'assay', 'assay_ontology_term_id', 'cell_type', 'cell_type_ontology_term_id', 'development_stage', 'development_stage_ontology_term_id', 'disease', 'disease_ontology_term_id', 'donor_id', 'is_primary_data', 'self_reported_ethnicity', 'self_reported_ethnicity_ontology_term_id', 'sex', 'sex_ontology_term_id', 'suspension_type', 'tissue', 'tissue_ontology_term_id', 'tissue_general', 'tissue_general_ontology_term_id', 'raw_sum', 'nnz', 'raw_mean_nnz', 'raw_variance_nnz', 'n_measured_vars', 'batch'
    var: 'soma_joinid', 'feature_id', 'feature_name', 'feature_length', 'nnz', 'n_measured_obs', 'highly_variable', 'highly_variable_rank', 'means', 'variances', 'variances_norm', 'highly_variable_nbatches'
    uns: 'scvi', 'umap', 'dataset_id_colors', 'donor_id_colors', 'assay_colors', 'tissue_general_colors', 'cell_type_colors', 'log1p', 'hvg'
    obsm: 'scvi', 'X_umap'
    layers: 'counts'
    obsp: 'scvi_distances', 'scvi_connectivities'
```

Example 84 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", categorical_covariate_keys=batch_keys)
```

Example 85 (python):
```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", categorical_covariate_keys=batch_keys)
```

Example 86 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 87 (python):
```python
# model_census3 = scvi.model.SCVI.load("census_model", adata=adata)
model_census3 = scvi.model.SCVI(adata)
```

Example 88 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 89 (python):
```python
start2 = time.time()
model_census3.train(
    max_epochs=100,
)
end2 = time.time()
print(f"Elapsed time: {end2 - start2:.2f} seconds")
```

Example 90 (unknown):
```unknown
Elapsed time: 315.05 seconds
```

Example 91 (unknown):
```unknown
Elapsed time: 315.05 seconds
```

Example 92 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 93 (unknown):
```unknown
model_census3.history["elbo_train"].tail()
```

Example 94 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 95 (python):
```python
adata.obsm["scvi_non_dataloder"] = model_census3.get_latent_representation()
```

Example 96 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 97 (python):
```python
sc.pp.neighbors(adata, use_rep="scvi_non_dataloder", key_added="scvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scvi_non_dataloder")
```

Example 98 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_adata_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 99 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCVI_adata_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 100 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_adata_" + x for x in ["assay", "tissue_general"]],
)
```

Example 101 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCVI_adata_" + x for x in ["assay", "tissue_general"]],
)
```

Example 102 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI_adata")
```

Example 103 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCVI_adata")
```

Example 104 (python):
```python
import gc

gc.collect()
```

Example 105 (python):
```python
import gc

gc.collect()
```

Example 106 (python):
```python
label_keys = ["cell_type"]
datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=8192,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 107 (python):
```python
label_keys = ["cell_type"]
datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_size=8192,
    shuffle=True,
    seed=42,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
print(
    datamodule_scanvi.n_obs,
    datamodule_scanvi.n_vars,
    datamodule_scanvi.n_batch,
    datamodule_scanvi.n_labels,
)
```

Example 108 (unknown):
```unknown
99861 5000 148 9
```

Example 109 (unknown):
```unknown
99861 5000 148 9
```

Example 110 (unknown):
```unknown
datamodule_scanvi.label_keys
```

Example 111 (unknown):
```unknown
datamodule_scanvi.label_keys
```

Example 112 (unknown):
```unknown
['cell_type']
```

Example 113 (unknown):
```unknown
['cell_type']
```

Example 114 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup()
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    n_layers=n_layers,
    n_latent=n_latent,
    gene_likelihood="nb",
    encode_covariates=False,
    datamodule=datamodule_scanvi,
)
```

Example 115 (python):
```python
# We can now create the scanVI model object and train it:
datamodule_scanvi.setup()
model_scanvi = scvi.model.SCANVI(
    adata=None,
    registry=datamodule_scanvi.registry,
    n_layers=n_layers,
    n_latent=n_latent,
    gene_likelihood="nb",
    encode_covariates=False,
    datamodule=datamodule_scanvi,
)
```

Example 116 (python):
```python
start3 = time.time()
model_scanvi.train(
    datamodule=datamodule_scanvi,
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 1e-3},
    early_stopping=False,
    n_samples_per_label=100,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 117 (python):
```python
start3 = time.time()
model_scanvi.train(
    datamodule=datamodule_scanvi,
    max_epochs=100,
    batch_size=1024,
    plan_kwargs={"lr": 1e-3},
    early_stopping=False,
    n_samples_per_label=100,
)
end3 = time.time()
print(f"Elapsed time: {end3 - start3:.2f} seconds")
```

Example 118 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 26865.80 seconds
```

Example 119 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 26865.80 seconds
```

Example 120 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 121 (unknown):
```unknown
model_scanvi.history.keys()
```

Example 122 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 123 (unknown):
```unknown
dict_keys(['train_loss_step', 'train_loss_epoch', 'elbo_train', 'reconstruction_loss_train', 'kl_local_train', 'kl_global_train', 'train_classification_loss', 'train_accuracy', 'train_f1_score', 'train_calibration_error'])
```

Example 124 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 125 (unknown):
```unknown
model_scanvi.history["train_accuracy"].tail()
```

Example 126 (unknown):
```unknown
model_scanvi.history["train_f1_score"].tail()
```

Example 127 (unknown):
```unknown
model_scanvi.history["train_f1_score"].tail()
```

Example 128 (unknown):
```unknown
model_scanvi.save(
    "census_model_scanvi", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 129 (unknown):
```unknown
model_scanvi.save(
    "census_model_scanvi", save_anndata=False, overwrite=True, datamodule=datamodule_scanvi
)
```

Example 130 (unknown):
```unknown
['cell_type']
```

Example 131 (unknown):
```unknown
['cell_type']
```

Example 132 (unknown):
```unknown
# Generate cell embeddings
inference_datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule_scanvi.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule_scanvi.setup()
```

Example 133 (unknown):
```unknown
# Generate cell embeddings
inference_datamodule_scanvi = TileDBDataModule(
    hvg_query,
    layer_name="raw",
    batch_labels=datamodule_scanvi.batch_labels,
    batch_size=1024,
    shuffle=False,
    batch_column_names=batch_keys,
    label_keys=label_keys,
    unlabeled_category="label_0",
    model_name="SCANVI",
    dataloader_kwargs={"num_workers": 0, "persistent_workers": False},
)
inference_datamodule_scanvi.setup()
```

Example 134 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]),
    inference_datamodule_scanvi.train_dataset.query_ids.obs_joinids,
)
```

Example 135 (python):
```python
# verify cell order:
assert np.array_equal(
    np.array(adata.obs["soma_joinid"]),
    inference_datamodule_scanvi.train_dataset.query_ids.obs_joinids,
)
```

Example 136 (python):
```python
latent_scanvi = model_scanvi.get_latent_representation(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
latent_scanvi.shape
```

Example 137 (python):
```python
latent_scanvi = model_scanvi.get_latent_representation(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
latent_scanvi.shape
```

Example 138 (unknown):
```unknown
(99861, 10)
```

Example 139 (unknown):
```unknown
(99861, 10)
```

Example 140 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 141 (python):
```python
adata.obsm["scanvi"] = latent_scanvi
```

Example 142 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 143 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi", key_added="scanvi")
sc.tl.umap(adata, neighbors_key="scanvi")
```

Example 144 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 145 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 146 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 147 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI_" + x for x in ["assay", "tissue_general"]],
)
```

Example 148 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI")
```

Example 149 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI")
```

Example 150 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
```

Example 151 (python):
```python
adata.obs["predictions_scanvi"] = model_scanvi.predict(
    dataloader=inference_datamodule_scanvi.inference_dataloader()
)
```

Example 152 (python):
```python
adata.obs["cell_type"].value_counts()
```

Example 153 (python):
```python
adata.obs["cell_type"].value_counts()
```

Example 154 (unknown):
```unknown
cell_type
B cell                             53571
macrophage                         16210
T cell                             11354
CD8-positive, alpha-beta T cell     6867
natural killer cell                 4575
CD4-positive, alpha-beta T cell     3919
fibroblast                          1813
lymphocyte                          1552
Name: count, dtype: int64
```

Example 155 (unknown):
```unknown
cell_type
B cell                             53571
macrophage                         16210
T cell                             11354
CD8-positive, alpha-beta T cell     6867
natural killer cell                 4575
CD4-positive, alpha-beta T cell     3919
fibroblast                          1813
lymphocyte                          1552
Name: count, dtype: int64
```

Example 156 (python):
```python
adata.obs["predictions_scanvi"].value_counts()
```

Example 157 (python):
```python
adata.obs["predictions_scanvi"].value_counts()
```

Example 158 (unknown):
```unknown
predictions_scanvi
B cell                             53555
lymphocyte                         16239
T cell                             11350
CD8-positive, alpha-beta T cell     6885
macrophage                          4601
CD4-positive, alpha-beta T cell     3891
fibroblast                          1820
label_0                             1520
Name: count, dtype: int64
```

Example 159 (unknown):
```unknown
predictions_scanvi
B cell                             53555
lymphocyte                         16239
T cell                             11350
CD8-positive, alpha-beta T cell     6885
macrophage                          4601
CD4-positive, alpha-beta T cell     3891
fibroblast                          1820
label_0                             1520
Name: count, dtype: int64
```

Example 160 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 161 (python):
```python
df = adata.obs.groupby(["cell_type", "predictions_scanvi"]).size().unstack(fill_value=0)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 162 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 163 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 164 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    categorical_covariate_keys=batch_keys,
)
```

Example 165 (python):
```python
scvi.model.SCANVI.setup_anndata(
    adata,
    layer="counts",
    labels_key="cell_type",
    unlabeled_category="label_0",
    categorical_covariate_keys=batch_keys,
)
```

Example 166 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 167 (python):
```python
# model_census4 = scvi.model.SCVI.load("census_model", adata=adata)
model_census4 = scvi.model.SCANVI(adata)
```

Example 168 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 169 (python):
```python
start4 = time.time()
model_census4.train(
    max_epochs=100,
)
end4 = time.time()
print(f"Elapsed time: {end4 - start4:.2f} seconds")
```

Example 170 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 769.57 seconds
```

Example 171 (unknown):
```unknown
INFO     Training for 100 epochs.
Elapsed time: 769.57 seconds
```

Example 172 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 173 (unknown):
```unknown
model_census4.history["train_accuracy"].tail()
```

Example 174 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 175 (python):
```python
adata.obsm["scanvi_non_dataloder"] = model_census4.get_latent_representation()
```

Example 176 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 177 (python):
```python
sc.pp.neighbors(adata, use_rep="scanvi_non_dataloder", key_added="scanvi_non_dataloder")
sc.tl.umap(adata, neighbors_key="scanvi_non_dataloder")
```

Example 178 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI__non_dataloder_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 179 (python):
```python
sc.pl.umap(
    adata,
    color=["dataset_id", "donor_id"],
    title=["SCANVI__non_dataloder_" + x for x in ["dataset_id", "donor_id"]],
)
```

Example 180 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI__non_dataloder_" + x for x in ["assay", "tissue_general"]],
)
```

Example 181 (python):
```python
sc.pl.umap(
    adata,
    color=["assay", "tissue_general"],
    title=["SCANVI__non_dataloder_" + x for x in ["assay", "tissue_general"]],
)
```

Example 182 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 183 (python):
```python
sc.pl.umap(adata, color="cell_type", title="SCANVI_non_dataloder")
```

Example 184 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 185 (python):
```python
adata.obs["predictions_scanvi_non_dataloder"] = model_census4.predict()
```

Example 186 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 187 (python):
```python
df = (
    adata.obs.groupby(["cell_type", "predictions_scanvi_non_dataloder"])
    .size()
    .unstack(fill_value=0)
)
norm_df = df / df.sum(axis=0)
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 8))
_ = plt.pcolor(norm_df)
_ = plt.xticks(np.arange(0.5, len(df.columns), 1), df.columns, rotation=90)
_ = plt.yticks(np.arange(0.5, len(df.index), 1), df.index)
plt.xlabel("Predicted")
plt.ylabel("Observed")
```

Example 188 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 189 (unknown):
```unknown
Text(0, 0.5, 'Observed')
```

Example 190 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scvi_non_dataloder", "scanvi", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 191 (python):
```python
from scib_metrics.benchmark import Benchmarker

bm = Benchmarker(
    adata,
    batch_key="batch",
    label_key="cell_type",
    embedding_obsm_keys=["X_pca", "scvi", "scvi_non_dataloder", "scanvi", "scanvi_non_dataloder"],
    n_jobs=-1,
)
bm.benchmark()
```

Example 192 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 193 (unknown):
```unknown
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
INFO     8 clusters consist of a single batch or are too small. Skip.
```

Example 194 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 195 (unknown):
```unknown
bm.plot_results_table(min_max_scale=False)
```

Example 196 (unknown):
```unknown
<plottable.table.Table at 0x74954413b110>
```

Example 197 (unknown):
```unknown
<plottable.table.Table at 0x74954413b110>
```

---
