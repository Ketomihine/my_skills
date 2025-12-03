# Spatialdata - Getting Started

**Pages:** 2

---

## Installation — spatialdata

**URL:** https://spatialdata.scverse.org/en/stable/installation.html

**Contents:**
- Installation
- Contents
- Installation#
- PyPI#
- Visualization and readers#
- Additional dependencies#
- Development version#
  - A note on editable install#
- Conda#
- Docker#

spatialdata requires Python version >= 3.9 to run and the installation time requires a few minutes on a standard desktop computer.

Install spatialdata by running:

The SpatialData ecosystem is designed to work with the following packages:

spatialdata-io: spatialdata readers and converters for common spatial omics technologies.

spatialdata-plot: Static plotting library for spatialdata.

napari-spatialdata: napari plugin for spatialdata.

They can be installed with:

To use the PyTorch dataloader in spatialdata, torch needs to be installed. This can be done with:

To install spatialdata from GitHub, run:

Alternative you can clone the repository (or a fork of it if you are contributing) and do an editable install with:

This is the reccommended way to install the package in case in which you want to contribute to the code. In this case, to subsequently update the package you can use git pull.

If you perform an editable install of spatialdata and then install spatialdata-plot, spatialdata-io or napari-spatialdata, they may automatically override the installation of spatialdata with the version from PyPI.

To check if this happened you can run

if you get a path that contains site-packages, then your editable installation has been overridden and you need to reinstall the package by rerunning pip install -e . in the cloned spatialdata repo.

You can install the spatialdata, spatialdata-io, spatialdata-plot and napari-spatialdata packages from the conda-forge channel using

Update: currently (Feb 2025), due to particular versions being unavailable on conda-forge for some (dependencies of our) dependencies, the latest versions of the packages of the SpatialData ecosystem are not available on conda-forge. We are waiting for the availability to be unlocked. The latest versions are always available via PyPI.

A Dockerfile is available in the repository; the image that can be built from it contains spatialdata (with torch), spatialdata-io and spatialdata-plot (not napari-spatialdata)’; the libaries are installed from PyPI.

To build the image, run:

We also publish images automatically via GitHub Actions; you can see the list of available images here.

Once you have the image name, you can pull and run it with:

An open and universal framework for processing spatial omics data.

**Examples:**

Example 1 (unknown):
```unknown
pip install spatialdata
```

Example 2 (unknown):
```unknown
pip install "spatialdata[extra]"
```

Example 3 (unknown):
```unknown
pip install "spatialdata[torch]"
```

Example 4 (unknown):
```unknown
pip install git+https://github.com/scverse/spatialdata
```

---

## 

**URL:** https://spatialdata.scverse.org/en/stable/_sources/installation.md

---
