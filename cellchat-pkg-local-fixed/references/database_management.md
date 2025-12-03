# Cellchat-Pkg-Local-Fixed - Database Management

**Pages:** 12

---

## Identify over-expressed ligand-receptor interactions (pairs) within the used CellChatDB

**URL:** http://127.0.0.1:9160/man_html/identifyOverExpressedInteractions.html

**Contents:**
- Identify over-expressed ligand-receptor interactions (pairs) within the used CellChatDB
  - Description
  - Usage
  - Arguments
  - Value

Identify over-expressed ligand-receptor interactions (pairs) within the used CellChatDB

a char name used for assess the results in 'object@var.features[[features.name]]'

variable.both = TRUE will require that both ligand and receptor from one pair are over-expressed;

variable.both = FALSE will only require that either ligand or receptor from one pair is over-expressed, leading to more over-expressed ligand-receptor interactions (pairs) for further analysis.

a vector of features to use. default use all over-expressed genes in 'object@var.features[[features.name]]'

whether returning a CellChat object. If FALSE, it will return a data frame containing the over-expressed ligand-receptor pairs

A CellChat object or a data frame. If returning a CellChat object, a new element named 'LRsig' will be added into the list 'object@LR'

**Examples:**

Example 1 (unknown):
```unknown
identifyOverExpressedInteractions(
  object,
  features.name = "features",
  variable.both = TRUE,
  features = NULL,
  return.object = TRUE
)
```

Example 2 (R):
```R
identifyOverExpressedInteractions(
  object,
  features.name = "features",
  variable.both = TRUE,
  features = NULL,
  return.object = TRUE
)
```

Example 3 (unknown):
```unknown
features.name
```

Example 4 (unknown):
```unknown
variable.both
```

Example 5 (unknown):
```unknown
return.object
```

---

## Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database

**URL:** http://127.0.0.1:9160/tutorial/Update-CellChatDB.html

**Contents:**
- Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database
    - Suoqin Jin
    - 22 February, 2024
- Part I: update CellChatDB using the function updateCellChatDB
- Example 1: using L-R interactions from a simple dataframe
  - Load the required libraries
  - Step 1: Load the customized ligand-receptor pairs and the gene information
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Example 2: using L-R interactions from CellPhoneDB
  - Load the required libraries
  - Step 1: Load the database files
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Part II: update CellChatDB by manually modifying the required files
- Load the required libraries
- Step 1: Access the ligand-receptor interaction information in CellChatDB
- Step 2: Update the required files by adding users’ curated ligand-receptor pairs
- Step 3: Update CellChatDB
- Step 4: Re-build CellChat package (optional)

CellChat v2 provides the function updateCellChatDB to allow users to update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database. This function can be used as follows:

The minimum input of this function is a data frame with two columns named as ligand and receptor, and other inputs include classified pathway, complex, cofactor and gene information. Users can check the documentation of this function for more details of the required input data by typing help(updateCellChatDB) in RStudio.

Here we describe how to integrate other resources by taking another database CellTalkDB as an example. After downloading the CellTalkDB from https://github.com/ZJUFanLab/CellTalkDB, follow the four steps as follows.

The first input db is a data frame with as least two columns named as ligand and receptor. We highly suggest users to provide a column of pathway information named ‘pathway_name’ associated with each L-R pair. Other optional columns include ‘interaction_name’ and ‘interaction_name_2’. The default columns of CellChatDB can be checked via ‘colnames(CellChatDB.human$interaction)’.

Warning: If no pathway information of each L-R pair is provided, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

The second input gene_info is a data frame with at least one column named as ‘Symbol’. “When setting gene_info = NULL, the input ‘species_target’ should be provided: either ‘human’ or ‘mouse’.

The third input other_info is a list consisting of other information including a dataframe named as ‘complex’ and a dataframe named as ‘cofactor’. This additional information is not necessary. If other_info is provided, the ‘complex’ and ‘cofactor’ are dataframes with defined rownames.

Please check above for the basic requirement of the input files. In addition, users can check the detailed database information in CellChatDB.

The main ligand-receptor interaction information is stored in CellChatDB$interaction. Columns of this dataframe includes information of ligands, receptors and co-factors.

CellChatDB$geneInfo contains all gene information in mouse or other species and it should have a column named ‘Symbol’, which is not necessary to be changed when updating CellChatDB.

