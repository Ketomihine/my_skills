# Scvitools-Complete - Development

**Pages:** 1

---

## Contributing code — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/developer/code.html

**Contents:**
- Contributing code
- Contents
- Contributing code#
- Setting up a development environment#
- Scoping changes#
- Adding code changes#
- Standards and conventions#

This guide is intended for developers who wish to contribute to our codebase. Here’s how to set up a local development environment:

Fork our repository on GitHub

Locally clone your forked repository (replace your-username with your GitHub username):

Add the main repository as a remote:

Install the development dependencies and the package in editable mode into a virtual environment with Python 3.11 - 3.13:

Don’t know how to set up a virtual environment? Check out our installation guide!

(Optional) confirm that the installation was successful:

(Optional) Set up pre-commit git hooks:

This will run pre-commit checks before each commit, including code formatting and linting. Alternatively, you can run the checks manually with:

Before you start working on a new feature or bug fix, we recommend opening an issue (if one does not already exist) to discuss the proposed changes. This will help ensure that your changes are aligned with the project’s goals and that you are not duplicating work.

We don’t guarantee that all changes will be accepted, but we will do our best to provide feedback and guidance on how to improve your contributions.

We only accept code changes that are made through pull requests. To contribute, follow these steps:

Create a new branch for your changes:

Make your changes and commit them:

(Optional) If your changes add a new feature or address an existing bug, we require that you add tests to cover the new code, which should be added under the tests directory.

To run the tests, use:

(Optional) If your changes add a new function or class to the public API, please include docstrings that describe the purpose, usage, and parameters of the new code, and update the API reference (docs/api) accordingly.

Include a description of your changes in the release notes (CHANGELOG.md). If you are unsure where to place your changes, please ask in the pull request.

Push your changes to your fork:

Open a pull request on the main repository. Make sure to include a detailed description of your changes in the body and reference any related issues.

We use ruff for formatting and linting Python files, which closely mirrors the Black code style.

We use Prettier for formatting YAML files.

We use Mdformat and markdownlint for formatting and linting Markdown files.

We use the numpydoc style for docstrings. All public functions and classes must have a docstring that describes their purpose, usage, and parameters.

Although not all parts of our codebase are type-annotated yet, we recommend that all new code be annotated with type hints according to the PEP 484 and PEP 526 guidelines.

We generally don’t commit data files, except if they are small and necessary for testing. This will be assessed on a case-by-case basis.

Starting from version 1.2, we format commits into the main branch according to Conventional Commits. Don’t worry if you’re not familiar with this convention as a maintainer will format any commits before merging into the main branch. For more details, see our maintenance guide.

Starting with version 0.20, we follow the Keep a Changelog convention for CHANGELOG.md

We version our releases according to Semantic Versioning.

Developer documentation

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
your-username
```

Example 2 (unknown):
```unknown
git clone https://github.com/{your-username}/scvi-tools.git
# or with SSH
git clone git@github.com:{your-username}/scvi-tools.git

cd scvi-tools
```

Example 3 (unknown):
```unknown
git remote add upstream https://github.com/scverse/scvi-tools.git
```

Example 4 (unknown):
```unknown
pip install -e ".[dev]"
# or with uv
uv pip install -e ".[dev]"
```

Example 5 (unknown):
```unknown
pip show scvi-tools
```

Example 6 (unknown):
```unknown
pre-commit install
```

Example 7 (unknown):
```unknown
pre-commit  # check modified files
# or
pre-commit run --all  # check all files
```

Example 8 (unknown):
```unknown
git checkout -b my-change
```

Example 9 (unknown):
```unknown
git add .
git commit -m "My change"
```

Example 10 (unknown):
```unknown
pytest  # run all tests
# or
pytest tests/test_my_change.py  # run tests in a specific file
# or
pytest tests/test_my_change.py::test_my_change  # run a specific test
```

Example 11 (unknown):
```unknown
CHANGELOG.md
```

Example 12 (unknown):
```unknown
git push origin my-change
```

Example 13 (unknown):
```unknown
CHANGELOG.md
```

---
