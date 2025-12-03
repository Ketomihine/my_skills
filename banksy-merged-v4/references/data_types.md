# Banksy-Merged-V4 - Data Types

**Pages:** 5

---

## slideseq_ref_data.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/slideseq_ref_data.html

**Examples:**

Example 1 (unknown):
```unknown
'''
This script contains all the utility objects (e.g., dictionaries for padding clusters etc)
for the Slideseq dataset.

NOTE that for data analysis we recommend users to define their own references.
'''

# labels for clusters in dropviz scRNAseq dataset (see dropviz.org)
dropviz_dict = {
    "GranularNeuron_Gabra6": 1,
    "PurkinjeNeuron_Pcp2": 2,
    "Interneurons_Pvalb": 3,
    "Interneurons_and_Other_Nnat": 4,
    "Microglia_Macrophage_C1qb": 5,
    "Oligodendrocyte_Polydendrocyte_Tfr_Tnr": 6,
    "BergmannGlia_Gpr37l1": 7,
    "Astrocyte_Gja1": 8,
    "Choroid_Plexus_Ttr": 9,
    "Endothelial_Flt1": 10,
    "Fibroblast-Like_Dcn": 11,
}

# Slide dropviz reference DE genes
markergenes_dict = {
    "GranularNeuron_Gabra6": [
        "Sh3bgr", "Fat2", "Kcnj12", "Bcl2l15", "Reln", "Uncx", "Plk5", "Tmem163", "Grin2a", "Rims3", "Lrrtm3", "Mctp1",
        "Grin2c", "Ipcef1", "Nr4a2", "Sptb"
    ],
    "PurkinjeNeuron_Pcp2": [
        "Arhgef33", "Ppp1r17", "Nrk", "Clmn", "Slc1a6", "Atp2a3", "Nexn", "Cck", "Camk2a", "Ppp1r16b", "Sycp1", "Itpka",
        "RP23-372N19.2", "Trabd2b", "Gm5083", "Cabp7", "Gm14033", "Cacna1g", "Prkcg", "B3gnt5", "Scn4b", "Cep76",
        "Pde5a", "Shank2", "Kcna6", "Tmem255a", "Prmt8", "Fam174b", "Eps8l2", "Stk17b", "Cmya5", "Plxdc1", "Col18a1",
        "Hes3", "Cntnap5b", "Krt25", "Scd3", "Trpc3", "Atrnl1", "Iltifb", "Kcng4", "Tuba8", "A330050F15Rik", "Shisa6",
        "Bcl11a", "Dagla", "Htr1b", "Nell1", "Ppp4r4", "Cacnb2", "Ebf2", "Zfp385c", "Clip4", "Srgap1", "Arhgap32",
        "Plekhd1", "Grik1", "Epha5", "Kcnip1", "Slc35f1", "Car7", "Ptprm", "Large", "Pcsk6", "Robo2", "Adgrl2", "Lhx5",
        "Ptchd4", "Casq2"
    ],
    "Interneurons_Pvalb": [
        "Kit", "Sorcs3", "Gria3", "Tfap2b", "Slc24a3", "B3galt2", "Prkcd", "Whrn", "Ntn1", "Grik3", "Lypd6", "Ar",
        "Socs2", "Penk", "Nrsn2", "Parm1", "Sla", "Grid1", "N28178", "Nav1", "Plch1", "Esrrg", "Frmpd4", "Hpca",
        "Asic2", "Trim67", "Pak3", "Nxph1", "Vstm2l", "Grin2b", "Nos1ap", "Slc32a1", "Adarb2", "Sema3e", "Skor1",
        "Thsd7a", "Lamb1", "Mar-11", "Neurod6", "Cacna2d3", "Hunk", "Megf10", "Plxnc1", "Ret", "Tmem132e", "Cntn4",
        "A830039N20Rik", "Kcnab3", "Steap2", "Ajap1", "Chst1", "Dusp10", "Mgat5", "Epha8", "Hcn1", "Kcng4", "Psd2",
        "Chd5", "Cttnbp2", "Fam84a", "Grin3a", "Phactr2", "Shisa6", "Btbd11", "Gdpd5", "Prdm8", "Shank2", "Pam",
        "Arhgap32", "Csrnp3", "Sipa1l3", "AI504432", "Galnt18", "Lhfpl3", "Prkca", "Xkr4", "2310067B10Rik"
    ],
    "Interneurons_and_Other_Nnat": [
        "Sln", "Sst", "Nrgn", "Slc17a6", "Doc2g", "Dclk3", "Grm2", "Rgs6", "Vgf", "Grm5", "Tpbg", "Lypd1", "Adcy2",
        "Tcf7l2", "Slc6a5", "Fam19a2", "Neurod6", "Samd3", "Zcchc12", "Pax2", "Basp1", "Rbms3", "Edil3", "Rab3b",
        "Nxph4", "Rasgrp1"
    ],
    "Microglia_Macrophage_C1qb": [
        'C1qb', 'Ctss', 'C1qc', 'C1qa', 'Cx3cr1', 'Csf1r', 'Tyrobp', 'Laptm5', 'Siglech', 'Fcer1g',
        'Trem2', 'Lyz2', 'Fcrls', 'P2ry12', 'Aif1', 'Mrc1', 'Ly86', 'Stab1', 'Selplg', 'Cd74', 'Gpr34',
        'Pf4', 'Fcgr3', 'Rnase4', 'Olfml3', 'Cd68', 'Unc93b1', 'Ctsc', 'Mpeg1', 'Rgs10', 'H2-Ab1',
        'F13a1', 'H2-Eb1',
    ],
    "Oligodendrocyte_Polydendrocyte_Tfr_Tnr": [
        "Mag", "Cldn11", "Mal", "Mog", "Ermn", "Olig1", "Ugt8a", "Opalin", "Gjb1", "Pllp", "Tmem88b", "Gpr37",
        "Gm21984", "Serpinb1a", "Tspan2", "Klk6", "Aspa", "Efnb3", "Sox2ot", "Ppp1r14a", "Gsn", "Pex5l", "Anln", "Il33",
        "Litaf", "Edil3", "Hapln2", "Tnfaip6", "Pdlim2", "Sox10", "Car14", "Fa2h", "Gjc2", "Nkx6-2", "Tmem125",
        "2810468N07Rik", "Arsg", "Prr5l", "Trim59", "Olig2", "Tmem63a", "Adamts4", "Tmeff1", "Grb14", "Lpar1",
        "Carhsp1", "Evi2a", "Gstm7", "Pls1", "Rhog", "Gltp", "Psat1", "Galnt6", "Enpp6", "Cd82", "Cers2", "Elovl7",
        "Pcolce2", "Plcl1", "Plekhh1", "Tmem98", "Tmcc3", "Adssl1", "Il1rap", "Itgb4", "Bcas1", "Frmd8",
        "RP23-240E15.3", "Rtkn", "Tmbim1", "Gal3st1", "Insc", "Prr18", "Jam3", "Cpm", "Myrf", "Erbb2ip", "Fgfr2",
        "Enpp4", "Kctd4", "Sh3gl3", "Neat1", "Plin3", "Elovl1", "Ppfibp2"
    ],
    "BergmannGlia_Gpr37l1": [
        "Gdf10", "Id4", "Tlcd1", "Cacng5", "Npy", "Lcat", "Btbd17", "Lgi4", "Kcnj16", "Cyp2j9", "Slc14a1", "Gas1",
        "Cml1", "Luzp2", "Itih3", "Tubb2b", "Hopx", "Cldn10", "Elovl2", "Tnc", "Gpc6", "Mybpc1", "Cthrc1", "Dao", "A2m",
        "Ddah1", "Col9a3", "Sox2", "Cdc42ep4", "Gjc3", "Cpne2", "Fzd1", "Prex1", "Ctxn3", "Gpld1", "Pax3", "Slc7a10",
        "Abi3bp", "Lfng", "Rab34", "Slc25a18", "Cd70", "Paqr6", "F3", "Mgst1", "Cdc42ep1", "Cxcl14", "Msx2", "Shisa9",
        "Omg", "Aldh1l1", "Dpy19l3", "Proca1", "Npas3", "1700084C01Rik", "3110082J24Rik", "Slc12a4", "Slco4a1",
        "Tspan15", "Dbx2", "Fxyd7", "Gnb4", "Pdlim4", "Rftn2", "Cd302", "Prex2", "Smpdl3a", "Bok", "E130114P18Rik",
        "Fam20a", "Gucy1a3", "Mertk", "S100a6", "Sox1", "Syt10", "Tmem198b", "Pmp22", "Scrg1", "0610040J01Rik",
        "AI464131", "Gabrg1", "Hk2", "Lrrc2", "Plekho2", "Rasl11a", "Trib2", "Btd", "Cables1", "Irx5", "Jam2", "Lgr6",
        "Mob3b", "Slc39a12", "Stk32a", "Tom1l1", "Abhd3", "Fgfr3", "Pou3f3", "Etnppl", "Marcksl1", "Gabra4", "Slc27a1",
        "Efnb2", "2310022B05Rik", "Emp2", "Gng12", "Itgb8", "Laptm4b", "Tmem176b", "Adamts1", "Phgdh", "Rarres2",
        "Srebf1", "Cib1", "Pcdh10", "Rdh5", "Tst", "Adgra1", "Efhd1", "Pigs", "Rorb", "Cyp2d22", "Fscn1", "Gng5",
        "Hdac8", "Klhl13", "Lbh", "Mboat2", "Nfe2l2", "Pbxip1", "Sash1", "Acad8", "Eva1a", "Fgfr2", "Hist1h1c", "Naaa",
        "Rgma", "Soat1", "Sod3", "Ctso", "Dusp6", "Emid1", "Klf3", "Notch1", "Pantr1", "Pcdh17", "Rnaset2a", "Slc13a3",
        "Smox", "Srgap1", "St3gal6", "Abhd4", "Ccdc24", "Cpq", "Nebl", "Pou3f2", "Rab31", "Rhoc", "Rhoj", "Sox5",
        "Zfyve21"
    ],
    "Astrocyte_Gja1": [
        "Hhatl", "Cd38", "Cd44", "Cyp26b1", "Efemp1", "Slc6a11", "Gfap", "Epha4", "Adgrg1", "Eva1a"
    ],
    "Choroid_Plexus_Ttr": [
        'Ccdc153', '1500015O10Rik', 'Gm973', 'Rsph1', 'Mia', 'Tmem212', 'Enkur', 'Dynlrb2',
        'Igfbp2', 'Fam183b', 'Ccdc146', 'Prlr', 'Sostdc1', 'Foxj1', 'Cfap126', 'Sntn', 'Kl',
        'F5', 'Kcnj13', 'Ak7', 'Calml4', 'Wdr66', 'Iqca', '1700016K19Rik', 'Folr1', 'Fhad1',
        'Clic6', 'Rbp1', 'Lrriq1', 'Meig1', 'Cfap45', 'Efcab10', 'Rsph4a', 'Mns1', 'Ezr',
        'Efcab1', 'Kcne2', 'Ccnd2', 'Col8a1', 'Tmem72', 'Car12', 'Cdkn1c', 'Prr32',
    ],
    "Endothelial_Flt1": [
        'Ly6c1', 'Ly6a', 'Cldn5', 'Slco1c1', 'Itm2a', 'Slco1a4', 'Flt1', 'Adgrf5', 'Abcb1a', 'Klf2',
        'Cxcl12', 'Srgn', 'Ctla2a', 'Sdpr', 'Ptprb', 'Palmd', 'Adgrl4', 'Ramp2', 'Wfdc1', 'Emcn',
        'Cd34', 'Egfl7', 'Ifitm3', 'Fxyd5', 'Pecam1', '9430020K01Rik', 'Abcg2', 'Nostrin',
        'Ltbp4', 'Kdr', 'Sema3c', 'Pglyrp1', 'Lef1', 'Lmo2', 'Nes', 'Id1', 'Eng', 'Tm4sf1',
        'Anxa3', 'Tek', 'Acvrl1', 'Ahnak', 'Esam', 'Cav1', 'Lsr', 'C130074G19Rik', 'Fn1',
        'Klf4', 'Uaca', 'Slc22a8', 'Erg', 'BC028528', 'Foxq1', 'Clic5', 'Tmem204', 'Tinagl1',
        'Ets1', 'Podxl', 'Cdh5', 'Ccdc141', 'Ctsh', 'Slc40a1', 'Nrp1', 'Grap', 'Rasgrp3',
        'Slfn5', 'Cd93', 'Cmtm8', 'Kank3', 'Mfsd2a', 'Fli1', 'Epas1', 'Hspb1', 'Gkn3', 'Anxa2',
        'Gimap6', 'Csrp2', 'Isg15', 'Icam2', 'Tmem252', 'Ptrf', 'Gbp7', 'Il10rb', 'Psmb8',
        'Slc38a5', 'Edn3', 'Slc39a8', 'Slc7a5', 'Sox17', 'Arpc1b', 'Degs2', 'Grasp', 'Lgals9',
        'Scarb1', 'Thbd', 'Apold1', 'Trim47', 'AW112010', 'Bst2', 'Fcgrt', 'Sp100', 'Tshz2',
        'AU021092', 'Arhgap29', 'Grrp1', 'Itga6', 'Pdgfb', 'Ifitm2', 'Bcam', 'Gbp3', 'Itga1',
        'Lims2', 'Prom1', 'Slc16a2', 'Tagln2', 'Ddc', 'Edn1', 'Fzd6', 'Rsad2', 'Tie1', 'Bvht',
        'Hmgcs2', 'Net1', 'Pde2a', 'Wwtr1', 'Alpl', 'Gm694', 'H2-T23', 'She', 'Slc16a4', 'Tbx3',
        'Tgm2', 'Rgs12', 'St3gal6', '8430408G22Rik', 'Cyyr1', 'Gata2', 'Ifih1', 'Mmrn2', 'Ndnf',
        'Paqr5', 'Serpinb9', 'Col4a2', 'Ceacam1', 'Cp', 'Elk3', 'Elovl7', 'Foxf2', 'Gimap1',
        'Ppfibp1', 'Ly6c2', 'Robo4', 'Xaf1', 'Afap1l1', 'Col4a1', 'Rasip1', 'Slc7a1', 'Clec14a',
        'Fnbp1l', 'Hspa12b', 'St8sia4', 'Tdrp', 'Tgfbr2', 'Tmem140', 'Fas', 'Gm9946', 'Hmcn1',
        'Ifit1', 'Iigp1', 'Mecom', 'Rtp4', 'Tjp1', 'Ushbp1', 'Abhd2', 'Ocln', 'Atp10a', 'Capg',
        'Eogt', 'F11r', 'Ifi35', 'Lcn2', 'Tspo', 'Unc45b', 'Abcc4', 'Kif26a', 'Pir', 'Slco2b1',
        'St6galnac2', 'Cdkn1c', 'Adcy4', 'Ecscr', 'Filip1', 'Gbp2', 'Heg1', 'Serpinb6b', 'Synm',
        'Thsd1', 'Xdh', 'Cav2', 'Isyna1', 'Rhoc', 'Cnn2', 'Klhl5', 'Prss23', 'Vwf', 'Hes1',
        'Lima1', 'Polk', 'Tmem123', 'Vat1', 'B4galt4', 'Lipa', 'Tns1', 'Txnip', 'Irf9',
        'Swap70', 'Cfh', 'Rassf3',
    ],
    "Fibroblast-Like_Dcn": [
        'Vtn', 'Rgs5', 'Acta2', 'Igf2', 'Myl9', 'Crip1', 'Myh11', 'Dcn', 'Tagln', 'Tpm2', 'Higd1b', 'Lmod1',
        'Mylk', 'Rgs4', 'Filip1l', 'Aebp1', 'Mgp', 'Kcnj8', 'Art3', 'Casq2', 'Ndufa4l2', 'Slc6a20a', 'Aspn',
        'Cox4i2', 'Igfbp2', 'Nupr1', 'Col3a1', 'Pdgfrb', 'Cspg4', 'P2ry14', 'Sod3', 'Ifitm1', 'Ptrf', 'Slc7a11',
        'Sncg', 'Bgn', 'Pcolce', 'Mustn1', 'Slc6a13', 'Gm13861', 'Rbpms', 'Myo1b', 'Abcc9', 'Ace2', 'Cfh', 'Cp',
        'Gja4', 'Ogn', 'Perp', 'S1pr3', 'Bcam', 'Spp1', 'Gpx8', 'Col1a1', 'S100a11', 'Itga1', 'Ifitm2', 'Crispld2',
        'Des', 'Atp13a5', 'Rbp4', 'Ano1', 'Arhgdib', 'Olfr558', 'Pln', 'Snhg18', 'Nr2f2',
        'Gpc3', 'Rcn3', 'Cnn2', 'Emp3', 'Nexn', 'Adap2', 'Cd248', 'Col4a1', 'Foxc1', 'Slc22a6', 'Tagln2',
        'Hspb1', 'Enpep', 'Fmod', 'Serping1', 'Cdkn1c', 'Heyl', 'Efemp1', 'Gjb2', 'Colec12', 'Phldb2',
        'Wls', 'Arhgap29', 'Col4a2', 'Il34', 'Nid1', 'Slc13a4', 'Aldh1a2', 'Lum', 'Pde1a', 'Tbx18', 'Tinagl1',
        'Flna', 'Serpinf1', 'Rbp1', 'Lamb2', 'Map3k7cl', 'C1qtnf2', 'Crabp2', 'Anxa2', 'Isyna1',
        'Fbln1', 'Islr', 'Slc13a3',
    ],
}
```

