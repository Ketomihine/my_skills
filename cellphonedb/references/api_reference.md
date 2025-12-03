# Cellphonedb - Api Reference

**Pages:** 9

---

## Data Preparation Functions

**URL:** https://cellphonedb.readthedocs.io/en/latest/cellphonedb.data.prep.html

**Contents:**
- Data Preparation Functions
- Load User Files
- Validate meta DataFrame
- Validate counts DataFrame
- Subsample the counts data

Re-formats meta_raw if need be to ensure correct columns and indexes are present

meta_raw (pd.DataFrame) – A DataFrame containing a mapping between cells and cell types.

meta DataFrame containing columns and indexes as expected by the analysis methods

Ensure that counts values are of type float32, and that all cells in meta exist in counts

counts (pd.DataFrame) – Counts data

meta (pd.DataFrame) – Meta data (a mapping between cells and cell types)

counts DataFrame in which counts values are of type float32 and all cells in meta are present

---

## Source code for cellphonedb.src.core.preprocessors.counts_preprocessors

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/src/core/preprocessors/counts_preprocessors.html

**Contents:**
- Source code for cellphonedb.src.core.preprocessors.counts_preprocessors

**Examples:**

Example 1 (python):
```python
import pandas as pd
import numpy as np
from cellphonedb.src.core.exceptions.ParseCountsException import ParseCountsException


[docs]def counts_preprocessor(counts: pd.DataFrame, meta: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure that counts values are of type float32, and that all cells in meta exist in counts

    Parameters
    ----------
    counts: pd.DataFrame
        Counts data
    meta: pd.DataFrame
        Meta data (a mapping between cells and cell types)

    Returns
    -------
    pd.DataFrame
        counts DataFrame in which counts values are of type float32 and all cells in meta are present

    """
    if not len(counts.columns):
        raise ParseCountsException('Counts values are not decimal values', 'Incorrect file format')
    try:
        if np.any(counts.dtypes.values != np.dtype('float32')):
            counts = counts.astype(np.float32)  # type: pd.DataFrame
    except Exception:
        raise ParseCountsException

    meta.index = meta.index.astype(str)

    if np.any(~meta.index.isin(counts.columns)):
        raise ParseCountsException("Some cells in meta did not exist in counts",
                                   "Maybe incorrect file format")

    if np.any(~counts.columns.isin(meta.index)):
        counts = counts.loc[:, counts.columns.isin(meta.index)]
    return counts
```

---

## Source code for cellphonedb.utils.db_utils

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/utils/db_utils.html

**Contents:**
- Source code for cellphonedb.utils.db_utils

**Examples:**

