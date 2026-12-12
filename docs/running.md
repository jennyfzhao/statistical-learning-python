# Running the notebooks

## Environment

From the repository root, using Conda or a compatible environment manager:

```bash
conda env create -f environment.yml
conda activate bf550
python -m ipykernel install --user --name bf550 --display-name "Python (BF550)"
jupyter lab
```

Select **Python (BF550)** as the notebook kernel. An existing environment can be updated with `conda env update -n bf550 -f environment.yml`.

The shared specification retains the original Python 3.13, NumPy >=2.4, pytest 9.0.2, and pytest-bdd 8.1.0 requirements and includes SciPy, pandas, Matplotlib, scikit-learn, and statsmodels. GitHub CLI and access to the university cluster are not needed for the statistical analyses. Package versions without pins are resolved at installation time; this is a portable dependency specification, not an exact historical lockfile.

## Files and working directories

Clone or download the entire repository. Open notebooks from the Jupyter file browser and keep each kernel's working directory set to the folder containing its notebook. For example, `problem-sets/ps08/ps08.ipynb` reads `problem-sets/ps08/data.csv` through the relative path `data.csv`.

Input CSV files are included for PS02–PS10. Local `labcheck.py` compatibility files load the original helper version from `shared/checks/`, so those shared files must remain available. Different CSV files intentionally retain their original locations and names.

The agentic-coding tutorial additionally uses Claude Code for its agent interactions; that external tool and its authentication are separate from the Python environment. Its supporting tutor specification and skill are included alongside the notebook.

## Validation scope

The editorial cleanup preserves executable code cells, execution counts, and saved outputs. Markdown cells now describe the analysis and its discussion. Helper imports and bundled relative data paths have been checked without executing the notebooks. The consolidated environment has not been installed or tested through a full notebook rerun. Historical code comments and check labels may retain original section references.

### PS01 execution check

The completed PS01 notebook was executed end to end during portfolio revision using Python 3.14.6, NumPy 2.4.6, and Matplotlib 3.11.0. Its reproducibility and input-handling assertions passed, and its histogram is saved in the notebook. This check used the available local interpreter rather than a fresh installation of the shared Python 3.13 environment. The other notebooks were not rerun.