Example 2 (unknown):
```unknown
'''
This script contains all the utility objects (e.g., dictionaries for padding clusters etc)
for the Slideseq dataset.

NOTE that for data analysis we recommend users to define their own references.
'''

# labels for clusters in dropviz scRNAseq dataset (see dropviz.org)
dropviz_dict = {
    "GranularNeuron_Gabra6": 1,
    "PurkinjeNeuron_Pcp2": 2,
    "Interneurons_Pvalb": 3,
    "Interneurons_and_Other_Nnat": 4,
    "Microglia_Macrophage_C1qb": 5,
    "Oligodendrocyte_Polydendrocyte_Tfr_Tnr": 6,
    "BergmannGlia_Gpr37l1": 7,
    "Astrocyte_Gja1": 8,
    "Choroid_Plexus_Ttr": 9,
    "Endothelial_Flt1": 10,
    "Fibroblast-Like_Dcn": 11,
}

# Slide dropviz reference DE genes
markergenes_dict = {
    "GranularNeuron_Gabra6": [
        "Sh3bgr", "Fat2", "Kcnj12", "Bcl2l15", "Reln", "Uncx", "Plk5", "Tmem163", "Grin2a", "Rims3", "Lrrtm3", "Mctp1",
        "Grin2c", "Ipcef1", "Nr4a2", "Sptb"
    ],
    "PurkinjeNeuron_Pcp2": [
        "Arhgef33", "Ppp1r17", "Nrk", "Clmn", "Slc1a6", "Atp2a3", "Nexn", "Cck", "Camk2a", "Ppp1r16b", "Sycp1", "Itpka",
        "RP23-372N19.2", "Trabd2b", "Gm5083", "Cabp7", "Gm14033", "Cacna1g", "Prkcg", "B3gnt5", "Scn4b", "Cep76",
        "Pde5a", "Shank2", "Kcna6", "Tmem255a", "Prmt8", "Fam174b", "Eps8l2", "Stk17b", "Cmya5", "Plxdc1", "Col18a1",
        "Hes3", "Cntnap5b", "Krt25", "Scd3", "Trpc3", "Atrnl1", "Iltifb", "Kcng4", "Tuba8", "A330050F15Rik", "Shisa6",
        "Bcl11a", "Dagla", "Htr1b", "Nell1", "Ppp4r4", "Cacnb2", "Ebf2", "Zfp385c", "Clip4", "Srgap1", "Arhgap32",
        "Plekhd1", "Grik1", "Epha5", "Kcnip1", "Slc35f1", "Car7", "Ptprm", "Large", "Pcsk6", "Robo2", "Adgrl2", "Lhx5",
        "Ptchd4", "Casq2"
    ],
    "Interneurons_Pvalb": [
        "Kit", "Sorcs3", "Gria3", "Tfap2b", "Slc24a3", "B3galt2", "Prkcd", "Whrn", "Ntn1", "Grik3", "Lypd6", "Ar",
        "Socs2", "Penk", "Nrsn2", "Parm1", "Sla", "Grid1", "N28178", "Nav1", "Plch1", "Esrrg", "Frmpd4", "Hpca",
        "Asic2", "Trim67", "Pak3", "Nxph1", "Vstm2l", "Grin2b", "Nos1ap", "Slc32a1", "Adarb2", "Sema3e", "Skor1",
        "Thsd7a", "Lamb1", "Mar-11", "Neurod6", "Cacna2d3", "Hunk", "Megf10", "Plxnc1", "Ret", "Tmem132e", "Cntn4",
        "A830039N20Rik", "Kcnab3", "Steap2", "Ajap1", "Chst1", "Dusp10", "Mgat5", "Epha8", "Hcn1", "Kcng4", "Psd2",
        "Chd5", "Cttnbp2", "Fam84a", "Grin3a", "Phactr2", "Shisa6", "Btbd11", "Gdpd5", "Prdm8", "Shank2", "Pam",
        "Arhgap32", "Csrnp3", "Sipa1l3", "AI504432", "Galnt18", "Lhfpl3", "Prkca", "Xkr4", "2310067B10Rik"
    ],
    "Interneurons_and_Other_Nnat": [
        "Sln", "Sst", "Nrgn", "Slc17a6", "Doc2g", "Dclk3", "Grm2", "Rgs6", "Vgf", "Grm5", "Tpbg", "Lypd1", "Adcy2",
        "Tcf7l2", "Slc6a5", "Fam19a2", "Neurod6", "Samd3", "Zcchc12", "Pax2", "Basp1", "Rbms3", "Edil3", "Rab3b",
        "Nxph4", "Rasgrp1"
    ],
    "Microglia_Macrophage_C1qb": [
        'C1qb', 'Ctss', 'C1qc', 'C1qa', 'Cx3cr1', 'Csf1r', 'Tyrobp', 'Laptm5', 'Siglech', 'Fcer1g',
        'Trem2', 'Lyz2', 'Fcrls', 'P2ry12', 'Aif1', 'Mrc1', 'Ly86', 'Stab1', 'Selplg', 'Cd74', 'Gpr34',
        'Pf4', 'Fcgr3', 'Rnase4', 'Olfml3', 'Cd68', 'Unc93b1', 'Ctsc', 'Mpeg1', 'Rgs10', 'H2-Ab1',
        'F13a1', 'H2-Eb1',
    ],
    "Oligodendrocyte_Polydendrocyte_Tfr_Tnr": [
        "Mag", "Cldn11", "Mal", "Mog", "Ermn", "Olig1", "Ugt8a", "Opalin", "Gjb1", "Pllp", "Tmem88b", "Gpr37",
        "Gm21984", "Serpinb1a", "Tspan2", "Klk6", "Aspa", "Efnb3", "Sox2ot", "Ppp1r14a", "Gsn", "Pex5l", "Anln", "Il33",
        "Litaf", "Edil3", "Hapln2", "Tnfaip6", "Pdlim2", "Sox10", "Car14", "Fa2h", "Gjc2", "Nkx6-2", "Tmem125",
        "2810468N07Rik", "Arsg", "Prr5l", "Trim59", "Olig2", "Tmem63a", "Adamts4", "Tmeff1", "Grb14", "Lpar1",
        "Carhsp1", "Evi2a", "Gstm7", "Pls1", "Rhog", "Gltp", "Psat1", "Galnt6", "Enpp6", "Cd82", "Cers2", "Elovl7",
        "Pcolce2", "Plcl1", "Plekhh1", "Tmem98", "Tmcc3", "Adssl1", "Il1rap", "Itgb4", "Bcas1", "Frmd8",
        "RP23-240E15.3", "Rtkn", "Tmbim1", "Gal3st1", "Insc", "Prr18", "Jam3", "Cpm", "Myrf", "Erbb2ip", "Fgfr2",
        "Enpp4", "Kctd4", "Sh3gl3", "Neat1", "Plin3", "Elovl1", "Ppfibp2"
    ],
    "BergmannGlia_Gpr37l1": [
        "Gdf10", "Id4", "Tlcd1", "Cacng5", "Npy", "Lcat", "Btbd17", "Lgi4", "Kcnj16", "Cyp2j9", "Slc14a1", "Gas1",
        "Cml1", "Luzp2", "Itih3", "Tubb2b", "Hopx", "Cldn10", "Elovl2", "Tnc", "Gpc6", "Mybpc1", "Cthrc1", "Dao", "A2m",
        "Ddah1", "Col9a3", "Sox2", "Cdc42ep4", "Gjc3", "Cpne2", "Fzd1", "Prex1", "Ctxn3", "Gpld1", "Pax3", "Slc7a10",
        "Abi3bp", "Lfng", "Rab34", "Slc25a18", "Cd70", "Paqr6", "F3", "Mgst1", "Cdc42ep1", "Cxcl14", "Msx2", "Shisa9",
        "Omg", "Aldh1l1", "Dpy19l3", "Proca1", "Npas3", "1700084C01Rik", "3110082J24Rik", "Slc12a4", "Slco4a1",
        "Tspan15", "Dbx2", "Fxyd7", "Gnb4", "Pdlim4", "Rftn2", "Cd302", "Prex2", "Smpdl3a", "Bok", "E130114P18Rik",
        "Fam20a", "Gucy1a3", "Mertk", "S100a6", "Sox1", "Syt10", "Tmem198b", "Pmp22", "Scrg1", "0610040J01Rik",
        "AI464131", "Gabrg1", "Hk2", "Lrrc2", "Plekho2", "Rasl11a", "Trib2", "Btd", "Cables1", "Irx5", "Jam2", "Lgr6",
        "Mob3b", "Slc39a12", "Stk32a", "Tom1l1", "Abhd3", "Fgfr3", "Pou3f3", "Etnppl", "Marcksl1", "Gabra4", "Slc27a1",
        "Efnb2", "2310022B05Rik", "Emp2", "Gng12", "Itgb8", "Laptm4b", "Tmem176b", "Adamts1", "Phgdh", "Rarres2",
        "Srebf1", "Cib1", "Pcdh10", "Rdh5", "Tst", "Adgra1", "Efhd1", "Pigs", "Rorb", "Cyp2d22", "Fscn1", "Gng5",
        "Hdac8", "Klhl13", "Lbh", "Mboat2", "Nfe2l2", "Pbxip1", "Sash1", "Acad8", "Eva1a", "Fgfr2", "Hist1h1c", "Naaa",
        "Rgma", "Soat1", "Sod3", "Ctso", "Dusp6", "Emid1", "Klf3", "Notch1", "Pantr1", "Pcdh17", "Rnaset2a", "Slc13a3",
        "Smox", "Srgap1", "St3gal6", "Abhd4", "Ccdc24", "Cpq", "Nebl", "Pou3f2", "Rab31", "Rhoc", "Rhoj", "Sox5",
        "Zfyve21"
    ],
    "Astrocyte_Gja1": [
        "Hhatl", "Cd38", "Cd44", "Cyp26b1", "Efemp1", "Slc6a11", "Gfap", "Epha4", "Adgrg1", "Eva1a"
    ],
    "Choroid_Plexus_Ttr": [
        'Ccdc153', '1500015O10Rik', 'Gm973', 'Rsph1', 'Mia', 'Tmem212', 'Enkur', 'Dynlrb2',
        'Igfbp2', 'Fam183b', 'Ccdc146', 'Prlr', 'Sostdc1', 'Foxj1', 'Cfap126', 'Sntn', 'Kl',
        'F5', 'Kcnj13', 'Ak7', 'Calml4', 'Wdr66', 'Iqca', '1700016K19Rik', 'Folr1', 'Fhad1',
        'Clic6', 'Rbp1', 'Lrriq1', 'Meig1', 'Cfap45', 'Efcab10', 'Rsph4a', 'Mns1', 'Ezr',
        'Efcab1', 'Kcne2', 'Ccnd2', 'Col8a1', 'Tmem72', 'Car12', 'Cdkn1c', 'Prr32',
    ],
    "Endothelial_Flt1": [
        'Ly6c1', 'Ly6a', 'Cldn5', 'Slco1c1', 'Itm2a', 'Slco1a4', 'Flt1', 'Adgrf5', 'Abcb1a', 'Klf2',
        'Cxcl12', 'Srgn', 'Ctla2a', 'Sdpr', 'Ptprb', 'Palmd', 'Adgrl4', 'Ramp2', 'Wfdc1', 'Emcn',
        'Cd34', 'Egfl7', 'Ifitm3', 'Fxyd5', 'Pecam1', '9430020K01Rik', 'Abcg2', 'Nostrin',
        'Ltbp4', 'Kdr', 'Sema3c', 'Pglyrp1', 'Lef1', 'Lmo2', 'Nes', 'Id1', 'Eng', 'Tm4sf1',
        'Anxa3', 'Tek', 'Acvrl1', 'Ahnak', 'Esam', 'Cav1', 'Lsr', 'C130074G19Rik', 'Fn1',
        'Klf4', 'Uaca', 'Slc22a8', 'Erg', 'BC028528', 'Foxq1', 'Clic5', 'Tmem204', 'Tinagl1',
        'Ets1', 'Podxl', 'Cdh5', 'Ccdc141', 'Ctsh', 'Slc40a1', 'Nrp1', 'Grap', 'Rasgrp3',
        'Slfn5', 'Cd93', 'Cmtm8', 'Kank3', 'Mfsd2a', 'Fli1', 'Epas1', 'Hspb1', 'Gkn3', 'Anxa2',
        'Gimap6', 'Csrp2', 'Isg15', 'Icam2', 'Tmem252', 'Ptrf', 'Gbp7', 'Il10rb', 'Psmb8',
        'Slc38a5', 'Edn3', 'Slc39a8', 'Slc7a5', 'Sox17', 'Arpc1b', 'Degs2', 'Grasp', 'Lgals9',
        'Scarb1', 'Thbd', 'Apold1', 'Trim47', 'AW112010', 'Bst2', 'Fcgrt', 'Sp100', 'Tshz2',
        'AU021092', 'Arhgap29', 'Grrp1', 'Itga6', 'Pdgfb', 'Ifitm2', 'Bcam', 'Gbp3', 'Itga1',
        'Lims2', 'Prom1', 'Slc16a2', 'Tagln2', 'Ddc', 'Edn1', 'Fzd6', 'Rsad2', 'Tie1', 'Bvht',
        'Hmgcs2', 'Net1', 'Pde2a', 'Wwtr1', 'Alpl', 'Gm694', 'H2-T23', 'She', 'Slc16a4', 'Tbx3',
        'Tgm2', 'Rgs12', 'St3gal6', '8430408G22Rik', 'Cyyr1', 'Gata2', 'Ifih1', 'Mmrn2', 'Ndnf',
        'Paqr5', 'Serpinb9', 'Col4a2', 'Ceacam1', 'Cp', 'Elk3', 'Elovl7', 'Foxf2', 'Gimap1',
        'Ppfibp1', 'Ly6c2', 'Robo4', 'Xaf1', 'Afap1l1', 'Col4a1', 'Rasip1', 'Slc7a1', 'Clec14a',
        'Fnbp1l', 'Hspa12b', 'St8sia4', 'Tdrp', 'Tgfbr2', 'Tmem140', 'Fas', 'Gm9946', 'Hmcn1',
        'Ifit1', 'Iigp1', 'Mecom', 'Rtp4', 'Tjp1', 'Ushbp1', 'Abhd2', 'Ocln', 'Atp10a', 'Capg',
        'Eogt', 'F11r', 'Ifi35', 'Lcn2', 'Tspo', 'Unc45b', 'Abcc4', 'Kif26a', 'Pir', 'Slco2b1',
        'St6galnac2', 'Cdkn1c', 'Adcy4', 'Ecscr', 'Filip1', 'Gbp2', 'Heg1', 'Serpinb6b', 'Synm',
        'Thsd1', 'Xdh', 'Cav2', 'Isyna1', 'Rhoc', 'Cnn2', 'Klhl5', 'Prss23', 'Vwf', 'Hes1',
        'Lima1', 'Polk', 'Tmem123', 'Vat1', 'B4galt4', 'Lipa', 'Tns1', 'Txnip', 'Irf9',
        'Swap70', 'Cfh', 'Rassf3',
    ],
    "Fibroblast-Like_Dcn": [
        'Vtn', 'Rgs5', 'Acta2', 'Igf2', 'Myl9', 'Crip1', 'Myh11', 'Dcn', 'Tagln', 'Tpm2', 'Higd1b', 'Lmod1',
        'Mylk', 'Rgs4', 'Filip1l', 'Aebp1', 'Mgp', 'Kcnj8', 'Art3', 'Casq2', 'Ndufa4l2', 'Slc6a20a', 'Aspn',
        'Cox4i2', 'Igfbp2', 'Nupr1', 'Col3a1', 'Pdgfrb', 'Cspg4', 'P2ry14', 'Sod3', 'Ifitm1', 'Ptrf', 'Slc7a11',
        'Sncg', 'Bgn', 'Pcolce', 'Mustn1', 'Slc6a13', 'Gm13861', 'Rbpms', 'Myo1b', 'Abcc9', 'Ace2', 'Cfh', 'Cp',
        'Gja4', 'Ogn', 'Perp', 'S1pr3', 'Bcam', 'Spp1', 'Gpx8', 'Col1a1', 'S100a11', 'Itga1', 'Ifitm2', 'Crispld2',
        'Des', 'Atp13a5', 'Rbp4', 'Ano1', 'Arhgdib', 'Olfr558', 'Pln', 'Snhg18', 'Nr2f2',
        'Gpc3', 'Rcn3', 'Cnn2', 'Emp3', 'Nexn', 'Adap2', 'Cd248', 'Col4a1', 'Foxc1', 'Slc22a6', 'Tagln2',
        'Hspb1', 'Enpep', 'Fmod', 'Serping1', 'Cdkn1c', 'Heyl', 'Efemp1', 'Gjb2', 'Colec12', 'Phldb2',
        'Wls', 'Arhgap29', 'Col4a2', 'Il34', 'Nid1', 'Slc13a4', 'Aldh1a2', 'Lum', 'Pde1a', 'Tbx18', 'Tinagl1',
        'Flna', 'Serpinf1', 'Rbp1', 'Lamb2', 'Map3k7cl', 'C1qtnf2', 'Crabp2', 'Anxa2', 'Isyna1',
        'Fbln1', 'Islr', 'Slc13a3',
    ],
}
```