Optional information is stored in CellChatDB$complex and CellChatDB$cofactor, which include any ligand complex, receptor complex and cofactors. Users need to make sure that user-defined complex/cofactor names are the same in CellChatDB$interaction.

Warning: Becuase no pathway information of each L-R pair is provided in db.user here, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

Re-build CellChat package by updating the database as follows

Since cellphonedb v5, cellphonedb also introduces signalling directionality (ligand is partner A, receptor partner B) and classification of signaling pathways, which makes it easiler to make full use of CellChat’s versatile analysis by taking CellPhoneDB as an input. Here we describe how to integrate L-R interaction resources from CellPhoneDB. After downloading the cellphonedb v5 from https://github.com/ventolab/cellphonedb-data, run the following codes.

Re-build CellChat package by updating the database as follows

Here we outline the steps to update CellChatDB by manually adding user-defined ligand-receptor pairs. To do so, the format of the users’ lists must be compatible with the input files of CellChatDB.

Extract the database information in CellChatDB and then save them in a local computer, including four files: ‘geneInfo.csv’, ‘interaction_input_CellChat.csv’, ‘complex_input_CellChat.csv’, ‘and cofactor_input_CellChat.csv’. Users can do it by running the following codes in Rstudio:

Update the above four .csv files by adding users’ curated ligand-receptor pairs.

The main file is ‘interaction_input_CellChatDB.csv’. Users can first update the ligands, receptors and co-factors in the corresponding columns in ‘interaction_input_CellChatDB.csv’.

Users can then update “complex_input_CellChatDB.csv” and “cofactor_input_CellChatDB.csv” if any ligand complex, receptor complex and cofactors are updated. Users need to make sure that user-defined complex/cofactor names are the same in ‘interaction_input_CellChatDB.csv’ and “complex_input_CellChatDB.csv”, ‘interaction_input_CellChatDB.csv’ and ” cofactor_input_CellChatDB.csv”.

“geneInfo_input_CellChatDB.csv” contains all gene information in mouse and it should have a column named ‘Symbol’, which does not need to be changed when updating CellChatDB.

Update CellChatDB once updating the four .csv files. Users can do it by running the following codes in Rstudio:

Re-build CellChat package by updating the database as follows

**Examples:**

Example 1 (unknown):
```unknown
updateCellChatDB
```

Example 2 (unknown):
```unknown
updateCellChatDB
```

Example 3 (unknown):
```unknown
updateCellChatDB
```

Example 4 (unknown):
```unknown
updateCellChatDB
```

Example 5 (unknown):
```unknown
updateCellChatDB
```

Example 6 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 7 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 8 (unknown):
```unknown
help(updateCellChatDB)
```

Example 9 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 10 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 11 (unknown):
```unknown
computeCommunProb
```

Example 12 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 13 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 14 (unknown):
```unknown
CellChatDB$interaction
```

Example 15 (unknown):
```unknown
CellChatDB$geneInfo
```

Example 16 (unknown):
```unknown
CellChatDB$complex
```

Example 17 (unknown):
```unknown
CellChatDB$cofactor
```

Example 18 (unknown):
```unknown
CellChatDB$interaction
```

Example 19 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 20 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 21 (unknown):
```unknown
updateCellChatDB
```

Example 22 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 23 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 24 (unknown):
```unknown
computeCommunProb
```

Example 25 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 26 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 27 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 28 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 29 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 30 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 31 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 32 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 33 (unknown):
```unknown
updateCellChatDB
```

Example 34 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 35 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 36 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 37 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 38 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 39 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 40 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 41 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 42 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 43 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 44 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 45 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

---

## Show the description of CellChatDB databse

**URL:** http://127.0.0.1:9160/man_html/showDatabaseCategory.html

**Contents:**
- Show the description of CellChatDB databse
  - Description
  - Usage
  - Arguments

Show the description of CellChatDB databse

the number of rows in the plot

**Examples:**

Example 1 (unknown):
```unknown
showDatabaseCategory(CellChatDB, nrow = 1)
```

Example 2 (R):
```R
showDatabaseCategory(CellChatDB, nrow = 1)
```

---

## Update CellChatDB by integrating new L-R pairs from other resources or adding more information

