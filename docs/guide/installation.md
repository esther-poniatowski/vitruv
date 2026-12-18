# Installation

## Prerequisites

- Python >= 3.12
- pip
- conda, for the environment of a development clone

## Using pip

The package installs directly from the GitHub repository:

```sh
pip install git+https://github.com/esther-poniatowski/vitruv.git
```

No conda channel provides Vitruv. In a conda environment, install it with the same pip command.

## From Source

1. Clone the repository:

   ```sh
   git clone https://github.com/esther-poniatowski/vitruv.git
   ```

2. Create a dedicated environment and install:

   ```sh
   cd vitruv
   conda env create -f environment.yml
   conda activate vitruv
   ```