---

## CODEX_B006.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/CODEX_B006.html

**Examples:**

Example 1 (python):
```python
# %%
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %% [markdown]
# ### Analysis for CODEX
# Dataset is publically available here [CODEX correct link](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234713). 
# Download the file `GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv` (a healthy colon HC sample) and arrange it under `data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged`

# %%
file_path = os.path.join("data", "CODEX")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)

# %% [markdown]
# `CODEX` dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via `meta_df['unique_region'] == B008_Trans`

# %%
# See all unique regions availale for clustering
meta_df['unique_region'].unique()

# %%
unique_regions = ["B006_Ascending"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df

# %% [markdown]
# ### Create AnnData object
# The dataset can be split into the `cell-expression matrix` (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under `XCorr` and `YCorr`.

# %%
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
del meta_df
gc.collect()

# %% [markdown]
# ### Pre-process the loaded data
# 1. Normalize the expression by cell count using `sc.pp.normalize_total`
# 2. Add the position array under `adata.obsm['coord_xy']`

# %%
# Normalize
#sc.pp.normalize_total(adata, inplace=True)
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs

# %% [markdown]
# ### Preliminary Analysis
# - Due to the size of this dataset, each sample is divided into 20 FOVs. We first visualize the spatial distribution of all 20 FOVs.
# - Here we can directly cluster the entire dataset (without performing batch clustering).

# %%
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()

# %% [markdown]
# ## Running BANKSY
# Finally we run BANKSY using the following (default) parameters for `cell-typing`:
# - $k_{geom} = 15 $
# -  $\lambda = 0.2$
# - m = 1 (first order azimuthal transform)
# </br>
# 
# From, the BANKSY embeddings, we then
# - Run PCA with 20 PCs
# - Perform Leiden clustering with a resolution parameter of 2.0
# <br>

# %%
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.run_banksy import run_banksy_multiparam
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 8 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]

# %% [markdown]
# ### Initalize the weighted neighbourhood graphs for BANKSY 

# %%
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=False,
                                plt_agf_angles=False,
                                plt_theta=False
                                )


# %% [markdown]
# ## Create BANKSY Matrix

# %%
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Add nonspatial clustering for comparsion
'''
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}
'''
# %% [markdown]
# ### Perform Dimensionality Reduction
# 1. Perform PCA to produce PCA embeddings for Leiden Clustering
# 2. UMAP (just for visualization)

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )

# %% [markdown]
# ## Run Leiden Parition and plot the results

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-spatial-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

Example 2 (python):
```python
# %%
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %% [markdown]
# ### Analysis for CODEX
# Dataset is publically available here [CODEX correct link](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234713). 
# Download the file `GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv` (a healthy colon HC sample) and arrange it under `data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged`