**URL:** http://127.0.0.1:9160/man_html/updateCellChatDB.html

**Contents:**
- Update CellChatDB by integrating new L-R pairs from other resources or adding more information
  - Description
  - Usage
  - Arguments
  - Value
  - Examples

Update CellChatDB by integrating new L-R pairs from other resources or adding more information

a data frame of the customized ligand-receptor database with at least two columns named as 'ligand' and 'receptor'. We highly suggest users to provide a column of pathway information named 'pathway_name' associated with each L-R pair. Other optional columns include 'interaction_name' and 'interaction_name_2'. The default columns of CellChatDB can be checked via 'colnames(CellChatDB.human$interaction)'.

a data frame with at least one column named as 'Symbol'. "When setting gene_info = NULL, the input 'species_target' should be provided: either 'human' or 'mouse'.

a list consisting of other information including a dataframe named as 'complex' and a dataframe named as 'cofactor'. This additional information is not necessary. If other_info is provided, the 'complex' and 'cofactor' are dataframes with defined rownames.

a data frame with at least two columns named as 'Symbol' and 'AntibodyName', which will add a new column named 'AntibodyName' into 'db$geneInfo'.

whether to delete the interactions with missing pathway names when the column 'pathway_name' is provided in 'db'.

whether merging the input database with the existing CellChatDB. setting merged = TRUE, the input 'species_target' should be provided: either 'human' or 'mouse'.

the target species for output: either 'human' or 'mouse'.

a list consisting of the customized L-R database for further CellChat analysis

**Examples:**

Example 1 (unknown):
```unknown
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  gene_info_columnNew = NULL,
  trim.pathway = FALSE,
  merged = FALSE,
  species_target = NULL
)
```

Example 2 (R):
```R
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  gene_info_columnNew = NULL,
  trim.pathway = FALSE,
  merged = FALSE,
  species_target = NULL
)
```

Example 3 (unknown):
```unknown
gene_info_columnNew
```

Example 4 (unknown):
```unknown
trim.pathway
```

Example 5 (unknown):
```unknown
species_target
```

Example 6 (python):
```python
## Not run: 
# integrating new L-R pairs from other resources or utilizing a custom database `db.user`
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")
# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
# Add new columns (e.g., AntibodyName) into gene_info
db.new.human <- updateCellChatDB(db = CellChatDB.human$interaction, gene_info = CellChatDB.human$geneInfo, other_info=list(complex = CellChatDB.human$complex, cofactor = CellChatDB.human$cofactor),gene_info_columnNew = gene_info_columnNew)

# Users can now use this new database in CellChat analysis
cellchat@DB <- db.new

## End(Not run)
```

Example 7 (R):
```R
## Not run: 
# integrating new L-R pairs from other resources or utilizing a custom database `db.user`
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")
# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
# Add new columns (e.g., AntibodyName) into gene_info
db.new.human <- updateCellChatDB(db = CellChatDB.human$interaction, gene_info = CellChatDB.human$geneInfo, other_info=list(complex = CellChatDB.human$complex, cofactor = CellChatDB.human$cofactor),gene_info_columnNew = gene_info_columnNew)

# Users can now use this new database in CellChat analysis
cellchat@DB <- db.new

## End(Not run)
```

---

## Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database

**URL:** http://127.0.0.1:9160/notebooks_html/Update-CellChatDB.html

**Contents:**
- Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database
    - Suoqin Jin
    - 22 February, 2024
- Part I: update CellChatDB using the function updateCellChatDB
- Example 1: using L-R interactions from a simple dataframe
  - Load the required libraries
  - Step 1: Load the customized ligand-receptor pairs and the gene information
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Example 2: using L-R interactions from CellPhoneDB
  - Load the required libraries
  - Step 1: Load the database files
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Part II: update CellChatDB by manually modifying the required files
- Load the required libraries
- Step 1: Access the ligand-receptor interaction information in CellChatDB
- Step 2: Update the required files by adding users’ curated ligand-receptor pairs
- Step 3: Update CellChatDB
- Step 4: Re-build CellChat package (optional)

CellChat v2 provides the function updateCellChatDB to allow users to update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database. This function can be used as follows:

The minimum input of this function is a data frame with two columns named as ligand and receptor, and other inputs include classified pathway, complex, cofactor and gene information. Users can check the documentation of this function for more details of the required input data by typing help(updateCellChatDB) in RStudio.

Here we describe how to integrate other resources by taking another database CellTalkDB as an example. After downloading the CellTalkDB from https://github.com/ZJUFanLab/CellTalkDB, follow the four steps as follows.

The first input db is a data frame with as least two columns named as ligand and receptor. We highly suggest users to provide a column of pathway information named ‘pathway_name’ associated with each L-R pair. Other optional columns include ‘interaction_name’ and ‘interaction_name_2’. The default columns of CellChatDB can be checked via ‘colnames(CellChatDB.human$interaction)’.

Warning: If no pathway information of each L-R pair is provided, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

The second input gene_info is a data frame with at least one column named as ‘Symbol’. “When setting gene_info = NULL, the input ‘species_target’ should be provided: either ‘human’ or ‘mouse’.

The third input other_info is a list consisting of other information including a dataframe named as ‘complex’ and a dataframe named as ‘cofactor’. This additional information is not necessary. If other_info is provided, the ‘complex’ and ‘cofactor’ are dataframes with defined rownames.

Please check above for the basic requirement of the input files. In addition, users can check the detailed database information in CellChatDB.

The main ligand-receptor interaction information is stored in CellChatDB$interaction. Columns of this dataframe includes information of ligands, receptors and co-factors.

CellChatDB$geneInfo contains all gene information in mouse or other species and it should have a column named ‘Symbol’, which is not necessary to be changed when updating CellChatDB.

Optional information is stored in CellChatDB$complex and CellChatDB$cofactor, which include any ligand complex, receptor complex and cofactors. Users need to make sure that user-defined complex/cofactor names are the same in CellChatDB$interaction.

Warning: Becuase no pathway information of each L-R pair is provided in db.user here, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

Re-build CellChat package by updating the database as follows

Since cellphonedb v5, cellphonedb also introduces signalling directionality (ligand is partner A, receptor partner B) and classification of signaling pathways, which makes it easiler to make full use of CellChat’s versatile analysis by taking CellPhoneDB as an input. Here we describe how to integrate L-R interaction resources from CellPhoneDB. After downloading the cellphonedb v5 from https://github.com/ventolab/cellphonedb-data, run the following codes.

Re-build CellChat package by updating the database as follows

Here we outline the steps to update CellChatDB by manually adding user-defined ligand-receptor pairs. To do so, the format of the users’ lists must be compatible with the input files of CellChatDB.

Extract the database information in CellChatDB and then save them in a local computer, including four files: ‘geneInfo.csv’, ‘interaction_input_CellChat.csv’, ‘complex_input_CellChat.csv’, ‘and cofactor_input_CellChat.csv’. Users can do it by running the following codes in Rstudio:

Update the above four .csv files by adding users’ curated ligand-receptor pairs.

The main file is ‘interaction_input_CellChatDB.csv’. Users can first update the ligands, receptors and co-factors in the corresponding columns in ‘interaction_input_CellChatDB.csv’.

Users can then update “complex_input_CellChatDB.csv” and “cofactor_input_CellChatDB.csv” if any ligand complex, receptor complex and cofactors are updated. Users need to make sure that user-defined complex/cofactor names are the same in ‘interaction_input_CellChatDB.csv’ and “complex_input_CellChatDB.csv”, ‘interaction_input_CellChatDB.csv’ and ” cofactor_input_CellChatDB.csv”.

“geneInfo_input_CellChatDB.csv” contains all gene information in mouse and it should have a column named ‘Symbol’, which does not need to be changed when updating CellChatDB.

Update CellChatDB once updating the four .csv files. Users can do it by running the following codes in Rstudio:

Re-build CellChat package by updating the database as follows

**Examples:**

Example 1 (unknown):
```unknown
updateCellChatDB
```

Example 2 (unknown):
```unknown
updateCellChatDB
```

Example 3 (unknown):
```unknown
updateCellChatDB
```

Example 4 (unknown):
```unknown
updateCellChatDB
```

Example 5 (unknown):
```unknown
updateCellChatDB
```

Example 6 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 7 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 8 (unknown):
```unknown
help(updateCellChatDB)
```

Example 9 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 10 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 11 (unknown):
```unknown
computeCommunProb
```

