# Scanpy-Complete - Guide Getting Started

**Pages:** 1

---

## Installation

**URL:** http://127.0.0.1:9090/installation.html

**Contents:**
- Installation
- Contents
- Installation#
- Development Version#
- Docker#
- Troubleshooting#

To use scanpy from another project, install it using your favourite environment manager:

Adding scanpy[leiden] to your dependencies is enough. See below for how to use Scanpy’s Development Version.

If you prefer to exclusively use PyPI run:

After installing installing e.g. Miniconda, run:

Pull Scanpy from PyPI:

If you use Hatch or pip, the extra [leiden] installs two packages that are needed for popular parts of scanpy but aren’t requirements: igraph [Csárdi and Nepusz, 2006] and leiden [Traag et al., 2019]. If you use conda, you should to add these dependencies to your environment individually.

To work with the latest version on GitHub: clone the repository and cd into its root directory.

To use one of the predefined Hatch environments in hatch.toml, run either hatch test [args] or hatch run [env:]command [...args], e.g.:

If you are using pip>=21.3, an editable install can be made:

If you want to let conda handle the installations of dependencies, do:

For instructions on how to work with the code, see the contribution guide.

If you’re using Docker, you can use e.g. the image gcfntnu/scanpy from Docker Hub.

If you get a Permission denied error, never use sudo pip. Instead, use virtual environments or:

Scanpy – Single-Cell Analysis in Python

By Scanpy development team

© Copyright 2025, scverse.

**Examples:**

Example 1 (unknown):
```unknown
scanpy[leiden]
```

Example 2 (unknown):
```unknown
$ pip install 'scanpy[leiden]'
```

Example 3 (unknown):
```unknown
$ conda install -c conda-forge scanpy python-igraph leidenalg
```

Example 4 (unknown):
```unknown
$ pip install scanpy
```

Example 5 (unknown):
```unknown
$ gh repo clone scverse/scanpy
$ cd scanpy
```

Example 6 (unknown):
```unknown
hatch test [args]
```

Example 7 (unknown):
```unknown
hatch run [env:]command [...args]
```

Example 8 (unknown):
```unknown
$ hatch test -p               # run tests in parallel
$ hatch run docs:build        # build docs
$ hatch run towncrier:create  # create changelog entry
```

Example 9 (unknown):
```unknown
$ python -m venv .venv
$ source .venv/bin/activate
$ pip install -e '.[dev,test]'
```

Example 10 (unknown):
```unknown
$ pipx install beni
$ beni pyproject.toml > environment.yml
$ conda env create -f environment.yml
$ conda activate scanpy
$ pip install -e '.[dev,doc,test]'
```

Example 11 (unknown):
```unknown
Permission denied
```

Example 12 (unknown):
```unknown
$ pip install --user scanpy
```

---