# %%
file_path = os.path.join("data", "CODEX")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)

# %% [markdown]
# `CODEX` dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via `meta_df['unique_region'] == B008_Trans`

# %%
# See all unique regions availale for clustering
meta_df['unique_region'].unique()

# %%
unique_regions = ["B006_Ascending"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df

# %% [markdown]
# ### Create AnnData object
# The dataset can be split into the `cell-expression matrix` (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under `XCorr` and `YCorr`.

# %%
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
del meta_df
gc.collect()

# %% [markdown]
# ### Pre-process the loaded data
# 1. Normalize the expression by cell count using `sc.pp.normalize_total`
# 2. Add the position array under `adata.obsm['coord_xy']`

# %%
# Normalize
#sc.pp.normalize_total(adata, inplace=True)
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs

# %% [markdown]
# ### Preliminary Analysis
# - Due to the size of this dataset, each sample is divided into 20 FOVs. We first visualize the spatial distribution of all 20 FOVs.
# - Here we can directly cluster the entire dataset (without performing batch clustering).

# %%
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()

# %% [markdown]
# ## Running BANKSY
# Finally we run BANKSY using the following (default) parameters for `cell-typing`:
# - $k_{geom} = 15 $
# -  $\lambda = 0.2$
# - m = 1 (first order azimuthal transform)
# </br>
# 
# From, the BANKSY embeddings, we then
# - Run PCA with 20 PCs
# - Perform Leiden clustering with a resolution parameter of 2.0
# <br>

# %%
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.run_banksy import run_banksy_multiparam
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 8 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]