Example 12 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 13 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 14 (unknown):
```unknown
CellChatDB$interaction
```

Example 15 (unknown):
```unknown
CellChatDB$geneInfo
```

Example 16 (unknown):
```unknown
CellChatDB$complex
```

Example 17 (unknown):
```unknown
CellChatDB$cofactor
```

Example 18 (unknown):
```unknown
CellChatDB$interaction
```

Example 19 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 20 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 21 (unknown):
```unknown
updateCellChatDB
```

Example 22 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 23 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 24 (unknown):
```unknown
computeCommunProb
```

Example 25 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 26 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 27 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 28 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 29 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 30 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 31 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 32 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 33 (unknown):
```unknown
updateCellChatDB
```

Example 34 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 35 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 36 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 37 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 38 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 39 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 40 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 41 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 42 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 43 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 44 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 45 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

---

## Ligand-receptor interactions in CellChat database for Zebrafish

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.zebrafish.html

**Contents:**
- Ligand-receptor interactions in CellChat database for Zebrafish
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.zebrafish
```

Example 2 (R):
```R
CellChatDB.zebrafish
```

---

## Subset CellChatDB databse by only including interactions of interest

**URL:** http://127.0.0.1:9160/man_html/subsetDB.html

**Contents:**
- Subset CellChatDB databse by only including interactions of interest
  - Description
  - Usage
  - Arguments

Subset CellChatDB databse by only including interactions of interest

a character vector, which is a subset of c("Secreted Signaling","ECM-Receptor","Cell-Cell Contact","Non-protein Signaling"); Setting search = NULL & non_protein = FALSE will return all signaling except for "Non-protein Signaling".

When 'key' is a vector, the 'search' should be a list with the size being 'length(key)', where each element is a character vector.

a character vector and each element should be one of the column names of the interaction_input from CellChatDB.

whether to use the non-protein signaling for CellChat analysis. By default, non_protein = FALSE because most of non-protein signaling are the special synaptic signaling interactions that can only be used when inferring neuron-neuron communication.

**Examples:**

Example 1 (unknown):
```unknown
subsetDB(CellChatDB, search = c(), key = "annotation", non_protein = FALSE)
```

Example 2 (R):
```R
subsetDB(CellChatDB, search = c(), key = "annotation", non_protein = FALSE)
```

Example 3 (unknown):
```unknown
non_protein
```

---

## Ligand-receptor interactions in CellChat database for mouse

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.mouse.html

**Contents:**
- Ligand-receptor interactions in CellChat database for mouse
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.mouse
```

Example 2 (R):
```R
CellChatDB.mouse
```

---

## Subset the ligand-receptor interactions for given specific signals in CellChatDB

**URL:** http://127.0.0.1:9160/man_html/searchPair.html

**Contents:**
- Subset the ligand-receptor interactions for given specific signals in CellChatDB
  - Description
  - Usage
  - Arguments

Subset the ligand-receptor interactions for given specific signals in CellChatDB

a dataframe containing ligand-receptor interactions

whether perform exact matching

whether only return ligand-receptor pairs without cofactors

**Examples:**

Example 1 (unknown):
```unknown
searchPair(
  signaling = c(),
  pairLR.use,
  key = c("pathway_name", "ligand"),
  matching.exact = FALSE,
  pair.only = TRUE
)
```

Example 2 (R):
```R
searchPair(
  signaling = c(),
  pairLR.use,
  key = c("pathway_name", "ligand"),
  matching.exact = FALSE,
  pair.only = TRUE
)
```

Example 3 (unknown):
```unknown
matching.exact
```

---

## Extract the genes involved in CellChatDB

**URL:** http://127.0.0.1:9160/man_html/extractGene.html

**Contents:**
- Extract the genes involved in CellChatDB
  - Description
  - Usage
  - Arguments

Extract the genes involved in CellChatDB

CellChatDB databse used in the analysis

**Examples:**

Example 1 (unknown):
```unknown
extractGene(CellChatDB)
```

Example 2 (R):
```R
extractGene(CellChatDB)
```

---

## Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database

**URL:** http://127.0.0.1:9160/tutorials_html/Update-CellChatDB.html

**Contents:**
- Update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database
    - Suoqin Jin
    - 22 February, 2024