Example 1 (python):
```python
from typing import Tuple
import pandas as pd
import numpy as np
import os
import io
import re
import time
import zipfile
import itertools
import pathlib
from cellphonedb.utils.file_utils import dbg
from cellphonedb.utils import file_utils, unique_id_generator
import urllib.request
import urllib.error
import urllib.parse
from zipfile import ZipFile
from cellphonedb.src.core.exceptions.DatabaseCreationException import DatabaseCreationException

MULTIDATA_TABLE_BOOLEAN_COLS = ['receptor', 'other', 'secreted_highlight',
                                'transmembrane', 'secreted', 'peripheral', 'integrin', 'is_complex']

PROTEIN_INFO_FIELDS_FOR_WEB = ['transmembrane', 'secreted', 'secreted_desc', 'receptor', 'integrin', 'other_desc']
COMPLEX_INFO_FIELDS_FOR_WEB = ['transmembrane', 'peripheral', 'secreted', 'secreted_desc', 'receptor', 'integrin',
                               'other_desc']
COMPLEX_CROSSREFERENCE_FIELDS_FOR_WEB = ['reactome_reaction', 'reactome_complex', 'complexPortal_complex',
                                         'rhea_reaction']

INPUT_FILE_NAMES = ['complex_input', 'gene_input', 'interaction_input', 'protein_input', 'transcription_factor_input']
# This is used to indicate CellPhoneDB released data (as opposed to user-added data
# when they create their own CellPhoneDB file)
CORE_CELLPHONEDB_DATA = "CellPhoneDBcore"


def get_protein_and_complex_data_for_web(cpdb_file_path) -> Tuple[dict, dict, dict, dict]:
    # Extract csv files from db_files_path/cellphonedb.zip into dbTableDFs
    dbTableDFs = extract_dataframes_from_db(cpdb_file_path)
    mtTable = dbTableDFs['multidata_table'].copy()
    cpxTable = dbTableDFs['complex_table']
    proteinTable = dbTableDFs['protein_table']

    for col in set(PROTEIN_INFO_FIELDS_FOR_WEB + COMPLEX_INFO_FIELDS_FOR_WEB):
        mtTable = mtTable.astype({col: 'str'})
        mtTable.loc[mtTable[col] == "True", col] = col.capitalize()
        mtTable.loc[mtTable[col] == "False", col] = np.nan
        if col in ['other_desc']:
            # Sanitize values for displaying to the user
            mtTable[col] = mtTable[col].str.replace("_", " ").str.capitalize()

    mtp = mtTable[~mtTable['is_complex']]
    aux = pd.merge(mtp, proteinTable, left_on='id_multidata', right_on='protein_multidata_id')
    proteinAcc2Name = dict(zip(aux['name'], aux['protein_name']))

    mtc = mtTable[mtTable['is_complex']]

    aux = dict(zip(mtp['name'], mtp[PROTEIN_INFO_FIELDS_FOR_WEB].values))
    protein2Info = {k: [x for x in aux[k] if str(x) != 'nan'] for k in aux}
    aux = dict(zip(mtc['name'], mtc[COMPLEX_INFO_FIELDS_FOR_WEB].values))
    complex2Info = {k: [x for x in aux[k] if str(x) != 'nan'] for k in aux}

    aux = pd.merge(mtc, cpxTable, left_on='id_multidata', right_on='complex_multidata_id')
    complex_cols = list(aux.columns.values.tolist())
    resource2Complex2Acc = {}
    for col in COMPLEX_CROSSREFERENCE_FIELDS_FOR_WEB:
        if col in complex_cols:
            # The above test is in case the user created their own CellphoneDB database and had chosen to remove
            # COMPLEX_CROSSREFERENCE_FIELDS_FOR_WEB fields from complex_input.csv
            aux1 = aux.loc[pd.notna(aux[col])]
            resource2Complex2Acc[col.replace("_", " ").capitalize()] = dict(zip(aux1['name'], aux1[col]))

    return protein2Info, complex2Info, resource2Complex2Acc, proteinAcc2Name


[docs]def get_interactions_genes_complex(cpdb_file_path) -> \
        Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, dict, dict]:
    """
    Returns a tuple of four DataFrames containing data from <cpdb_dir>/cellphonedb.zip.

    Parameters
    ----------
    cpdb_file_path: str
        CellphoneDB database file path

    Returns
    -------
    Tuple
        - interactions: pd.DataFrame
        - genes: pd.DataFrame
        - complex_composition: pd.DataFrame
        - complex_expanded: pd.DataFrame
        - gene_synonym2gene_name: dict
        - receptor2tfs: dict
    """
    # Extract csv files from db_files_path/cellphonedb.zip into dbTableDFs
    dbTableDFs = extract_dataframes_from_db(cpdb_file_path)
    # Convert dbTableDFs into interactions, genes, complex_composition, complex_expanded data frames
    # and gene_synonym2gene_name dict
    gene_synonym2gene_name = {}
    # Cater for DB version-dependent input files
    if 'gene_synonym_to_gene_name' in dbTableDFs:
        gs2gn = dbTableDFs['gene_synonym_to_gene_name']
        gene_synonym2gene_name = dict(zip(gs2gn['Gene Synonym'], gs2gn['Gene Name']))

    mtTable = dbTableDFs['multidata_table']
    dbg(mtTable.dtypes)
    # Convert all MULTIDATA_TABLE_BOOLEAN_COLS from Integer (0/1) to Boolean
    for col in MULTIDATA_TABLE_BOOLEAN_COLS:
        mtTable[col] = mtTable[col].astype(bool)
    # Read genes 'table' - c.f. old CellphoneDB: GeneRepository.get_all_expanded()
    # Drop 'protein_name' column from dbTableDFs['gene_table'] as dbTableDFs['protein_table'] already has it
    if 'protein_name' in dbTableDFs['gene_table'].columns:
        dbTableDFs['gene_table'] = dbTableDFs['gene_table'].drop('protein_name', axis=1)
    # First filter out entries where gene_name = X with no hgnc_symbol, e.g. in the case of IGF2, filter out ENSG00000284779
    dbTableDFs['gene_table'] = dbTableDFs['gene_table'][~dbTableDFs['gene_table']['hgnc_symbol'].isnull()]
    # Now merge gene_table with protein_table and multidata_table
    genes = pd.merge(dbTableDFs['gene_table'], dbTableDFs['protein_table'], left_on='protein_id', right_on='id_protein')
    genes = pd.merge(genes, mtTable, left_on='protein_multidata_id', right_on='id_multidata')
    dbg("genes columns: ", genes.columns)
    # Read complex compositions
    complex_composition = dbTableDFs['complex_composition_table']
    # Read 'interactions' - c.f. old CellphoneDB: InteractionRepository.get_all_expanded()
    suffixes = ('_1', '_2')
    includeGene = False
    if includeGene:
        multidata_simple = genes.copy()
    else:
        multidata_simple = pd.merge(dbTableDFs['protein_table'], mtTable,
                                    left_on='protein_multidata_id', right_on='id_multidata')
    multidata_complex = pd.merge(mtTable, dbTableDFs['complex_table'],
                                 left_on='id_multidata', right_on='complex_multidata_id')
    if multidata_complex.empty:
        multidata_expanded = multidata_simple
    else:
        multidata_expanded = pd.concat([multidata_simple, multidata_complex], ignore_index=True, sort=True)
    # C.f. old CellphoneDB: InteractionRepository.get_all_expanded()
    multidata_expanded = multidata_expanded.astype({'id_multidata': 'int64'})
    dbg(multidata_expanded.columns)
    interactions = pd.merge(dbTableDFs['interaction_table'], multidata_expanded, how='left',
                            left_on=['multidata_1_id'], right_on=['id_multidata'])
    interactions = pd.merge(interactions, multidata_expanded, how='left',
                            left_on=['multidata_2_id'], right_on=['id_multidata'], suffixes=suffixes)
    dbg("interactions columns: ", interactions.columns)
    # Generate complex_expanded - c.f. ComplexRepository.get_all_expanded()
    complex_expanded = pd.merge(dbTableDFs['complex_table'], mtTable,
                                left_on='complex_multidata_id', right_on='id_multidata')
    # dbg(complexes_expanded.columns)
    # index interactions and complex data frames
    # C.f. old CellphoneDB: method_launcher.get_interactions_genes_complex()
    interactions.set_index('id_interaction', drop=True, inplace=True)
    complex_composition.set_index('id_complex_composition', inplace=True, drop=True)

    # Cater for DB version-dependent input files
    receptor2tfs = {}
    if 'receptor_to_transcription_factor' in dbTableDFs:
        receptor_to_tf_df = dbTableDFs['receptor_to_transcription_factor'][['Receptor', 'TF']]
        for receptor, tf in receptor_to_tf_df.values:
            receptor2tfs.update({receptor: receptor2tfs.get(receptor, []) + [tf]})

    return interactions, genes, complex_composition, complex_expanded, gene_synonym2gene_name, receptor2tfs


def extract_dataframes_from_db(cpdb_file_path):
    dfs = {}
    start = time.time()
    for tuple in unzip(cpdb_file_path):
        file_name = tuple[0]
        file_handle = tuple[1]
        dbg("Retrieving from zip file: " + file_name)
        dfs[file_name.replace('.csv', '')] = pd.read_csv(file_handle)
    duration = time.time() - start
    dbg("Loaded DB into memory in " + str(round(duration, 2)) + "s")
    return dfs


def unzip(zip_file_path):
    """
    Download a ZIP file and extract its contents in memory
    yields (filename, file-like object) pairs
    """
    with open(zip_file_path, 'br') as file:
        # Note - eval unescapes the double-quotes
        content = file.read()
        dbg(type(content))
        with zipfile.ZipFile(io.BytesIO(content)) as thezip:
            for zipinfo in thezip.infolist():
                with thezip.open(zipinfo) as thefile:
                    yield zipinfo.filename, thefile


[docs]def get_db_path(user_dir_root, db_version):
    """
    Retrieves the path to the local database file corresponding to db_version

    Parameters
    ----------
    user_dir_root: str
        The directory in which user stores CellphoneDB files
    db_version: str
        CellphoneDB version (and the name of the subdirectory containing the
        curated input files from https://github.com/ventolab/cellphonedb-data)

    Returns
    -------
    str
        The path to the local database file corresponding to db_version
    """
    return os.path.join(user_dir_root, "releases", db_version)


# Cater for DB version-dependent column names
def get_column_names_for_db_version(complex_db_df, interactions_df, protein_df) -> tuple:
    protein_column_names = ['uniprot_1', 'uniprot_2', 'uniprot_3', 'uniprot_4']
    interaction_column_names1 = []
    interaction_column_names2 = []
    complex_columns = []
    version = []

    if 'directionality' in interactions_df.columns:
        interaction_column_names1 = ['directionality', 'classification']
        interaction_column_names2 = ['is_ppi', 'curator']
    if 'uniprot_5' in complex_db_df.columns:
        protein_column_names += ['uniprot_5']
        complex_columns = COMPLEX_CROSSREFERENCE_FIELDS_FOR_WEB
    if 'version' in protein_df.columns:
        version = ['version']
    return (protein_column_names, interaction_column_names1, interaction_column_names2, version, complex_columns)


def collect_protein_data(data_dfs: dict) -> pd.DataFrame:
    # Collect protein data
    protein_db_df = data_dfs['protein_input'][['protein_name', 'tags', 'tags_reason', 'tags_description', 'uniprot']]
    num_proteins = protein_db_df.shape[0]
    multidata_id_list_so_far = list(range(num_proteins))
    protein_db_df.insert(0, 'id_protein', multidata_id_list_so_far, False)
    protein_db_df.insert(len(protein_db_df.columns), 'protein_multidata_id', protein_db_df['id_protein'].tolist(), True)
    # dbg(protein_db_df.info)
    return protein_db_df, multidata_id_list_so_far


def collect_gene_data(data_dfs: dict, protein_db_df: pd.DataFrame) -> pd.DataFrame:
    gene_db_df = data_dfs['gene_input'][['ensembl', 'gene_name', 'hgnc_symbol', 'uniprot']]
    num_genes = gene_db_df.shape[0]
    gene_db_df.insert(0, 'id_gene', list(range(num_genes)), False)
    # Assign values from protein_db_df['protein_multidata_id'] into gene_db_df['protein_id']
    # via join between 'uniprot' and 'protein_name'
    gene_db_df = pd.merge(gene_db_df, protein_db_df[['protein_name', 'protein_multidata_id', 'uniprot']], on='uniprot')
    gene_db_df = gene_db_df.drop('uniprot', axis=1)
    protein_db_df = protein_db_df.drop('uniprot', axis=1)
    gene_db_df.rename(columns={'protein_multidata_id': 'protein_id'}, inplace=True)
    # print(gene_db_df.info)
    return gene_db_df


def collect_receptor_to_tf_mapping(data_dfs: dict) -> pd.DataFrame:
    receptor_to_tf_df = None
    # Cater for DB version-dependent input files
    if data_dfs['transcription_factor_input'] is not None:
        receptor_to_tf_df = data_dfs['transcription_factor_input'][['receptor_id', 'TF_symbol']].copy()
        receptor_to_tf_df.columns = ['Receptor', 'TF']
        # Strip any leading or trailing spaces
        receptor_to_tf_df.replace(r'\s*(.*?)\s*', r'\1', regex=True, inplace=True)
    return receptor_to_tf_df


def collect_gene_synonym_to_gene_name_mapping(data_dfs: dict, gene_db_df: pd.DataFrame) -> pd.DataFrame:
    gene_synonym_to_gene_name_db_df = None
    # Cater for DB version-dependent input files
    if data_dfs['gene_synonyms_input'] is not None:
        gene_synonym_to_gene_name = {}
        for gene_names in data_dfs['gene_synonyms_input']\
                .filter(regex=("Gene Names.*")).dropna().agg(' '.join, axis=1).tolist():
            gene_names_arr = re.split(';\\s*|\\s+', gene_names)
            for gene_name in gene_db_df[gene_db_df['gene_name'].isin(gene_names_arr)]['gene_name'].tolist():
                for gene_synonym in gene_names_arr:
                    if gene_synonym != gene_name:
                        gene_synonym_to_gene_name[gene_synonym] = gene_name
        gene_synonym_to_gene_name_db_df = pd.DataFrame(gene_synonym_to_gene_name.items(),
                                                       columns=['Gene Synonym', 'Gene Name'])
    return gene_synonym_to_gene_name_db_df


[docs]def create_db(target_dir) -> None:
    """
    Creates CellphoneDB databases file (cellphonedb.zip) in <target_dir> directory.
    The assumption is that <target_dir> contains the four *_input.csv files required to
    create the database file.
    This simple zip file contains a number of CSV files that CellphoneDB package reads into memory
    and uses to drive its analysis of user data.

    Parameters
    ----------
    target_dir: str
        The directory in which to place the database file (and which contains the four *_input.csv files required to
    create the database file

    Returns
    -------

    """
    gene_input = os.path.join(target_dir, "gene_input.csv")
    protein_input = os.path.join(target_dir, "protein_input.csv")
    complex_input = os.path.join(target_dir, "complex_input.csv")
    interaction_input = os.path.join(target_dir, "interaction_input.csv")
    transcription_factor_input = os.path.join(target_dir, "transcription_factor_input.csv")
    gene_synonyms_input = os.path.join(target_dir, "sources/uniprot_synonyms.tsv")

    pathlib.Path(target_dir).mkdir(parents=True, exist_ok=True)
    data_dfs = get_dfs(gene_input=gene_input, protein_input=protein_input, complex_input=complex_input,
                       interaction_input=interaction_input, transcription_factor_input=transcription_factor_input,
                       gene_synonyms_input=gene_synonyms_input)

    (protein_column_names, interaction_column_names1, interaction_column_names2, version, complex_columns) = \
        get_column_names_for_db_version(
            data_dfs['complex_input'], data_dfs['interaction_input'], data_dfs['protein_input'])

    # Perform sanity tests on *_input files and report any issues to the user as warnings
    run_sanity_tests(data_dfs, protein_column_names, version)

    # Collect protein data
    protein_db_df, multidata_id_list_so_far = collect_protein_data(data_dfs)

    # Collect gene data
    gene_db_df = collect_gene_data(data_dfs, protein_db_df)

    # Collect mapping: (receptor) gene name -> TF gene name (in transcription_factor_input.tsv)
    receptor_to_tf_df = collect_receptor_to_tf_mapping(data_dfs)

    # Collect mapping: gene synonym (not in gene_input.csv) -> gene name (in gene_input.csv)
    gene_synonym_to_gene_name_db_df = collect_gene_synonym_to_gene_name_mapping(data_dfs, gene_db_df)

    # Collect complex data
    cols = protein_column_names + ['pdb_structure', 'pdb_id', 'stoichiometry', 'comments_complex'] + complex_columns
    complex_db_df = data_dfs['complex_input'][cols]

    # Note that uniprot_* cols will be dropped after complex_composition_df has been constructed
    num_complexes = complex_db_df.shape[0]
    complex_db_df.insert(0, 'id_complex', list(range(num_complexes)), False)
    next_md_id = multidata_id_list_so_far[-1] + 1
    complex_multidata_ids = list(range(next_md_id, next_md_id + num_complexes))
    complex_db_df.insert(1, 'complex_multidata_id', complex_multidata_ids, False)
    multidata_id_list_so_far.extend(complex_multidata_ids)
    # dbg(multidata_id_list_so_far[-1])
    # dbg(complex_db_df.info)

    # Collect multidata
    # Insert proteins into multidata
    multidata_db_df = \
        data_dfs['protein_input'][['uniprot', 'receptor', 'receptor_desc', 'other', 'other_desc', 'secreted_highlight',
                                  'secreted_desc', 'transmembrane', 'secreted', 'peripheral', 'integrin']].copy()
    multidata_db_df.rename(columns={'uniprot': 'name'}, inplace=True)
    multidata_ids = pd.merge(
        data_dfs['protein_input'][['protein_name']],
        protein_db_df[['protein_name', 'protein_multidata_id']], on='protein_name')['protein_multidata_id'].tolist()
    multidata_db_df.insert(0, 'id_multidata', multidata_ids, False)
    multidata_db_df.insert(len(multidata_db_df.columns), 'is_complex',
                           list(itertools.repeat(False, multidata_db_df.shape[0])), True)
    dbg(multidata_db_df.shape, multidata_db_df.index, multidata_db_df.columns)
    # Insert complexes into multidata
    cols = ['complex_name', 'receptor', 'receptor_desc', 'other', 'other_desc', 'secreted_highlight', 'secreted_desc',
            'transmembrane', 'secreted', 'peripheral', 'integrin']
    complex_aux_df = data_dfs['complex_input'][cols].copy()
    complex_aux_df.rename(columns={'complex_name': 'name'}, inplace=True)
    complex_aux_df.insert(0, 'id_multidata', complex_multidata_ids, False)
    complex_aux_df.insert(len(complex_aux_df.columns), 'is_complex',
                          list(itertools.repeat(True, complex_aux_df.shape[0])), True)
    dbg(complex_aux_df.shape, complex_aux_df.index, complex_aux_df.columns)
    # Append complex_aux_df to multidata_db_df
    multidata_db_df = pd.concat([multidata_db_df, complex_aux_df], ignore_index=True, verify_integrity=True)
    dbg(multidata_db_df.shape, multidata_db_df.index, multidata_db_df.columns)

    # First collect total_protein counts for each complex in complex_db_df
    total_protein_cnt_list = np.apply_along_axis(
        lambda s: sum(isinstance(x, str) for x in s), 1, complex_db_df[protein_column_names].values).tolist()
    complex_db_df.insert(len(complex_db_df.columns), 'total_protein', total_protein_cnt_list, True)
    dbg(complex_db_df.info)
    # Next collect all complex_composition data into cc_list
    cc_list = []
    pos = len(protein_column_names)
    for r in complex_db_df[protein_column_names + ['complex_multidata_id', 'total_protein']].values.tolist():
        for acc in filter(lambda x: isinstance(x, str), r):
            protein_multidata_id = \
                multidata_db_df.loc[(~multidata_db_df['is_complex']) &
                                    (multidata_db_df['name'] == acc), ['id_multidata']].iat[0, 0]
            complex_multidata_id = r[pos]
            total_protein = r[pos+1]
            cc_list.append([complex_multidata_id, protein_multidata_id, total_protein])

    complex_composition_df = pd.DataFrame(cc_list, columns=['complex_multidata_id', 'protein_multidata_id', 'total_protein'])
    complex_composition_df.insert(0, 'id_complex_composition', list(range(len(cc_list))), False)
    dbg(complex_composition_df.shape, complex_composition_df.index, complex_composition_df.columns,
        complex_composition_df.info)
    # Next drop the auxiliary columns from complex_db_df: protein_column_names and 'total_protein'
    for col in protein_column_names + ['total_protein']:
        complex_db_df = complex_db_df.drop(col, axis=1)

    # Collect interaction data
    interactions_aux_df = pd.merge(data_dfs['interaction_input'], multidata_db_df,
                                   left_on=['partner_a'], right_on=['name'])
    interactions_aux_df = pd.merge(interactions_aux_df, multidata_db_df,
                                   left_on=['partner_b'], right_on=['name'], suffixes=['_x', '_y'])
    dbg(interactions_aux_df.shape)
    # Remove interactions non-CPDB interactors
    interactions_aux_df = interactions_aux_df[
        interactions_aux_df.apply(
            lambda interaction: file_utils.is_cellphonedb_interactor(interaction, ('_x', '_y')), axis=1)]
    interactions_aux_df['id_cp_interaction'] = interactions_aux_df.apply(
        lambda interaction: unique_id_generator.interaction(interaction, ('_x', '_y')), axis=1)
    dbg(interactions_aux_df.info)
    dbg(interactions_aux_df.columns)
    interactions_df = interactions_aux_df[['id_cp_interaction', 'id_multidata_x', 'id_multidata_y',
                                          'source', 'annotation_strategy'] +
                                          interaction_column_names2 + interaction_column_names1].copy()
    interactions_df.rename(columns={'id_multidata_x': 'multidata_1_id', 'id_multidata_y': 'multidata_2_id'}, inplace=True)
    interactions_df.insert(0, 'id_interaction', list(range(interactions_df.shape[0])), False)
    dbg(interactions_df.shape, interactions_df.index, interactions_df.columns)

    # Save all DFs as csv files inside a DB zip file
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "a",
                         zipfile.ZIP_DEFLATED, False) as zip_file:
        zip_file.writestr('protein_table.csv', protein_db_df.to_csv(index=False, sep=',').encode('utf-8'))
        zip_file.writestr('gene_table.csv', gene_db_df.to_csv(index=False, sep=',').encode('utf-8'))
        zip_file.writestr('complex_table.csv', complex_db_df.to_csv(index=False, sep=',').encode('utf-8'))
        zip_file.writestr('complex_composition_table.csv', complex_composition_df.to_csv(index=False, sep=',').encode('utf-8'))
        zip_file.writestr('multidata_table.csv', multidata_db_df.to_csv(index=False, sep=',').encode('utf-8'))
        zip_file.writestr('interaction_table.csv', interactions_df.to_csv(index=False, sep=',').encode('utf-8'))
        if gene_synonym_to_gene_name_db_df is not None:
            # Cater for DB version-dependent input files
            zip_file.writestr('gene_synonym_to_gene_name.csv',
                              gene_synonym_to_gene_name_db_df.to_csv(index=False, sep=',').encode('utf-8'))
        if receptor_to_tf_df is not None:
            # Cater for DB version-dependent input files
            zip_file.writestr('receptor_to_transcription_factor.csv',
                              receptor_to_tf_df.to_csv(index=False, sep=',').encode('utf-8'))

    file_suffix = file_utils.get_timestamp_suffix()
    file_path = os.path.join(target_dir, 'cellphonedb_{}.zip'.format(file_suffix))
    with open(file_path, 'wb') as f:
        f.write(zip_buffer.getvalue())
    print("Created {} successfully".format(file_path))


def download_database(target_dir, cpdb_version):
    download_released_files(target_dir, cpdb_version, "cellphonedb.zip|_input|sources\\/uniprot_synonyms")


def download_released_files(target_dir, cpdb_version, regex):
    r = urllib.request.urlopen('https://github.com/ventolab/cellphonedb-data/archive/refs/tags/{}.zip'.format(cpdb_version))
    zipContent = ZipFile(io.BytesIO(r.read()))
    for fpath in zipContent.namelist():
        if re.search(regex, fpath):
            fname = fpath.split("/")[-1]
            if fname:
                if re.search("sources", fpath):
                    target_dir = os.path.join(target_dir, "sources")
                pathlib.Path(target_dir).mkdir(parents=True, exist_ok=True)
                with open(os.path.join(target_dir, fname), 'wb') as f:
                    f.write(zipContent.read(fpath))
                    print("Downloaded {} into {}".format(fname, target_dir))


def get_dfs(gene_input=None, protein_input=None, complex_input=None, interaction_input=None,
            transcription_factor_input=None, gene_synonyms_input=None):
    dfs = {}
    dfs['gene_input'] = file_utils.read_data_table_from_file(gene_input)
    dfs['protein_input'] = file_utils.read_data_table_from_file(protein_input)
    dfs['complex_input'] = file_utils.read_data_table_from_file(complex_input)
    dfs['interaction_input'] = file_utils.read_data_table_from_file(interaction_input)
    dfs['transcription_factor_input'] = file_utils.read_data_table_from_file(transcription_factor_input, optional=True)
    dfs['gene_synonyms_input'] = file_utils.read_data_table_from_file(gene_synonyms_input, optional=True)
    return dfs


def sanity_test_uniprot_accessions_map_to_multiple_gene_names(gene_db_df: pd.DataFrame):
    gene_names_uniprot_df = gene_db_df[['gene_name', 'uniprot']].copy()
    gene_names_uniprot_df.drop_duplicates(inplace=True)
    dups = gene_names_uniprot_df[gene_names_uniprot_df['uniprot'].duplicated()]
    if not dups.empty:
        # data_errors_found = True
        print("WARNING: The following UniProt ids map to multiple gene names (it is expected that " +
              "they should map to only one):")
        print(", ".join(dups['uniprot'].tolist()))


def sanity_test_report_complex_duplicates(complex_db_df: pd.DataFrame):
    test_complex_db_df = complex_db_df.set_index('complex_name')
    if test_complex_db_df.index.has_duplicates:
        print("WARNING: complex_input.csv has the following duplicates:")
        print("\n".join(complex_db_df[test_complex_db_df.index.duplicated(keep='first')]['complex_name'].tolist()) + "\n")


def sanity_test_report_complexes_with_same_participants(
        complex_db_df: pd.DataFrame, version: str, protein_column_names: list):
    participants_set_to_complex_names = {}
    participants_set_to_data_sources = {}
    cols = ['complex_name'] + version + protein_column_names
    start_idx = cols.index('uniprot_1')
    for row in complex_db_df[cols].itertuples(index=False):
        participants_set = frozenset([i for i in row[start_idx:] if str(i) != 'nan'])
        complex_name = row[0]
        data_source = row[1]
        m = re.search(r"^{}".format(CORE_CELLPHONEDB_DATA), data_source)
        if m:
            # Store in data_source only CORE_CELLPHONEDB_DATA (i.e. exclude any version information)
            # Here we just need to know that this complex was added by the CellphoneDB team
            data_source = m[0]
        if participants_set not in participants_set_to_complex_names:
            participants_set_to_complex_names[participants_set] = [complex_name]
            participants_set_to_data_sources[participants_set] = set([data_source])
        else:
            participants_set_to_complex_names[participants_set].append(complex_name)
            participants_set_to_data_sources[participants_set].add(data_source)
    complex_dups = ""
    for participants_set in participants_set_to_complex_names:
        data_sources = list(participants_set_to_data_sources[participants_set])
        if (len(data_sources) > 1 or not data_sources or data_sources[0] != CORE_CELLPHONEDB_DATA):
            complex_names = participants_set_to_complex_names[participants_set]
            if len(complex_names) > 1:
                complex_dups += ", ".join(complex_names) + " : " + ", ".join(participants_set) + "\n"
    if len(complex_dups) > 0:
        # data_errors_found = True
        print("WARNING: The following multiple complexes (left) appear to have the same composition (right):")
        print(complex_dups)


def sanity_test_report_interactions_with_same_participants(interaction_db_df: pd.DataFrame):
    partner_sets = [set([i for i in row]) for row in
                    interaction_db_df[['partner_a', 'partner_b']].itertuples(index=False)]
    # Find duplicate sets of partners
    seen = set()
    duplicate_partner_sets = [x for x in partner_sets if x in seen or seen.add(frozenset(x))]
    if duplicate_partner_sets:
        # data_errors_found = True
        print("WARNING: The following sets of interaction partners appear in multiple rows of interaction_input.csv file:")
        for dup in set([frozenset(x) for x in duplicate_partner_sets]):
            print(','.join(dup))
        print()


def sanity_test_report_uniprot_accession_duplicates(protein_db_df: pd.DataFrame):
    test_protein_db_df = protein_db_df.set_index('uniprot')
    if test_protein_db_df.index.has_duplicates:
        print("WARNING: protein_input.csv has the following UniProt accession duplicates:")
        print("\n".join(protein_db_df[test_protein_db_df.index.duplicated(keep='first')]['uniprot'].tolist()) + "\n")


def sanity_test_report_orphan_complexes(complex_db_df: pd.DataFrame, interaction_db_df: pd.DataFrame) -> set:
    all_complexes_set = set(complex_db_df['complex_name'].tolist())
    interaction_participants_set = set(interaction_db_df['partner_a'].tolist() + interaction_db_df['partner_b'].tolist())
    orphan_complexes = all_complexes_set - interaction_participants_set
    if orphan_complexes:
        print("WARNING: The following complexes are not found in interaction_input.txt:")
        print("\n".join(orphan_complexes))
    print()
    return orphan_complexes


def sanity_test_report_orphan_proteins(
        protein_db_df: pd.DataFrame,
        complex_db_df: pd.DataFrame,
        interaction_db_df: pd.DataFrame,
        protein_column_names: list,
        orphan_complexes: set):
    all_proteins_set = set(protein_db_df['uniprot'].tolist())
    interaction_participants_set = set(
        interaction_db_df['partner_a'].tolist() + interaction_db_df['partner_b'].tolist())
    proteins_in_complexes_participating_in_interactions = []
    for colName in protein_column_names:
        proteins_in_complexes_participating_in_interactions += \
            complex_db_df[~complex_db_df['complex_name'].isin(orphan_complexes)][colName].tolist()
    orphan_proteins = all_proteins_set - interaction_participants_set - \
        set(proteins_in_complexes_participating_in_interactions)
    if orphan_proteins:
        print("WARNING: The following proteins are not found in interaction_input.txt (either directly " +
              "or via complexes they are part of):")
        print("\n".join(orphan_proteins))


def sanity_test_report_unknown_interactors(
        protein_db_df: pd.DataFrame,
        complex_db_df: pd.DataFrame,
        interaction_db_df: pd.DataFrame
):
    unknown_interactors = set()
    for col in ['partner_a', 'partner_b']:
        aux_df = pd.merge(interaction_db_df, protein_db_df, left_on=col, right_on='uniprot', how='outer')
        unknown_interactor_proteins = set(aux_df[pd.isnull(aux_df['uniprot'])][col].tolist())
        aux_df = pd.merge(interaction_db_df, complex_db_df, left_on=col, right_on='complex_name', how='outer')
        unknown_interactor_complexes = set(aux_df[pd.isnull(aux_df['complex_name'])][col].tolist())
        unknown_interactors = unknown_interactors.union(
            unknown_interactor_proteins.intersection(unknown_interactor_complexes))
    if unknown_interactors:
        print("WARNING: The following interactors in interaction_input.txt could not be found in either " +
              "protein_input.csv or complex_indput.csv:")
        print("\n".join(sorted(unknown_interactors)) + "\n")


def sanity_test_report_unknown_proteins(
        protein_db_df: pd.DataFrame,
        complex_db_df: pd.DataFrame,
        protein_column_names: list):
    unknown_proteins = set()
    for col in protein_column_names:
        aux_df = pd.merge(complex_db_df, protein_db_df, left_on=col, right_on='uniprot', how='outer')
        unknown_complex_proteins = set(aux_df[pd.isnull(aux_df['uniprot']) & ~pd.isnull(aux_df[col])][col].tolist())
        unknown_proteins = unknown_proteins.union(unknown_complex_proteins)
    if unknown_proteins:
        print("WARNING: The following proteins in complex_input.txt could not be found in protein_input.csv:")
        print("\n".join(sorted(unknown_proteins)) + "\n")


def sanity_test_report_proteins_not_in_genes_file(
        protein_db_df: pd.DataFrame,
        gene_db_df: pd.DataFrame):
    proteins = set(protein_db_df['uniprot'].tolist())
    unknown_proteins = proteins.difference(set(gene_db_df['uniprot'].tolist()))
    if unknown_proteins:
        print("WARNING: The following proteins in protein_input.txt could not be found in gene_input.csv:")
        print("\n".join(sorted(unknown_proteins)) + "\n")
        print()


def sanity_test_report_tfs_not_in_gene_or_complex_files(
        gene_db_df: pd.DataFrame,
        complex_db_df: pd.DataFrame,
        tf_input_df: pd.DataFrame):
    if tf_input_df is not None:
        # Cater for DB version-dependent input files
        for (bioentity, df) in {"gene": gene_db_df, "complex": complex_db_df}.items():
            if bioentity == "gene":
                complex_filter = ~tf_input_df['receptor_id'].str.match('.*_.*')
            else:
                complex_filter = tf_input_df['receptor_id'].str.match('.*_.*')
            bioentities_in_tf_input = set([i.strip() for i in tf_input_df[complex_filter]['receptor_id'].values.tolist()])
            bioentities_in_input = set(df['{}_name'.format(bioentity)].values.tolist())
            # Below: bioentities in bioentities_in_tf_input but not in bioentities_in_input
            bioentities_not_in_input = bioentities_in_tf_input.difference(bioentities_in_input)
            if bioentities_not_in_input:
                print("WARNING: The following receptors in transcription_factor_input could not be found in " +
                      "{}_input.csv:".format(bioentity))
                print("\n".join(set(bioentities_not_in_input)))
                print()


def run_sanity_tests(data_dfs, protein_column_names, version):
    data_errors_found = False
    protein_db_df = data_dfs['protein_input']
    complex_db_df = data_dfs['complex_input']
    gene_db_df = data_dfs['gene_input']
    interaction_db_df = data_dfs['interaction_input']
    tf_input_df = None
    # Cater for DB version-dependent input files
    if 'transcription_factor_input' in data_dfs:
        tf_input_df = data_dfs['transcription_factor_input']

    # 1. Report any uniprot accessions that map to multiple gene_names
    sanity_test_uniprot_accessions_map_to_multiple_gene_names(gene_db_df)

    # 2. Warn about complex name duplicates in complex_db_df
    sanity_test_report_complex_duplicates(complex_db_df)

    # 3. Report complexes with (possibly) different names, but with the same uniprot
    # accession participants (though not necessarily in the same order - hence the use of set below)
    # NB. Use set below as we don't care about the order of participants when looking for duplicates
    # NB. Report duplicate complexes _only if_ at least one duplicate's complex_db_df['version']
    # does not start with CORE_CELLPHONEDB_DATA)
    sanity_test_report_complexes_with_same_participants(complex_db_df, version, protein_column_names)

    # 4. Report interactions with (possibly) a different name, but with the same participants
    # (though not necessarily in the same order - hence the use of set below)
    sanity_test_report_interactions_with_same_participants(interaction_db_df)

    # 5. Warn about uniprot accession duplicates in protein_db_df
    sanity_test_report_uniprot_accession_duplicates(protein_db_df)

    # 6. Warn the user if some complexes don't participate in any interactions
    orphan_complexes = sanity_test_report_orphan_complexes(complex_db_df, interaction_db_df)

    # 7. Warn the user if some proteins don't participate in any interactions directly,
    # or are part of some complex in orphan_complexes
    sanity_test_report_orphan_proteins(protein_db_df, complex_db_df, interaction_db_df, protein_column_names, orphan_complexes)

    # 8. Warn the user if some interactions contain interactors that are neither
    # in complex_input.csv or protein_input.csv
    sanity_test_report_unknown_interactors(protein_db_df, complex_db_df, interaction_db_df)

    # 9. Warn if some complexes contain proteins not in protein_input.csv
    sanity_test_report_unknown_proteins(protein_db_df, complex_db_df, protein_column_names)

    # 10. Warn if some proteins in protein_input.csv are not in gene_input.csv
    sanity_test_report_proteins_not_in_genes_file(protein_db_df, gene_db_df)

    # 11. Warn if some receptor ids in tf_input_df are in neither gene_input.csv or complex_input.csv
    sanity_test_report_tfs_not_in_gene_or_complex_files(gene_db_df, complex_db_df, tf_input_df)

    if data_errors_found:
        raise DatabaseCreationException
```