# %% [markdown]
# ### Initalize the weighted neighbourhood graphs for BANKSY 

# %%
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=False,
                                plt_agf_angles=False,
                                plt_theta=False
                                )


# %% [markdown]
# ## Create BANKSY Matrix

# %%
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Add nonspatial clustering for comparsion
'''
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}
'''
# %% [markdown]
# ### Perform Dimensionality Reduction
# 1. Perform PCA to produce PCA embeddings for Leiden Clustering
# 2. UMAP (just for visualization)

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )

# %% [markdown]
# ## Run Leiden Parition and plot the results

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-spatial-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

---

## CODEX_B012_tissue_segmentation

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/CODEX_B012_tissue_segmentation.html

**Contents:**
  - Analysis for CODEX¶
  - Create AnnData object¶
  - Pre-process the loaded data¶
  - Preliminary Analysis¶
- Running BANKSY¶
  - Initalize the weighted neighbourhood graphs for BANKSY¶
- Create BANKSY Matrix¶
  - Perform Dimensionality Reduction¶
- Run Leiden Parition and plot the results¶
  - BANKSY's labels show good agreement with annotated Neighbourhoods¶

CODEX dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via meta_df['unique_region'] == B008_Trans

Finally we run BANKSY using the following (default) parameters for cell-typing:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()
```

Example 2 (unknown):
```unknown
GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv
```

Example 3 (unknown):
```unknown
data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged
```

Example 4 (python):
```python
file_path = os.path.join("data", "CODEX","CODEX_csv_data")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)
```

Example 5 (unknown):
```unknown
meta_df['unique_region'] == B008_Trans
```

Example 6 (unknown):
```unknown
# See all unique regions availale for clustering
meta_df['unique_region'].unique()
```

Example 7 (unknown):
```unknown
unique_regions = ["B012_Ileum", "B012_Right", "B012_Trans"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df
```

Example 8 (unknown):
```unknown
cell-expression matrix
```

Example 9 (python):
```python
right_df =  meta_df.loc[meta_df['unique_region'] == 'B012_Right']
adata = AnnData(X = np.array(right_df.iloc[:, :47]), obs = right_df.iloc[:, 47:])
adata.var_names_make_unique()

gc.collect()
```

Example 10 (python):
```python
adata.obsm['coord_xy']
```

Example 11 (python):
```python
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs
```

Example 12 (unknown):
```unknown
B006_ascending
```

Example 13 (unknown):
```unknown
communities
```

Example 14 (python):
```python
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()
```

Example 15 (unknown):
```unknown
cell-typing
```

Example 16 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = list(np.arange(0.08, 0.1, 0.005))#[0.08]  # clustering resolution for leiden algorithm
max_labels = None # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]
```

Example 17 (python):
```python
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )
```

Example 18 (python):
```python
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
```

Example 19 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )
```

Example 20 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)
```