- Part I: update CellChatDB using the function updateCellChatDB
- Example 1: using L-R interactions from a simple dataframe
  - Load the required libraries
  - Step 1: Load the customized ligand-receptor pairs and the gene information
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Example 2: using L-R interactions from CellPhoneDB
  - Load the required libraries
  - Step 1: Load the database files
  - Step 2: Formulate the input files to be compatible with CellChatDB
  - Step 3: Update CellChatDB by running the function updateCellChatDB
  - Step 4: Use the new database in CellChat analysis or re-build CellChat package
- Part II: update CellChatDB by manually modifying the required files
- Load the required libraries
- Step 1: Access the ligand-receptor interaction information in CellChatDB
- Step 2: Update the required files by adding users’ curated ligand-receptor pairs
- Step 3: Update CellChatDB
- Step 4: Re-build CellChat package (optional)

CellChat v2 provides the function updateCellChatDB to allow users to update CellChatDB by integrating new ligand-receptor pairs from other resources or utilizing a custom ligand-receptor interaction database. This function can be used as follows:

The minimum input of this function is a data frame with two columns named as ligand and receptor, and other inputs include classified pathway, complex, cofactor and gene information. Users can check the documentation of this function for more details of the required input data by typing help(updateCellChatDB) in RStudio.

Here we describe how to integrate other resources by taking another database CellTalkDB as an example. After downloading the CellTalkDB from https://github.com/ZJUFanLab/CellTalkDB, follow the four steps as follows.

The first input db is a data frame with as least two columns named as ligand and receptor. We highly suggest users to provide a column of pathway information named ‘pathway_name’ associated with each L-R pair. Other optional columns include ‘interaction_name’ and ‘interaction_name_2’. The default columns of CellChatDB can be checked via ‘colnames(CellChatDB.human$interaction)’.

Warning: If no pathway information of each L-R pair is provided, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

The second input gene_info is a data frame with at least one column named as ‘Symbol’. “When setting gene_info = NULL, the input ‘species_target’ should be provided: either ‘human’ or ‘mouse’.

The third input other_info is a list consisting of other information including a dataframe named as ‘complex’ and a dataframe named as ‘cofactor’. This additional information is not necessary. If other_info is provided, the ‘complex’ and ‘cofactor’ are dataframes with defined rownames.

Please check above for the basic requirement of the input files. In addition, users can check the detailed database information in CellChatDB.

The main ligand-receptor interaction information is stored in CellChatDB$interaction. Columns of this dataframe includes information of ligands, receptors and co-factors.

CellChatDB$geneInfo contains all gene information in mouse or other species and it should have a column named ‘Symbol’, which is not necessary to be changed when updating CellChatDB.

Optional information is stored in CellChatDB$complex and CellChatDB$cofactor, which include any ligand complex, receptor complex and cofactors. Users need to make sure that user-defined complex/cofactor names are the same in CellChatDB$interaction.

Warning: Becuase no pathway information of each L-R pair is provided in db.user here, all pathway-level analysis from CellChat cannot be used, such as computeCommunProb!

Re-build CellChat package by updating the database as follows

Since cellphonedb v5, cellphonedb also introduces signalling directionality (ligand is partner A, receptor partner B) and classification of signaling pathways, which makes it easiler to make full use of CellChat’s versatile analysis by taking CellPhoneDB as an input. Here we describe how to integrate L-R interaction resources from CellPhoneDB. After downloading the cellphonedb v5 from https://github.com/ventolab/cellphonedb-data, run the following codes.

Re-build CellChat package by updating the database as follows

Here we outline the steps to update CellChatDB by manually adding user-defined ligand-receptor pairs. To do so, the format of the users’ lists must be compatible with the input files of CellChatDB.

Extract the database information in CellChatDB and then save them in a local computer, including four files: ‘geneInfo.csv’, ‘interaction_input_CellChat.csv’, ‘complex_input_CellChat.csv’, ‘and cofactor_input_CellChat.csv’. Users can do it by running the following codes in Rstudio:

Update the above four .csv files by adding users’ curated ligand-receptor pairs.

The main file is ‘interaction_input_CellChatDB.csv’. Users can first update the ligands, receptors and co-factors in the corresponding columns in ‘interaction_input_CellChatDB.csv’.