---

## Database Utility Functions

**URL:** https://cellphonedb.readthedocs.io/en/latest/cellphonedb.utils.html

**Contents:**
- Database Utility Functions
- Display CellphoneDB Database Versions
- Generate Your Own Input Files
- Create Local CellphoneDB Database File and Load it into Memory
- Search CellphoneDB interactions for genes/complexes

Retrieve a html table containing CellphoneDB database versions and release dates.

include_file_browsing (bool.) – False by default; True when invoked by cellphonedb.org website only - to allow the user to select and browse individual input files from https://github.com/ventolab/cellphonedb-data.

min_version (float) – If not None, the only versions returned should be >= min_version

A string containing html table containing database versions and release dates

Generate your own CellphoneDB input files, using your own complexes and interactions (if provided). This allows the user to run CellphoneDB analyses against either just their own interactions/complexes, or against a combined data comprising their own interactions/complexes and the curated ones from https://github.com/ventolab/cellphonedb-data.

target_dir (str) – The directory in which the generated *_input files should be placed

db_version (str) – CellphoneDB version (and the name of the subdirectory containing the curated input files from https://github.com/ventolab/cellphonedb-data)

user_complex (str) – A path to the user’s csv file containing information about complexes, in the format exemplified in https://github.com/ventolab/CellphoneDB/blob/bare-essentials/example_data/test_complex.csv

user_interactions (str) – A path to the user’s csv file containing information about interactions, in the format exemplified in https://github.com/ventolab/CellphoneDB/blob/bare-essentials/example_data/test_interaction.csv

user_interactions_only (bool) – If true, only the user’s interactions should be included in the generated input files. If false (the default) the user’s interactions will be appended to the curated interactions in the db_version above in https://github.com/ventolab/cellphonedb-data.

Returns a tuple of four DataFrames containing data from <cpdb_dir>/cellphonedb.zip.

cpdb_file_path (str) – CellphoneDB database file path

interactions: pd.DataFrame genes: pd.DataFrame complex_composition: pd.DataFrame complex_expanded: pd.DataFrame gene_synonym2gene_name: dict receptor2tfs: dict

interactions: pd.DataFrame

complex_composition: pd.DataFrame

complex_expanded: pd.DataFrame

gene_synonym2gene_name: dict

Retrieves the path to the local database file corresponding to db_version

user_dir_root (str) – The directory in which user stores CellphoneDB files

db_version (str) – CellphoneDB version (and the name of the subdirectory containing the curated input files from https://github.com/ventolab/cellphonedb-data)

The path to the local database file corresponding to db_version

Creates CellphoneDB databases file (cellphonedb.zip) in <target_dir> directory. The assumption is that <target_dir> contains the four *_input.csv files required to create the database file. This simple zip file contains a number of CSV files that CellphoneDB package reads into memory and uses to drive its analysis of user data.

target_dir (str) – The directory in which to place the database file (and which contains the four *_input.csv files required to

create the database file

Searches CellphoneDB interactions for genes/proteins/complexes in query_str

query_str (str) – A comma- or space-separated list of Ensembl ID (e.g. ENSG00000165029), Gene name (e.g. ABCA1), UniProt ID (e.g. KLRG2_HUMAN), UniProt Accession (e.g. A4D1S0) or Complex name (e.g. 12oxoLeukotrieneB4_byPTGR1)

cpdb_file_path (str) – CellphoneDB database file path

A list of sub-lists, where each sub-list represents details of a single interaction For all complexes that participate in the interactions found, a mapping to their constituent proteins

A list of sub-lists, where each sub-list represents details of a single interaction

For all complexes that participate in the interactions found, a mapping to their constituent proteins

data (list) – A list of sub-lists, where each sub-list represents details of a single interaction

complex_name2proteins (map) – For all complexes that participate in the interactions found, a mapping to their constituent proteins

protein2Info (map) – A mapping between a protein and the list of its details (e.g. ‘transmembrane’) to be displayed in the sidebar when the user clicks in a protein accession in the search results table

protein2Info (map) – A mapping between a protein and the list of its details (e.g. ‘transmembrane’) to be displayed in the sidebar when the user clicks in a protein accession in the search results table

resource2Complex2Acc (map) – A mapping between a external resource name (a key in EXTERNAL_RESOURCE2URI) and a map between a complex name and its corresponding accession in that external resource

A string containing html representation of interactions in data and complex_name2proteins. The mapping in the latter is used to populate tooltips showing proteins that are a part of a complex.

---

## Analysis Methods

**URL:** https://cellphonedb.readthedocs.io/en/latest/cellphonedb.src.core.methods.html

**Contents:**
- Analysis Methods
- Non-statistical Analysis Method
- Statistical Analysis Method
- Differentially Expressed Genes (DEGs) Analysis Method

---

## Source code for cellphonedb.src.core.preprocessors.method_preprocessors

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/src/core/preprocessors/method_preprocessors.html

**Contents:**
- Source code for cellphonedb.src.core.preprocessors.method_preprocessors

**Examples:**

Example 1 (python):
```python
import pandas as pd

from cellphonedb.src.core.exceptions.ProcessMetaException import ProcessMetaException


[docs]def meta_preprocessor(meta_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Re-formats meta_raw if need be to ensure correct columns and indexes are present

    Parameters
    ----------
    meta_raw: pd.DataFrame
        A DataFrame containing a mapping between cells and cell types.

    Returns
    -------
    pd.DataFrame
        meta DataFrame containing columns and indexes as expected by the analysis methods

    """
    meta_raw.columns = map(str.lower, meta_raw.columns)
    try:
        if 'cell' in meta_raw and 'cell_type' in meta_raw:
            meta = meta_raw[['cell', 'cell_type']]
            meta.set_index('cell', inplace=True, drop=True)
            return meta

        if isinstance(meta_raw.index, pd.core.indexes.multi.MultiIndex):
            raise ProcessMetaException

        elif 'cell_type' in meta_raw:
            meta = meta_raw[['cell_type']]
            if isinstance(meta_raw.index, pd.core.indexes.range.RangeIndex):
                meta.set_index(meta_raw.iloc[:, 0], inplace=True)
                meta.index.name = 'cell'
                return meta

            if isinstance(meta_raw.index, pd.core.indexes.base.Index):
                meta.index.name = 'cell'
                return meta

        num_unique_vals_in_first_col = len(list(set(meta_raw.iloc[:, 0].values)))
        num_unique_vals_in_second_col = len(list(set(meta_raw.iloc[:, 1].values)))
        if num_unique_vals_in_first_col > num_unique_vals_in_second_col:
            meta = pd.DataFrame(data={'cell_type': meta_raw.iloc[:, 1]})
            meta.set_index(meta_raw.iloc[:, 0], inplace=True)
            meta.index.name = 'cell'
            meta.index = meta.index.astype(str)
            return meta
        else:
            raise ProcessMetaException

    except Exception:
        raise ProcessMetaException
```

---

## Source code for cellphonedb.utils.db_releases_utils

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/utils/db_releases_utils.html

**Contents:**
- Source code for cellphonedb.utils.db_releases_utils

**Examples:**

Example 1 (python):
```python
from cellphonedb.src.exceptions.NoReleasesException import NoReleasesException
from typing import Union
import requests


[docs]def get_remote_database_versions_html(include_file_browsing: bool = False, min_version: float = 4.1):
    """Retrieve a html table containing CellphoneDB database versions and release dates.

        Parameters
        ----------
        include_file_browsing: bool.
            False by default; True when invoked by cellphonedb.org \
            website only - to allow the user to select and browse individual input files from \
            https://github.com/ventolab/cellphonedb-data.
        min_version: float
            If not None, the only versions returned should be >= min_version

        Returns
        -------
        str
            A string containing html table containing database versions and release dates
    """

    result = {'error': None}
    try:
        releases = _github_query('releases')
        if releases:
            first_row = True
            html = "<table class=\"striped\">"
            css_style = "style=\"text-align:center\""
            for rel in releases:
                html += "<tr>"
                if first_row:
                    for header in ['Version', 'Release date']:
                        html += "<th {}>{}</th>".format(css_style, header)
                    if include_file_browsing:
                        html += "<th {}>{}</th>".format(css_style, 'Select file to browse')
                    html += "</tr>"
                    first_row = False
                if min_version:
                    # Skip unless rel_version >= min_version
                    rel_tag = rel['tag_name']
                    rel_version = float('.'.join(rel_tag.replace('v', '').split(".")[0:2]))
                    if rel_version < min_version:
                        continue
                html += get_release_info(rel, rel_version, css_style, include_file_browsing)
                html += "</tr>"
            html += "</table>"
            result['db_releases_html_table'] = html
            return result

    except NoReleasesException:
        err_msg = 'ERROR: There are no versions available (or connection could not be made to server to retrieve them)'
        print(err_msg)
        result['error'] = err_msg
        result['db_releases_html_table'] = None
        return result


def get_release_info(
    rel: dict,
    rel_version: float,
    css_style: str,
    include_file_browsing: bool
) -> str:
    html = "<td {}><a class=\"teal-text\" href=\"{}\">{}</a></td>" \
        .format(css_style, rel['html_url'], rel['tag_name'])
    html += "<td {}>{}</td>".format(css_style, rel['published_at'].split("T")[0])
    if include_file_browsing:
        html += ("<td {}><a class='dropdown-trigger grey lighten-1' href='#' data-target='{}_dropdown'>" +
                 "<i class=\"material-icons teal-text\">pageview</i></a>").format(css_style, rel['tag_name'])
        html += "<ul id='{}_dropdown' class='dropdown-content'>".format(rel['tag_name'])
        input_files = ["gene_input", "protein_input", "complex_input", "interaction_input"]
        if rel_version >= 5.0:
            input_files.append("transcription_factor_input")
        for file_name in input_files:
            html += "<li><a href=\"javascript:get_input_file_as_html_table(\'{}\',\'{}\');\">{}</a></li>" \
                .format(rel['tag_name'], file_name, file_name)
        html += "</ul></td>"
    return html


def _github_query(kind) -> Union[dict, list]:
    queries = {
        'releases': 'https://api.github.com/repos/{}/{}/releases'.format('ventolab', 'cellphonedb-data'),
    }
    query = queries[kind]
    if not query:
        raise Exception('unexpected query to github')
    response = requests.get(query, headers={'Accept': 'application/vnd.github.v3+json'})
    if response.status_code != 200:
        raise NoReleasesException()
    return response.json()
```

---

## Source code for cellphonedb.utils.search_utils

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/utils/search_utils.html

**Contents:**
- Source code for cellphonedb.utils.search_utils

**Examples:**

Example 1 (python):
```python
import re
import time
from cellphonedb.utils import db_utils
from cellphonedb.utils.file_utils import dbg
import pandas as pd

SIMPLE_PFX = "simple:"
COMPLEX_PFX = 'complex:'
ENS_PFX = "ENS"
INTERACTION_COLUMNS = ['interacting_pair', 'partner_a', 'partner_b', 'gene_a', 'gene_b', 'directionality', 'classification']
EXTERNAL_RESOURCE2URI = {'Reactome reaction': 'https://reactome.org/content/detail',
                         'Reactome complex': 'https://reactome.org/content/detail',
                         'ComplexPortal complex': 'https://www.ebi.ac.uk/complexportal/complex',
                         'Rhea reaction': 'https://www.rhea-db.org/rhea'}
SIDENAV_PROPERTY_STYLE = "style=\"padding-left: 60px; font-size: 14px; margin: 20px 0px !important; \""
SIDENAV_A_STYLE = "style=\"padding-left: 60px; font-size: 14px; margin: 20px 0px !important;\""


def populate_proteins_for_complex(complex_name, complex_name2proteins, genes, complex_expanded, complex_composition):
    constituent_proteins = []
    if complex_name not in complex_name2proteins:
        complex_multidata_id = complex_expanded['complex_multidata_id'][
            complex_expanded[['name']].apply(lambda row: row.astype(str).eq(complex_name).any(), axis=1)
        ].to_list()[0]
        for protein_multidata_id in \
                complex_composition['protein_multidata_id'][complex_composition['complex_multidata_id'] ==
                                                            complex_multidata_id].to_list():
            constituent_proteins.append(genes['name'][genes['protein_multidata_id'] == protein_multidata_id].to_list()[0])
        complex_name2proteins[complex_name] = constituent_proteins


def assemble_multidata_ids_for_search(
        query_str: str,
        genes: pd.DataFrame,
        complex_expanded: pd.DataFrame,
        complex_composition: pd.DataFrame,
        gene_synonym2gene_name: dict) -> list:
    multidata_ids = []
    for token in re.split(',\\s*| ', query_str):

        if token in gene_synonym2gene_name:
            # Map any gene synonyms not in gene_input to gene names in gene_input
            token = gene_synonym2gene_name[token]

        complex_multidata_ids = []
        # Attempt to find token in genes (N.B. genes contains protein information also)
        gene_protein_data_list = \
            genes['protein_multidata_id'][
                genes[['ensembl', 'gene_name', 'name', 'protein_name']]
                .apply(lambda row: row.astype(str).eq(token).any(), axis=1)
            ].to_list()
        if (len(gene_protein_data_list) > 0):
            multidata_ids += gene_protein_data_list
            for protein_multidata_id in gene_protein_data_list:
                complex_multidata_ids = \
                    complex_composition['complex_multidata_id'][complex_composition['protein_multidata_id']
                                                                == protein_multidata_id].to_list()
                multidata_ids += complex_multidata_ids
        else:
            # No match in genes - attempt to find token in complex_expanded
            complex_multidata_ids += \
                complex_expanded['complex_multidata_id'][
                    complex_expanded[['name']]
                    .apply(lambda row: row.astype(str).eq(token).any(), axis=1)
                ].to_list()
            multidata_ids += complex_multidata_ids
    return multidata_ids


[docs]def search(query_str: str = "",
           cpdb_file_path: str = None) -> (list, map, map, map, map):
    """
    Searches CellphoneDB interactions for genes/proteins/complexes in query_str

    Parameters
    ----------
    query_str: str
        A comma- or space-separated list of Ensembl ID (e.g. ENSG00000165029), Gene name (e.g. ABCA1), \
        UniProt ID (e.g. KLRG2_HUMAN), UniProt Accession (e.g. A4D1S0) or Complex name \
        (e.g. 12oxoLeukotrieneB4_byPTGR1)
    cpdb_file_path: str
        CellphoneDB database file path

    Returns
    -------
    Tuple
        - A list of sub-lists, where each sub-list represents details of a single interaction
        - For all complexes that participate in the interactions found, a mapping to their constituent proteins
    """
    start = time.time()
    results = []
    interactions, genes, complex_composition, complex_expanded, gene_synonym2gene_name, _ = \
        db_utils.get_interactions_genes_complex(cpdb_file_path)

    interaction_columns = []
    # Cater for DB version-dependent column names
    if 'directionality' in interactions.columns:
        interaction_columns = ['curator', 'source', 'is_ppi', 'directionality', 'classification']

    protein2Info, complex2Info, resource2Complex2Acc, proteinAcc2Name = \
        db_utils.get_protein_and_complex_data_for_web(cpdb_file_path)

    complex_name2proteins = {}
    # Assemble a list of multidata_ids to search interactions DF with
    multidata_ids = assemble_multidata_ids_for_search(
        query_str, genes, complex_expanded, complex_composition, gene_synonym2gene_name)

    # Now search for all multidata_ids in interactions
    duration = time.time() - start
    dbg("Output for query '{}':".format(query_str))
    # Output header
    results.append(['CellphoneDB interaction ', 'Partner A', 'Partner B', 'Gene name A', 'Gene name B', ] +
                   [' Ensembl ID A', 'Ensembl ID B', 'Annotation strategy', 'Curator', 'Source', 'Is PPI'] +
                   ['Directionality', 'Classification'])
    for multidata_id in multidata_ids:
        interactions_data_list = interactions[[
             'id_cp_interaction', 'multidata_1_id', 'multidata_2_id',
             'name_1', 'name_2', 'is_complex_1', 'is_complex_2', 'annotation_strategy'] + interaction_columns][
                interactions[['multidata_1_id', 'multidata_2_id']]
                .apply(lambda row: row.astype(int).eq(multidata_id).any(), axis=1)
        ].values.tolist()
        for interaction in interactions_data_list:
            output_row = [interaction[0]]
            if not interaction[5]:
                data_1 = generate_output(interaction[1], genes)
                prefix_1 = SIMPLE_PFX
            else:
                data_1 = ['', '']
                prefix_1 = COMPLEX_PFX
                populate_proteins_for_complex(interaction[3], complex_name2proteins,
                                              genes, complex_expanded, complex_composition)
            if not interaction[6]:
                data_2 = generate_output(interaction[2], genes)
                prefix_2 = SIMPLE_PFX
            else:
                data_2 = ['', '']
                prefix_2 = COMPLEX_PFX
                populate_proteins_for_complex(interaction[4], complex_name2proteins,
                                              genes, complex_expanded, complex_composition)
            output_row += [
                prefix_1+interaction[3],
                prefix_2+interaction[4],
                data_1[0],
                data_2[0],
                data_1[1],
                data_2[1],
                interaction[7]
                ]
            # Cater for DB version-dependent column names
            if len(interaction) > 8:
                output_row += [
                    interaction[8],
                    interaction[9],
                    interaction[10],
                    interaction[11],
                    interaction[12]
                ]
            results.append(output_row)
    dbg("Total search time: " + str(round(duration, 2)) + "s")
    return results, complex_name2proteins, protein2Info, complex2Info, resource2Complex2Acc, proteinAcc2Name


def generate_output(multidata_id, genes):
    protein_data_list = genes[['gene_name', 'ensembl']][genes['protein_multidata_id'] == multidata_id].values.tolist()
    if len(protein_data_list) == 0:
        return None
    # Expect only a single result
    return protein_data_list[0]


def get_uniprot_url(uniprot_accessions) -> str:
    url_prefix = "https://www.uniprot.org/uniprotkb?query="
    url_query = ""
    # (accession:Q15825)%20OR%20(accession:P43681)%20OR%20(accession:Q05901)
    for acc in uniprot_accessions:
        if url_query != "":
            url_query += "%20OR%20"
        url_query += "(accession:{})".format(acc)
    return url_prefix + url_query


def get_sidenav_html(is_complex: bool, bioentity_name: str,
                     complex_name2proteins, protein2Info, complex2Info, resource2Complex2Acc, proteinAcc2Name) -> str:
    if is_complex:
        constituent_proteins = ', '.join(complex_name2proteins[bioentity_name])
        multi_protein_uniprot_url = get_uniprot_url(complex_name2proteins[bioentity_name])
        external_resource_links = ""
        for res in EXTERNAL_RESOURCE2URI:
            if res in resource2Complex2Acc:
                resource_label = res.split(" ")[0]
                if bioentity_name in resource2Complex2Acc[res]:
                    acc = resource2Complex2Acc[res][bioentity_name]
                    res_lookup_id = acc.replace("RHEA:", "")
                    external_resource_links += "<a class=\"teal-text\" href=\"{}/{}\" target=\"blank\" {}>{} {}</a><br>" \
                        .format(EXTERNAL_RESOURCE2URI[res], res_lookup_id, SIDENAV_A_STYLE, resource_label, acc)
        complexInformation = ""
        for item in complex2Info[bioentity_name]:
            complexInformation += "<a {}>{}</a><br> ".format(SIDENAV_PROPERTY_STYLE, item)
        html = ("<li><a class=\"subheader\">Complex Information</a></li>" +
                "<a {}><b>{}</b></a>" +
                "<li><a class=\"subheader\">Members</a></li>" +
                "<a class=\"teal-text\" href=\"{}\" target=\"blank\" {}>{} (see in UniProt)</a>" +
                "<li><a class=\"subheader\">Properties</li>" +
                "{}" +
                "<li><a class=\"subheader\">Cross References</li>" +
                "{}").format(SIDENAV_PROPERTY_STYLE, bioentity_name,
                             multi_protein_uniprot_url, SIDENAV_A_STYLE, constituent_proteins,
                             complexInformation, external_resource_links)
    else:
        proteinInformation = ""
        for item in protein2Info[bioentity_name]:
            proteinInformation += "<a {}>{}</a><br>".format(SIDENAV_PROPERTY_STYLE, item)
        if bioentity_name in proteinAcc2Name:
            proteinName = proteinAcc2Name[bioentity_name]
        else:
            proteinName = ""
        html = ("<li><a class=\"subheader\">Protein Information</a></li>" +
                "<a href=\"https://www.uniprot.org/uniprotkb/{}/entry\" class=\"teal-text\" target=\"blank\" " +
                "{}><b>{}</b> (See in UniProt)</a><br><a {}>{}</a>" +
                "<li><a class=\"subheader\">Properties</li>" +
                "{}").format(bioentity_name, SIDENAV_A_STYLE, bioentity_name, SIDENAV_A_STYLE, proteinName,
                             proteinInformation)
    return html


[docs]def get_html_table(data, complex_name2proteins,
                   protein2Info, complex2Info, resource2Complex2Acc, proteinAcc2Name) -> str:
    """
    Parameters
    ----------
    data: list
        A list of sub-lists, where each sub-list represents details of a single interaction
    complex_name2proteins: map
        For all complexes that participate in the interactions found, a mapping to their constituent proteins
    protein2Info: map
        A mapping between a protein and the list of its details (e.g. 'transmembrane') to be displayed in
        the sidebar when the user clicks in a protein accession in the search results table
    protein2Info: map
        A mapping between a protein and the list of its details (e.g. 'transmembrane') to be displayed in
        the sidebar when the user clicks in a protein accession in the search results table
    resource2Complex2Acc: map
        A mapping between a external resource name (a key in EXTERNAL_RESOURCE2URI) and
        a map between a complex name and its corresponding accession in that external resource

    Returns
    -------
    str
        A string containing html representation of interactions in data and complex_name2proteins. \
        The mapping in the latter is used to populate tooltips showing proteins that are a part of a complex.
    """
    html = "<table id=\"cpdb_search_results\" class=\"display compact\">"
    first_row = True
    for row in data:
        if first_row:
            html += "<thead>"
        html += "<tr>"
        for field in [str(x) for x in row]:
            # NB. the two last elements of row contain the mouseover text containing the complex's constituent proteins
            if first_row:
                html += "<th style=\"text-align:left\">{}</th>".format(field)
            else:
                if field.startswith(COMPLEX_PFX):
                    name = ":".join(field.split(":")[1:])
                    constituent_proteins = ', '.join(complex_name2proteins[name])
                    complex_mouseover = "Contains proteins: {}".format(constituent_proteins)
                    inner_html = get_sidenav_html(field.startswith(COMPLEX_PFX), name,
                                                  complex_name2proteins, protein2Info,
                                                  complex2Info, resource2Complex2Acc, proteinAcc2Name)
                    html += ("<td style=\"text-align:left\"><a class=\"teal-text sidenav-trigger\" " +
                             "data-target='sidenav_{}' title=\"{}\" href=\"#\">{}</a>" +
                             "<ul id=\"sidenav_{}\" class=\"sidenav fixed\" style=\"width:410px\">" +
                             inner_html + "</ul></td>").format(name, complex_mouseover, name, name)
                elif field.startswith(SIMPLE_PFX):
                    name = field.split(":")[1]
                    inner_html = get_sidenav_html(False, name,
                                                  complex_name2proteins, protein2Info, complex2Info,
                                                  resource2Complex2Acc, proteinAcc2Name)
                    html += ("<td style=\"text-align:left\"><a class=\"teal-text sidenav-trigger\" data-target='sidenav_{}' " +
                             "title=\"{}\" href=\"#\">{}</a>" +
                             "<ul id=\"sidenav_{}\" class=\"sidenav fixed\" style=\"width:410px\">" +
                             inner_html + "</ul></td>").format(name, name, name, name)
                elif field.startswith(ENS_PFX):
                    html += ("<td style=\"text-align:left\"><a class=\"teal-text\" target=\"_blank\" " +
                             "href=\"https://www.ensembl.org/id/{}\">{}</a></td>") \
                        .format(field, field)
                else:
                    html += "<td style=\"text-align:left\">{}</td>".format(field)
        if first_row:
            html += "</thead><tbody>"
        html += "</tr>"
        first_row = False
    html += "</tbody></table>"
    return html


def autocomplete_query(genes: pd.DataFrame, interactions: pd.DataFrame, partial_element: str) -> pd.DataFrame:
    values = _partial_filter(genes, 'ensembl', partial_element)
    by_protein_name = _partial_filter(genes, 'protein_name', partial_element)
    by_gene_name = _partial_filter(genes, 'gene_name', partial_element)
    with_hgnc_symbol = genes.dropna(subset=['hgnc_symbol'])
    by_hgnc_symbol = _partial_filter(with_hgnc_symbol, 'hgnc_symbol', partial_element)
    by_name_1 = _partial_filter(interactions, 'name_1', partial_element)
    by_name_2 = _partial_filter(interactions, 'name_2', partial_element)

    values = values.append(by_protein_name, ignore_index=True)
    values = values.append(by_gene_name, ignore_index=True)
    values = values.append(by_hgnc_symbol, ignore_index=True)
    values = values.append(by_name_1, ignore_index=True)
    values = values.append(by_name_2, ignore_index=True)
    result = pd.DataFrame(data=values, columns=['value']).drop_duplicates()
    return result


def _partial_filter(input_data, name, partial_element):
    matching = input_data[input_data[name].str.contains(partial_element, flags=re.IGNORECASE)][name]
    return matching


def return_all_identifiers(genes: pd.DataFrame, interactions: pd.DataFrame) -> pd.DataFrame:
    values = genes['ensembl']
    for col in ['gene_name', 'protein_name', 'hgnc_symbol']:
        values = pd.concat([values, genes[col]], ignore_index=True)
    for col in ['name_1', 'name_2']:
        values = pd.concat([values, interactions[col]], ignore_index=True)
    result = pd.DataFrame(data=values, columns=['value']).drop_duplicates()
    return result


def collect_celltype_pairs(
        significant_means: pd.DataFrame,
        query_cell_types_1: list,
        query_cell_types_2: list,
        separator: str) -> list:
    if query_cell_types_1 is None or query_cell_types_2 is None:
        cols_filter = significant_means.filter(regex="\\{}".format(separator)).columns
        all_cts = set([])
        for ct_pair in [i.split(separator) for i in cols_filter.tolist()]:
            all_cts |= set(ct_pair)
        all_cell_types = list(all_cts)
        if query_cell_types_1 is None:
            query_cell_types_1 = all_cell_types
        if query_cell_types_2 is None:
            query_cell_types_2 = all_cell_types
    cell_type_pairs = []
    for ct in query_cell_types_1:
        for ct1 in query_cell_types_2:
            cell_type_pairs += ["{}{}{}".format(ct, separator, ct1), "{}{}{}".format(ct1, separator, ct)]
    return cell_type_pairs


def search_analysis_results(
        query_cell_types_1: list = None,
        query_cell_types_2: list = None,
        query_genes: list = None,
        query_interactions: list = None,
        query_classifications: list = None,
        query_minimum_score: int = None,
        significant_means: pd.DataFrame = None,
        deconvoluted: pd.DataFrame = None,
        interaction_scores=None,
        separator: str = "|",
        long_format: bool = False
) -> pd.DataFrame:
    """
    Searches results of either statistical or DEG analysis for relevant interactions
    matching any of:
        1. A gene in query_genes
        2. A complex containing a gene in query_genes
        3. An interaction name in query_interactions (e.g. 12oxoLeukotrieneB4_byPTGR1)
    where at least one pair of cell types containing one cell type from query_cell_types_1
    and one cell type from query_cell_types_2 has a significant mean.
    NB. If all of query_cell_types_1, query_cell_types_2, query_genes and query_interactions are set to None,
    then all relevant interactions are returned.

    Parameters
    ----------
    query_cell_types_1: list
        A list of cell types
    query_cell_types_2: list
        A list of cell types
    query_genes: list
        A list of gene names
    query_interactions: list
        A list of interactions
    query_classifications: list
        A list of query classifications
    query_minimum_score: int
        Find all interactions with at least minimum_score across the selected cell types
    significant_means: pd.DataFrame
    deconvoluted: pd.DataFrame
    interaction_scores: pd.DataFrame
        Files output by either (by the same) statistical or DEG analysis
    separator: str
        Separator used in cell type pair column names in significant_means dataFrame
    long_format: bool
        Return the search result DataFrame in long format (while dropping rows with NaN in significant_mean column)
    Returns
    -------
    pd.DataFrame
        Relevant interactions from significant_means that match query criteria
    """
    if significant_means is None or deconvoluted is None:
        print("ERROR: Both significant_means and deconvoluted dataframes need to be provided")
        return

    # Collect all combinations of cell types (disregarding the order) from query_cell_types_1 and query_cell_types_2
    cell_type_pairs = collect_celltype_pairs(significant_means, query_cell_types_1, query_cell_types_2, separator)
    cols_filter = significant_means.columns[significant_means.columns.isin(cell_type_pairs)]

    # Collect all interactions from query_genes and query_interactions
    interactions = set([])
    if query_genes:
        interactions = interactions.union(frozenset(deconvoluted[deconvoluted['gene_name']
                                                    .isin(query_genes)]['id_cp_interaction'].tolist()))
    if query_interactions:
        interactions = interactions.union(frozenset(significant_means[significant_means['interacting_pair']
                                                    .isin(query_interactions)]['id_cp_interaction'].tolist()))
    if query_classifications:
        interactions = interactions.union(frozenset(significant_means[significant_means['classification']
                                                    .isin(query_classifications)]['id_cp_interaction'].tolist()))
    # If minimum_score was provided, filter interactions to those with at least minimum_score across the selected cell types
    if query_minimum_score is not None and interaction_scores is not None:
        # Filter out interactions which are below query_minimum_score in any cell_type_pair/column in cols_filter
        interactions_filtered_by_minimum_score = interaction_scores[
            interaction_scores[cols_filter].max(axis=1) >= query_minimum_score
        ]['id_cp_interaction'].tolist()
        if query_genes or query_interactions or query_classifications:
            interactions = interactions.intersection(interactions_filtered_by_minimum_score)
        else:
            # Filter all interactions by query_minimum_score
            interactions = set(interactions_filtered_by_minimum_score)
    result_df = significant_means[significant_means['id_cp_interaction'].isin(interactions)]

    # Filter out cell_type_pairs/columns in cols_filter for which no interaction in interactions set is significant
    cols_filter = cols_filter[result_df[cols_filter].notna().any(axis=0)]

    # Filter out interactions which are not significant in any cell_type_pair/column in cols_filter
    result_df = result_df[result_df[cols_filter].notna().any(axis=1)]
    # Select display columns
    result_df = result_df[INTERACTION_COLUMNS + cols_filter.tolist()]

    if long_format:
        # Convert the results DataFrame from (default) wide to long format
        result_df = pd.melt(result_df,
                            id_vars=result_df.columns[0:len(INTERACTION_COLUMNS)],
                            value_vars=result_df.columns[len(INTERACTION_COLUMNS):],
                            value_name='significant_mean',
                            var_name='interacting_cells') \
            .dropna(subset=['significant_mean'])

    return result_df
```

---

## Source code for cellphonedb.utils.generate_input_files

**URL:** https://cellphonedb.readthedocs.io/en/latest/_modules/cellphonedb/utils/generate_input_files.html

**Contents:**
- Source code for cellphonedb.utils.generate_input_files

**Examples:**

Example 1 (python):
```python
import os
import urllib.parse

import numpy as np
import pandas as pd
import pathlib

from cellphonedb.src.core.generators.complex_generator import complex_generator
from cellphonedb.src.core.generators.gene_generator import gene_generator
from cellphonedb.src.core.generators.protein_generator import protein_generator
from cellphonedb.utils import file_utils, generate_input_files_helper, db_utils
from cellphonedb.utils.file_utils import _get_separator, write_to_file

# Note that this module is no longer used, but is left in place - in case we need to add parts of its functionality
# to e.g. db_utils.create_db() method


def generate_genes(data_dir,
                   user_gene=None,
                   fetch_uniprot=True,
                   fetch_ensembl=True,
                   result_path=None,
                   project_name=None,
                   ) -> None:
    output_path = file_utils.set_paths(result_path, project_name)
    if fetch_ensembl:
        print('Fetching remote Ensembl data ... ', end='')
        source_url = 'http://www.ensembl.org/biomart/martservice?query={}'
        query = '<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE Query><Query virtualSchemaName = "default" ' \
                'formatter = "CSV" header = "1" uniqueRows = "1" count = "" datasetConfigVersion = "0.6" >' \
                '<Dataset name = "hsapiens_gene_ensembl" interface = "default" >' \
                '<Attribute name = "ensembl_gene_id" />' \
                '<Attribute name = "ensembl_transcript_id" />' \
                '<Attribute name = "external_gene_name" />' \
                '<Attribute name = "hgnc_symbol" />' \
                '<Attribute name = "uniprotswissprot" />' \
                '</Dataset>' \
                '</Query>'

        url = source_url.format(urllib.parse.quote(query))
        ensembl_db = pd.read_csv(url)
        print('Done')
    else:
        ensembl_db = file_utils.read_data_table_from_file(os.path.join(data_dir, 'sources', 'ensembl.txt'))
        print('Read local Ensembl file')

    # additional data comes from given file or uniprot remote url
    if fetch_uniprot:
        print('Fetching remote UniProt file ... ', end='')
        try:
            source_url = 'https://www.uniprot.org/uniprot/?query=*&format=tab&force=true' \
                         '&columns=id,entry%20name,reviewed,protein%20names,genes,organism,length' \
                         '&fil=organism:%22Homo%20sapiens%20(Human)%20[9606]%22%20AND%20reviewed:yes' \
                         '&compress=yes'

            uniprot_db = pd.read_csv(source_url, sep='\t', compression='gzip')
            print('done')
        except Exception:
            print('Error fetching remote UniProt data, fetching local data')
            uniprot_db = pd.read_csv(os.path.join(data_dir, 'sources/uniprot.tab'), sep='\t')
            print('Read local UniProt file')
    else:
        uniprot_db = file_utils.read_data_table_from_file(os.path.join(data_dir, 'sources', 'uniprot.tab'))
        print('Read local UniProt file')

    ensembl_columns = {
        'Gene name': 'gene_name',
        'Gene stable ID': 'ensembl',
        'HGNC symbol': 'hgnc_symbol',
        'UniProtKB/Swiss-Prot ID': 'uniprot'
    }

    uniprot_columns = {
        'Entry': 'uniprot',
        'Gene names': 'gene_names'
    }

    result_columns = [
        'gene_name',
        'uniprot',
        'hgnc_symbol',
        'ensembl'
    ]

    ensembl_db = ensembl_db[list(ensembl_columns.keys())].rename(columns=ensembl_columns)
    uniprot_db = uniprot_db[list(uniprot_columns.keys())].rename(columns=uniprot_columns)
    hla_genes = file_utils.read_data_table_from_file(os.path.join(data_dir, 'sources', 'hla_curated.csv'))
    if user_gene:
        separator = _get_separator(os.path.splitext(user_gene)[-1])
        user_gene = pd.read_csv(user_gene, sep=separator)

    cpdb_genes = gene_generator(ensembl_db, uniprot_db, hla_genes, user_gene, result_columns)

    cpdb_genes[result_columns].to_csv('{}/{}'.format(output_path, 'gene_input.csv'), index=False)


def generate_interactions(data_dir,
                          user_interactions=None,
                          user_interactions_only=False,
                          result_path=None,
                          project_name=None,
                          release=True
                          ) -> None:
    if user_interactions_only and not user_interactions:
        print("user-interactions-only' option detected but no user interactions file was provided with '--user-interactions'")
        raise Exception('You need to set user-interactions parameter')

    output_path = file_utils.set_paths(result_path, project_name)

    if not user_interactions_only:
        interaction_curated = file_utils.read_data_table_from_file(
            os.path.join(data_dir, 'sources', 'interaction_curated.csv'))

    if user_interactions:
        separator = _get_separator(os.path.splitext(user_interactions)[-1])
        user_interactions = pd.read_csv(user_interactions, sep=separator)
        user_interactions['partner_a'] = user_interactions['partner_a'].apply(lambda x: str(x).strip())
        user_interactions['partner_b'] = user_interactions['partner_b'].apply(lambda x: str(x).strip())

        # if release == True mark all user interactions as 'curated'; otherwise keep
        # the ones from CellPhoneDB as 'curated' and the new ones by the user
        # as 'user_curated'
        if release:
            user_interactions['annotation_strategy'] = 'curated'
        else:
            user_interactions['annotation_strategy'] = 'user_curated'

        # add missing protein_name columns
        if 'protein_name_a' not in user_interactions.columns:
            user_interactions['protein_name_a'] = ''

        if 'protein_name_b' not in user_interactions.columns:
            user_interactions['protein_name_b'] = ''

    result_columns = [
        'partner_a',
        'partner_b',
        'protein_name_a',
        'protein_name_b',
        'annotation_strategy',
        'source'
    ]
    if not user_interactions_only:
        if not release:
            # if release == False, append user_interactions to interaction_curated
            result = generate_input_files_helper.normalize_interactions(
                pd.concat([interaction_curated, user_interactions], ignore_index=True, sort=False), 'partner_a',
                'partner_b').drop_duplicates(['partner_a', 'partner_b'], keep='last')
        else:
            # if release == True keep user_interactions only
            result = generate_input_files_helper\
                .normalize_interactions(user_interactions, 'partner_a', 'partner_b')\
                .drop_duplicates(['partner_a', 'partner_b'], keep='last')
    else:
        # user_interactions_only == True -> keep user_interactions only
        result = generate_input_files_helper.normalize_interactions(user_interactions, 'partner_a', 'partner_b') \
            .drop_duplicates(['partner_a', 'partner_b'], keep='last')

    result[result_columns].sort_values(['partner_a', 'partner_b']).to_csv(
        '{}/interaction_input.csv'.format(output_path), index=False)


def generate_proteins(data_dir,
                      user_protein=None,
                      fetch_uniprot=True,
                      result_path=None,
                      log_file="log.txt",
                      project_name=None):
    uniprot_columns = {
        'Entry': 'uniprot',
        'Entry name': 'protein_name',
    }

    # additional data comes from given file or uniprot remote url
    if fetch_uniprot:
        try:
            source_url = 'https://www.uniprot.org/uniprot/?query=*&format=tab&force=true' \
                         '&columns=id,entry%20name,reviewed,protein%20names,genes,organism,length' \
                         '&fil=organism:%22Homo%20sapiens%20(Human)%20[9606]%22%20AND%20reviewed:yes' \
                         '&compress=yes'

            uniprot_db = pd.read_csv(source_url, sep='\t', compression='gzip')

            print('Downloaded remote UniProt file')
        except Exception:
            print('Error fetching remote UniProt data, fetching local data')
            uniprot_db = pd.read_csv(os.path.join(data_dir, 'sources', 'uniprot.tab'), sep='\t')
            print('Read local UniProt file')
    else:
        uniprot_db = pd.read_csv(os.path.join(data_dir, 'sources', 'uniprot.tab'), sep='\t')
        print('Read local UniProt file')

    default_values = {
        'transmembrane': False,
        'peripheral': False,
        'secreted': False,
        'secreted_desc': np.nan,
        'secreted_highlight': False,
        'receptor': False,
        'receptor_desc': np.nan,
        'integrin': False,
        'other': False,
        'other_desc': np.nan,
        'tags': 'To_add',
        'tags_reason': np.nan,
        'tags_description': np.nan,
        'pfam': np.nan,
    }

    default_types = {
        'uniprot': str,
        'protein_name': str,
        'transmembrane': bool,
        'peripheral': bool,
        'secreted': bool,
        'secreted_desc': str,
        'secreted_highlight': bool,
        'receptor': bool,
        'receptor_desc': str,
        'integrin': bool,
        'other': bool,
        'other_desc': str,
        'tags': str,
        'tags_reason': str,
        'tags_description': str,
        'pfam': str,
    }

    result_columns = list(default_types.keys())

    output_path = file_utils.set_paths(result_path, project_name)
    log_path = '{}/{}'.format(output_path, log_file)
    uniprot_db = uniprot_db[list(uniprot_columns.keys())].rename(columns=uniprot_columns)
    curated_proteins = pd.read_csv(os.path.join(data_dir, 'sources', 'protein_curated.csv'))
    if user_protein:
        separator = _get_separator(os.path.splitext(user_protein)[-1])
        user_protein = pd.read_csv(user_protein, sep=separator)

    result = protein_generator(uniprot_db, curated_proteins, user_protein, default_values, default_types,
                               result_columns, log_path)

    result[result_columns].to_csv('{}/{}'.format(output_path, 'protein_input.csv'), index=False)


def generate_complex(data_dir,
                     user_complex=None,
                     result_path=None,
                     log_file='log.txt',
                     project_name=None):
    output_path = file_utils.set_paths(result_path, project_name)
    log_path = '{}/{}'.format(output_path, log_file)

    curated_complex = pd.read_csv(os.path.join(data_dir, 'sources', 'complex_curated.csv'))
    if user_complex:
        separator = _get_separator(os.path.splitext(user_complex)[-1])
        user_complex = pd.read_csv(user_complex, sep=separator)

    result = complex_generator(curated_complex, user_complex, log_path)

    result.to_csv('{}/{}'.format(output_path, 'complex_input.csv'), index=False)


def filter_all(data_dir,
               input_path,
               user_complex=None,
               user_interaction=None,
               result_path='filtered',
               project_name=None):
    interactions = pd.read_csv(os.path.join(input_path, 'interaction_input.csv'))
    complexes = pd.read_csv(os.path.join(input_path, 'complex_input.csv'))
    proteins = pd.read_csv(os.path.join(input_path, 'protein_input.csv'))
    genes = pd.read_csv(os.path.join(input_path, 'gene_input.csv'))
    output_path = file_utils.set_paths(result_path, project_name)

    interacting_partners = pd.concat([interactions['partner_a'], interactions['partner_b']]).drop_duplicates()

    filtered_complexes = _filter_complexes(complexes, interacting_partners)
    write_to_file(filtered_complexes.sort_values('complex_name'), 'complex_input.csv', output_path=output_path)

    filtered_proteins, interacting_proteins = _filter_proteins(proteins, filtered_complexes, interacting_partners)
    write_to_file(filtered_proteins.sort_values('uniprot'), 'protein_input.csv', output_path=output_path)

    filtered_genes = _filter_genes(genes, filtered_proteins['uniprot'])
    write_to_file(filtered_genes.sort_values('gene_name'), 'gene_input.csv', output_path=output_path)

    unknown_interactors = interacting_partners[
        ~(interacting_partners.isin(filtered_complexes['complex_name']) |
          interacting_partners.isin(filtered_proteins['uniprot']))]

    if len(unknown_interactors):
        print('WARNING: Some interactions in {} were excluded due to unknown complexes or proteins. '
              .format(user_interaction) +
              'Please include any missing complexes in {}, and use proteins present in {} only:\n`{}`'
              .format(user_complex,
                      os.path.join(data_dir, 'sources', 'uniprot.tab'), ', '.join(unknown_interactors)))


def _filter_genes(genes: pd.DataFrame, interacting_proteins: pd.Series) -> pd.DataFrame:
    filtered_genes = genes[genes['uniprot'].isin(interacting_proteins)]

    return filtered_genes


def _filter_proteins(proteins: pd.DataFrame,
                     filtered_complexes: pd.DataFrame,
                     interacting_partners: pd.DataFrame) -> (pd.DataFrame, pd.DataFrame):
    interacting_proteins = pd.concat(
        [filtered_complexes['uniprot_{}'.format(i)] for i in range(1, 5)]).drop_duplicates()

    filtered_proteins = proteins[
        proteins['uniprot'].isin(interacting_partners) | proteins['uniprot'].isin(interacting_proteins)]

    return filtered_proteins, interacting_proteins


def _filter_complexes(complexes: pd.DataFrame, interacting_partners: pd.DataFrame) -> pd.DataFrame:
    filtered_complexes = complexes[complexes['complex_name'].isin(interacting_partners)]

    return filtered_complexes


[docs]def generate_all(target_dir, cpdb_version,
                 user_complex=None, user_interactions=None, user_interactions_only=False) -> None:
    """
    Generate your own CellphoneDB input files, using your own complexes and interactions (if provided).
    This allows the user to run CellphoneDB analyses against either just their own interactions/complexes,
    or against a combined data comprising their own interactions/complexes and the curated ones from
    https://github.com/ventolab/cellphonedb-data.

    Parameters
    ----------
    target_dir: str
        The directory in which the generated *_input files should be placed
    db_version: str
        CellphoneDB version (and the name of the subdirectory containing the
        curated input files from https://github.com/ventolab/cellphonedb-data)
    user_complex: str
        A path to the user's csv file containing information about complexes,
        in the format exemplified in
        https://github.com/ventolab/CellphoneDB/blob/bare-essentials/example_data/test_complex.csv
    user_interactions: str
        A path to the user's csv file containing information about interactions,
        in the format exemplified in
        https://github.com/ventolab/CellphoneDB/blob/bare-essentials/example_data/test_interaction.csv
    user_interactions_only: bool
        If true, only the user's interactions should be included in the generated input files. If false
        (the default) the user's interactions will be appended to the curated interactions
        in the db_version above in https://github.com/ventolab/cellphonedb-data.

    Returns
    -------

    """
    sources_dir = os.path.join(target_dir, "sources")
    pathlib.Path(sources_dir).mkdir(parents=True, exist_ok=True)
    db_utils.download_released_files(sources_dir, cpdb_version, "data\\/sources\\/")
    print("Generating gene_input.csv file into {}".format(target_dir))
    generate_genes(target_dir,
                   user_gene=None,
                   fetch_uniprot=False,
                   fetch_ensembl=False,
                   result_path=target_dir,
                   project_name=None,
                   )
    print("Generating proteins_input.csv file into {}".format(target_dir))
    generate_proteins(target_dir,
                      user_protein=None,
                      fetch_uniprot=False,
                      result_path=target_dir,
                      log_file="log.txt",
                      project_name=None)
    print("Generating complex_input.csv file into {}".format(target_dir))
    generate_complex(target_dir,
                     user_complex=user_complex,
                     result_path=target_dir,
                     log_file='log.txt',
                     project_name=None)
    print("Generating interactions_input.csv file into {}".format(target_dir))
    generate_interactions(target_dir,
                          user_interactions=user_interactions,
                          user_interactions_only=user_interactions_only,
                          result_path=target_dir,
                          project_name=None,
                          release=False)
    print("Generating gene, protein and complex input files file into {}".format(target_dir))
    filter_all(target_dir,
               input_path=target_dir,
               user_complex=user_complex,
               user_interaction=user_interactions,
               result_path=target_dir,
               project_name=None)
```

---