Example 21 (unknown):
```unknown
results_df[results_df['num_labels']==3]
```

Example 22 (python):
```python
from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    #results_df,
    results_df[results_df['num_labels']==3],
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

Example 23 (python):
```python
# We can access the clusters from banksy using the following command
banksy_spatial_clusters = results_df.labels[results_df.index[0]]
banksy_spatial_clusters.dense
```

Example 24 (python):
```python
from sklearn.metrics import adjusted_rand_score as ari, adjusted_mutual_info_score as ami
from sklearn.metrics import matthews_corrcoef as mcc
def calculate_metrics(cluster_labels, annotated_labels, verbose=True):
    # A custom function to calcualte all metrics
    ari_score  = ari(cluster_labels, annotated_labels)
    ami_score =   ami(cluster_labels, annotated_labels)

    if isinstance(annotated_labels.dtype, pd.CategoricalDtype):
        print("Converting annotations to required 'int' type for computing MCC")
        annotated_labels = annotated_labels.cat.codes

    mcc_score =  mcc(cluster_labels,annotated_labels)
    if verbose:
        print("--- Summarizing metrics ---")
        print(f"ARI: {ari_score:.3f}")
        print(f"AMI: {ami_score:.3f}")
        print(f"MCC: {mcc_score:.3f}")
    return ari_score, ami_score, mcc_score

banksy_ari, banksy_ami, banksy_mcc = calculate_metrics(banksy_spatial_clusters.dense, adata.obs['Tissue Segment'])
#nonspatial_ari, nonspatial_ami, nonspatial_mcc = calculate_metrics(nonspatial_clusters.dense, adata.obs['Community'])
```

---

## CODEX_B012.py

**URL:** http://127.0.0.1:9001/banksy_merged/references/code_html/CODEX_B012.html

**Examples:**

Example 1 (python):
```python
# %%
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %% [markdown]
# ### Analysis for CODEX
# Dataset is publically available here [CODEX correct link](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234713). 
# Download the file `GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv` (a healthy colon HC sample) and arrange it under `data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged`

# %%
file_path = os.path.join("data", "CODEX")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)

# %% [markdown]
# `CODEX` dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via `meta_df['unique_region'] == B008_Trans`

# %%
# See all unique regions availale for clustering
meta_df['unique_region'].unique()