Users can then update “complex_input_CellChatDB.csv” and “cofactor_input_CellChatDB.csv” if any ligand complex, receptor complex and cofactors are updated. Users need to make sure that user-defined complex/cofactor names are the same in ‘interaction_input_CellChatDB.csv’ and “complex_input_CellChatDB.csv”, ‘interaction_input_CellChatDB.csv’ and ” cofactor_input_CellChatDB.csv”.

“geneInfo_input_CellChatDB.csv” contains all gene information in mouse and it should have a column named ‘Symbol’, which does not need to be changed when updating CellChatDB.

Update CellChatDB once updating the four .csv files. Users can do it by running the following codes in Rstudio:

Re-build CellChat package by updating the database as follows

**Examples:**

Example 1 (unknown):
```unknown
updateCellChatDB
```

Example 2 (unknown):
```unknown
updateCellChatDB
```

Example 3 (unknown):
```unknown
updateCellChatDB
```

Example 4 (unknown):
```unknown
updateCellChatDB
```

Example 5 (unknown):
```unknown
updateCellChatDB
```

Example 6 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 7 (r):
```r
updateCellChatDB(
  db,
  gene_info = NULL,
  other_info = NULL,
  merged = FALSE,
  species_target = NULL
)
```

Example 8 (unknown):
```unknown
help(updateCellChatDB)
```

Example 9 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 10 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 11 (unknown):
```unknown
computeCommunProb
```

Example 12 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 13 (r):
```r
# Load the dataframe consisting of customized ligand-receptor pairs
db.user <- readRDS("./CellTalkDB-master/database/human_lr_pair.rds")
# Load the dataframe consisting of gene information (optional)
gene_info <- readRDS("./CellTalkDB-master/data/human_gene_info.rds")
```

Example 14 (unknown):
```unknown
CellChatDB$interaction
```

Example 15 (unknown):
```unknown
CellChatDB$geneInfo
```

Example 16 (unknown):
```unknown
CellChatDB$complex
```

Example 17 (unknown):
```unknown
CellChatDB$cofactor
```

Example 18 (unknown):
```unknown
CellChatDB$interaction
```

Example 19 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 20 (r):
```r
# Modify the colnames because of incompatible with `colnames(CellChatDB.human$interaction)`
colnames(db.user) <- plyr::mapvalues(colnames(db.user), from = c("ligand_gene_symbol","receptor_gene_symbol","lr_pair"), to = c("ligand","receptor","interaction_name"), warn_missing = TRUE)
```

Example 21 (unknown):
```unknown
updateCellChatDB
```

Example 22 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 23 (r):
```r
# Create a new database by typing one of the following commands
# Use user-provided gene information
db.new <- updateCellChatDB(db = db.user, gene_info = gene_info)
# Use built-in gene information of CellChatDB
db.new <- updateCellChatDB(db = db.user, gene_info = NULL, species_target = "human")

# Alternatively, users can integrate the customized L-R pairs into the built-in CellChatDB 
db.new <- updateCellChatDB(db = db.user, merged = TRUE, species_target = "human")
```

Example 24 (unknown):
```unknown
computeCommunProb
```

Example 25 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 26 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 27 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 28 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 29 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 30 (r):
```r
## load the database files
interaction_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/interaction_input.csv')
complex_input <- read.csv(file = './otherDB/cellphonedb-data-master/data/complex_input.csv', row.names = 1)
geneInfo <- read.csv(file = './otherDB/cellphonedb-data-master/data/gene_input.csv')
geneInfo$Symbol <- geneInfo$hgnc_symbol
geneInfo <- select(geneInfo, -c("ensembl"))
geneInfo <- unique(geneInfo)
```

