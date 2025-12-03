# Archr-Local - Integration

**Pages:** 1

---

## Add Demuxlet Results to ArchR Project

**URL:** http://127.0.0.1:9000/archr_scrape/main/reference_addDemuxletResults.html

**Contents:**
- Add Demuxlet Results to ArchR Project
- Arguments

This function will read in the .best file output from demuxlet and add the doublet classifications into the cellColData for the ArchR Project

An ArchRProject object.

The file path to the .best files created by Demuxlet. There should be one .best file for each sample in the ArchRProject.

The sample names corresponding to the .best files. These must match the sample names present in the ArchRProject.

**Examples:**

Example 1 (unknown):
```unknown
addDemuxletResults.Rd
```

Example 2 (unknown):
```unknown
addDemuxletResults(ArchRProj = NULL, bestFiles = NULL, sampleNames = NULL)
```

Example 3 (r):
```r
addDemuxletResults(ArchRProj = NULL, bestFiles = NULL, sampleNames = NULL)
```

Example 4 (r):
```r
addDemuxletResults(ArchRProj = NULL, bestFiles = NULL, sampleNames = NULL)
```

Example 5 (unknown):
```unknown
ArchRProject
```

Example 6 (unknown):
```unknown
ArchRProject
```

Example 7 (unknown):
```unknown
ArchRProject
```

---