# %%
unique_regions = ["B012_Ileum", "B012_Right", "B012_Trans"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df

# %% [markdown]
# ### Create AnnData object
# The dataset can be split into the `cell-expression matrix` (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under `XCorr` and `YCorr`.

# %%
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
del meta_df
gc.collect()

# %% [markdown]
# ### Pre-process the loaded data
# 1. Normalize the expression by cell count using `sc.pp.normalize_total`
# 2. Add the position array under `adata.obsm['coord_xy']`

# %%
# Normalize
sc.pp.normalize_total(adata, inplace=True)
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs

# %% [markdown]
# ### Preliminary Analysis
# - Due to the size of this dataset, each sample is divided into 20 FOVs. We first visualize the spatial distribution of all 20 FOVs.
# - Here we can directly cluster the entire dataset (without performing batch clustering).

# %%
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()

# %% [markdown]
# ## Running BANKSY
# Finally we run BANKSY using the following (default) parameters for `cell-typing`:
# - $k_{geom} = 15 $
# -  $\lambda = 0.2$
# - m = 1 (first order azimuthal transform)
# </br>
# 
# From, the BANKSY embeddings, we then
# - Run PCA with 20 PCs
# - Perform Leiden clustering with a resolution parameter of 2.0
# <br>

# %%
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.run_banksy import run_banksy_multiparam
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 3 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]

# %% [markdown]
# ### Initalize the weighted neighbourhood graphs for BANKSY 

# %%
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )


# %% [markdown]
# ## Create BANKSY Matrix

# %%
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Add nonspatial clustering for comparsion
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

# %% [markdown]
# ### Perform Dimensionality Reduction
# 1. Perform PCA to produce PCA embeddings for Leiden Clustering
# 2. UMAP (just for visualization)

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )

# %% [markdown]
# ## Run Leiden Parition and plot the results

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

Example 2 (python):
```python
# %%
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()

# %% [markdown]
# ### Analysis for CODEX
# Dataset is publically available here [CODEX correct link](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE234713). 
# Download the file `GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv` (a healthy colon HC sample) and arrange it under `data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged`

# %%
file_path = os.path.join("data", "CODEX")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)

# %% [markdown]
# `CODEX` dataset: This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via `meta_df['unique_region'] == B008_Trans`

# %%
# See all unique regions availale for clustering
meta_df['unique_region'].unique()

# %%
unique_regions = ["B012_Ileum", "B012_Right", "B012_Trans"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df

# %% [markdown]
# ### Create AnnData object
# The dataset can be split into the `cell-expression matrix` (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under `XCorr` and `YCorr`.

# %%
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
del meta_df
gc.collect()

# %% [markdown]
# ### Pre-process the loaded data
# 1. Normalize the expression by cell count using `sc.pp.normalize_total`
# 2. Add the position array under `adata.obsm['coord_xy']`

# %%
# Normalize
sc.pp.normalize_total(adata, inplace=True)
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

adata.obs

# %% [markdown]
# ### Preliminary Analysis
# - Due to the size of this dataset, each sample is divided into 20 FOVs. We first visualize the spatial distribution of all 20 FOVs.
# - Here we can directly cluster the entire dataset (without performing batch clustering).

# %%
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Tissue Segment',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", show = False,size = 5)
plt.show()

# %% [markdown]
# ## Running BANKSY
# Finally we run BANKSY using the following (default) parameters for `cell-typing`:
# - $k_{geom} = 15 $
# -  $\lambda = 0.2$
# - m = 1 (first order azimuthal transform)
# </br>
# 
# From, the BANKSY embeddings, we then
# - Run PCA with 20 PCs
# - Perform Leiden clustering with a resolution parameter of 2.0
# <br>

# %%
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.run_banksy import run_banksy_multiparam
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 3 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]

# %% [markdown]
# ### Initalize the weighted neighbourhood graphs for BANKSY 

# %%
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )


# %% [markdown]
# ## Create BANKSY Matrix

# %%
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Add nonspatial clustering for comparsion
banksy_dict["nonspatial"] = {
    # Here we simply append the nonspatial matrix (adata.X) to obtain the nonspatial clustering results
    0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), }
}

# %% [markdown]
# ### Perform Dimensionality Reduction
# 1. Perform PCA to produce PCA embeddings for Leiden Clustering
# 2. UMAP (just for visualization)

# %%
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )

# %% [markdown]
# ## Run Leiden Parition and plot the results

# %%
from banksy.cluster_methods import run_Leiden_partition

results_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)


from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    results_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
results_df.to_csv(os.path.join(file_path, "Summary.csv"))
```

---

## CODEX_B006_ascending

**URL:** http://127.0.0.1:9001/banksy_merged/references/notebooks_html/CODEX_B006_ascending.html

**Contents:**
  - Analysis for CODEX¶
  - CODEX dataset Analysis¶
    - Access ascending region for patient B006¶
  - Create AnnData object¶
  - Having a feel for the adata object¶
- Running BANKSY¶
  - Initalize the weighted neighbourhood graphs for BANKSY¶
- Create BANKSY Matrix¶
  - Perform Dimensionality Reduction¶
- Run Leiden Parition and plot the results¶
- Perform nonspatial clustering (for comparsion)¶
- Compare similarity between BANKSY clusters and CODEX communities¶
  - Access clustering results from BANKSY in domain segmentation mode using banksy_df.labels[{label_index}]¶
  - Access clustering results from nonspatial clustering in a similar way¶
  - Compare the similarity between clusters from BANKSY vs nonspatial clusters and the annotated communities¶
  - Calculate the similarity between BANKSY labels and annotated communities¶
  - Plot bar chart comparing their similarities¶

This dataset contains samples from all donors. Here, we focus on identifying tissue segments from the transverse segment for donor B008. This can be accessed via meta_df['unique_region'] == B006_Ascending

The dataset can be split into the cell-expression matrix (indexed from columns 1 to 47) and rest of the metadata (indexed from columns 47 onwards) this also including the position of cells under XCorr and YCorr.

Add the position array under adata.obsm['coord_xy']

As a demonstration to identify the communities, we run BANKSY using the following (default) parameters for domain segmentation:

From, the BANKSY embeddings, we then

**Examples:**

Example 1 (python):
```python
# This is the simplified python script that demonstrates how to directly run slide-seq v1 dataset with BANKSY
import os, time, random, gc
import anndata
from anndata import AnnData
import numpy as np
import pandas as pd
import warnings
from banksy_utils.color_lists import spagcn_color
warnings.filterwarnings("ignore")
import scanpy as sc
sc.logging.print_header()
sc.set_figure_params(facecolor="white", figsize=(8, 8))
sc.settings.verbosity = 1  # errors (0), warnings (1), info (2), hints (3)

seed = 0
np.random.seed(seed)
random.seed(seed)
start = time.perf_counter_ns()
```

Example 2 (unknown):
```unknown
GSM7423_09_CODEX_HuBMAP_alldata_Dryad_merged.csv
```

Example 3 (unknown):
```unknown
data/CODEX/23_09_CODEX_HuBMAP_alldata_Dryad_merged
```

Example 4 (python):
```python
file_path = os.path.join("data", "CODEX","CODEX_csv_data")
metadata_file = "23_09_CODEX_HuBMAP_alldata_Dryad_merged.csv"
meta_df = pd.read_csv(os.path.join(file_path, metadata_file), index_col=0)
```

Example 5 (unknown):
```unknown
meta_df['unique_region'] == B006_Ascending
```

Example 6 (unknown):
```unknown
# See all unique regions availale for clustering
meta_df['unique_region'].unique()
```