Example 31 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 32 (r):
```r
## prepare interaction_input file
# get the ligand information
idx_partnerA <- match(interaction_input$partner_a, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerA)
interaction_input$ligand <- interaction_input$partner_a
interaction_input$ligand[idx.use] <- geneInfo$hgnc_symbol[idx_partnerA[idx.use]]
# get the receptor information
idx_partnerB <- match(interaction_input$partner_b, geneInfo$uniprot)
idx.use <- !is.na(idx_partnerB)
interaction_input$receptor <- interaction_input$partner_b
interaction_input$receptor[idx.use] <- geneInfo$hgnc_symbol[idx_partnerB[idx.use]]
# get other information
interaction_input$interaction_name <- interaction_input$interactors
interaction_input$interaction_name_2 <- interaction_input$interaction_name
interaction_input$pathway_name <- interaction_input$classification
interaction_input$pathway_name <- gsub(".*by ", "", interaction_input$pathway_name)
interaction_input$annotation <- interaction_input$directionality
interaction_input <- select(interaction_input, -c("partner_a","partner_b","protein_name_a","protein_name_b","interactors","classification","directionality"))

## prepare complex_input file
complexsubunits <- dplyr::select(complex_input, starts_with("uniprot"))
for (i in 1:ncol(complexsubunits)) {
  idx_complex <- match(complex_input[,paste0("uniprot_",i)], geneInfo$uniprot)
  idx.use <- !is.na(idx_complex)
  complex_input[idx.use,paste0("uniprot_",i)] <- geneInfo$hgnc_symbol[idx_complex[idx.use]]
}
colnames(complex_input)[1:ncol(complexsubunits)] <- paste0("subunit_",seq_len(ncol(complexsubunits)))
complex_input <- dplyr::select(complex_input, starts_with("subunit"))

## prepare other information 
other_info <- list(complex = complex_input)
```

Example 33 (unknown):
```unknown
updateCellChatDB
```

Example 34 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 35 (r):
```r
db.new <- updateCellChatDB(db = interaction_input, gene_info = geneInfo, other_info = other_info, trim.pathway = T)
```

Example 36 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 37 (r):
```r
# Users can now use this new database in CellChat analysis 
cellchat@DB <- db.new

# Users can save the new database for future use
save(db.new, file = "CellChatDB.human_user.rda")

# Users can also re-build CellChatDB in CellChat package
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.human <- CellChatDB
usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 38 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 39 (r):
```r
library(CellChat)
options(stringsAsFactors = FALSE)
```

Example 40 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 41 (r):
```r
CellChatDB <- CellChatDB.mouse # set CellChatDB <- CellChatDB.human if working on the human dataset
interaction_input <- CellChatDB$interaction
complex_input <- CellChatDB$complex
cofactor_input <- CellChatDB$cofactor
geneInfo <- CellChatDB$geneInfo
write.csv(interaction_input, file = "interaction_input_CellChatDB.csv")
write.csv(complex_input, file = "complex_input_CellChatDB.csv")
write.csv(cofactor_input, file = "cofactor_input_CellChatDB.csv")
write.csv(geneInfo, file = "geneInfo_input_CellChatDB.csv")
```

Example 42 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 43 (r):
```r
options(stringsAsFactors = FALSE)
interaction_input <- read.csv(file = 'interaction_input_CellChatDB.csv', row.names = 1)
complex_input <- read.csv(file = 'complex_input_CellChatDB.csv', row.names = 1)
cofactor_input <- read.csv(file = 'cofactor_input_CellChatDB.csv', row.names = 1)
geneInfo <- read.csv(file = ' geneInfo_input_CellChatDB.csv', row.names = 1)
CellChatDB <- list()
CellChatDB$interaction <- interaction_input
CellChatDB$complex <- complex_input
CellChatDB$cofactor <- cofactor_input
CellChatDB$geneInfo <- geneInfo
```

Example 44 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

Example 45 (r):
```r
setwd("/Users/$USERS/Downloads/CellChat-master") # This is the folder of CellChat package downloaded from Github
CellChatDB.mouse <- CellChatDB
usethis::use_data(CellChatDB.mouse, overwrite = TRUE)

# If working on a human dataset, do following:
# CellChatDB.human <- CellChatDB
# usethis::use_data(CellChatDB.human, overwrite = TRUE)
```

---

## Ligand-receptor interactions in CellChat database for human

**URL:** http://127.0.0.1:9160/man_html/CellChatDB.human.html

**Contents:**
- Ligand-receptor interactions in CellChat database for human
  - Description
  - Usage
  - Format
  - Source

The ligand-receptor interaction database curated in CellChat tool

A list includes the ligand-receptor interactions

https://github.com/sqjin/CellChat/

**Examples:**

Example 1 (unknown):
```unknown
CellChatDB.human
```

Example 2 (R):
```R
CellChatDB.human
```

---