Example 7 (unknown):
```unknown
unique_regions = ["B006_Ascending"]
meta_df = meta_df.loc[meta_df['unique_region'].isin(unique_regions)]
meta_df
```

Example 8 (unknown):
```unknown
cell-expression matrix
```

Example 9 (python):
```python
adata = AnnData(X = np.array(meta_df.iloc[:, :47]), obs = meta_df.iloc[:, 47:])
adata.var_names_make_unique()
# Just to save RAM
del meta_df
gc.collect()
```

Example 10 (python):
```python
adata.obsm['coord_xy']
```

Example 11 (python):
```python
# Stack coordinate array
coord_keys = ('Xcorr', 'Ycorr', 'coord_xy')
adata.obsm[coord_keys[2]] = np.vstack((adata.obs[coord_keys[0]].values,adata.obs[coord_keys[1]].values)).T

# See the adata.obs for this sample
adata.obs
```

Example 12 (python):
```python
import matplotlib.pyplot as plt
plt.rcParams["figure.figsize"] = (10,10)
cmap = plt.get_cmap('tab20')
sc.pl.scatter(adata, x='Xcorr', y='Ycorr', color='Community',  color_map=cmap, title=f"Tissue segments in region {unique_regions}", size = 5)#show = False, size = 5)
plt.show()
```

Example 13 (unknown):
```unknown
domain segmentation
```

Example 14 (python):
```python
from banksy.main import median_dist_to_nearest_neighbour
from banksy.initialize_banksy import initialize_banksy
from banksy.embed_banksy import generate_banksy_matrix
from banksy.main import concatenate_all

k_geom = 15  # only for fixed type
max_m = 1  # azumithal transform up to kth order
nbr_weight_decay = "scaled_gaussian"  # can also be "reciprocal", "uniform" or "ranked"
resolutions = None  # clustering resolution for leiden algorithm
max_labels = 8 # Number of clusters for tissue segmentation
pca_dims = [20]  # Dimensionality in which PCA reduces to
lambda_list = [0.8]
```

Example 15 (python):
```python
nbrs = median_dist_to_nearest_neighbour(adata, key=coord_keys[2])
banksy_dict = initialize_banksy(adata,
                                coord_keys,
                                k_geom,
                                nbr_weight_decay=nbr_weight_decay,
                                max_m=max_m,
                                plt_edge_hist=False,
                                plt_nbr_weights=True,
                                plt_agf_angles=False,
                                plt_theta=False
                                )
```

Example 16 (python):
```python
banksy_dict, banksy_matrix = generate_banksy_matrix(adata,
                                                    banksy_dict,
                                                    lambda_list,
                                                    max_m)

# Create output folder path if not done so
output_folder = os.path.join(file_path, 'BANKSY-Results')
if not os.path.exists(output_folder):
    os.makedirs(output_folder)
```

Example 17 (python):
```python
from banksy_utils.umap_pca import pca_umap

pca_umap(banksy_dict,
         pca_dims = pca_dims,
         add_umap = True
         )
```

Example 18 (python):
```python
from banksy.cluster_methods import run_Leiden_partition

banksy_df, max_num_labels = run_Leiden_partition(
    banksy_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)

from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map
weights_graph =  banksy_dict['scaled_gaussian']['weights'][1]

plot_results(
    banksy_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
banksy_df.to_csv(os.path.join(file_path, f"CODEX-{unique_regions}_BANKSY.csv"))
```

Example 19 (python):
```python
# Add nonspatial clustering
nonspatial_dict = {"nonspatial" : {0.0: {"adata": concatenate_all([adata.X], 0, adata=adata), } } }

pca_umap(nonspatial_dict, pca_dims = pca_dims, add_umap = True )

from banksy.cluster_methods import run_Leiden_partition

nonspatial_df, max_num_labels = run_Leiden_partition(
    nonspatial_dict,
    resolutions,
    num_nn = 50,
    num_iterations = -1,
    partition_seed = 1234,
    match_labels = True,
    max_labels = max_labels,
)

from banksy.plot_banksy import plot_results

c_map =  'tab20' # specify color map

plot_results(
    nonspatial_df,
    weights_graph,
    c_map,
    match_labels = True,
    coord_keys = coord_keys,
    max_num_labels  =  max_num_labels, 
    save_path = os.path.join(file_path, 'BANKSY-Results'),
    save_fig = False, # Save Spatial Plot Only
    save_fullfig = True, # Save Full Plot
    dataset_name = f"CODEX-{unique_regions}",
    save_labels=True
)
```

Example 20 (python):
```python
from sklearn.metrics import adjusted_rand_score as ari, adjusted_mutual_info_score as ami
from sklearn.metrics import matthews_corrcoef as mcc
# See the visualize the communities that we want to detect
adata.obs['Community']
```

Example 21 (unknown):
```unknown
banksy_df.labels[{label_index}]
```

Example 22 (python):
```python
# We can access the clusters from banksy using the following command
banksy_spatial_clusters = banksy_df.labels[banksy_df.index[0]]
banksy_spatial_clusters.dense
```

Example 23 (python):
```python
# We can access the clusters from banksy using the following command
nonspatial_clusters = nonspatial_df.labels[nonspatial_df.index[0]]
nonspatial_clusters.dense
```

Example 24 (python):
```python
def calculate_metrics(cluster_labels, annotated_labels):
    # A custom function to calcualte all metrics
    ari_score  = ari(cluster_labels, annotated_labels)
    ami_score =   ami(cluster_labels, annotated_labels)

    if isinstance(annotated_labels.dtype, pd.CategoricalDtype):
        print("Converting annotations to required 'int' type for computing MCC")
        annotated_labels = annotated_labels.cat.codes

    mcc_score =  mcc(cluster_labels,annotated_labels )
    return ari_score, ami_score, mcc_score

nonspatial_ari, nonspatial_ami, nonspatial_mcc = calculate_metrics(nonspatial_clusters.dense, adata.obs['Community'])
```

Example 25 (python):
```python
banksy_ari, banksy_ami, banksy_mcc = calculate_metrics(banksy_spatial_clusters.dense, adata.obs['Community'])
```

Example 26 (python):
```python
def bar_plot(metrics, methods):
    ''' Custom function to generate bar chart comparing metrices of labels produced by different methods'''
    fig, ax = plt.subplots(figsize=(8,8),layout='constrained')
    x = np.arange(len(methods))  # the label locations
    width = 0.25  # the width of the bars
    multiplier = 0
    # method is banksy, nonspatial,
    # metric is ari, ami, mcc
    for method, metric  in metrics.items():
        offset = width * multiplier
        print(metric)
        rects = ax.bar(x + offset, metric, width, label=method)
        ax.bar_label(rects, padding=3)
        multiplier += 1

    # Add some text for labels, title and custom x-axis tick labels, etc.
    ax.set_ylabel('Metrices', fontsize=18)
    ax.set_title("Similarity between BANKSY labels and annotated communities", fontsize=20)
    ax.set_xticks(x + width, methods, fontsize=16)
    ax.legend(loc='upper left', fontsize=18)
    fig.show()

### Plot the similarity between BANKSY labels and annotated communities
methods = ('Non-spatial labels', 'BANKSY labels')
metrics = {
    'Adjusted Rand Index' : (nonspatial_ari, banksy_ari),
    'Adjusted Mutual Information': (nonspatial_ami, banksy_ami),
    'Matthew Correlation Coefficient': (nonspatial_mcc,banksy_mcc ),
}
bar_plot(metrics, methods)
```

---
