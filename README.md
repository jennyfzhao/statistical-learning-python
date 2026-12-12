# Statistical Learning with Python

Python notebooks exploring statistical inference and predictive modeling through biological examples, from allele frequencies and ancient DNA to gene panels, clinical classification, and age-associated methylation.

**Author:** Jenny Zhao, revised from Boston University's BF550 course

**Tools:** NumPy · SciPy · pandas · Matplotlib · scikit-learn · statsmodels

## Analysis notebooks

| Notebook | Focus |
| --- | --- |
| [PS01](problem-sets/ps01/ps01.ipynb) | Simulation foundations and study design |
| [PS02](problem-sets/ps02/ps02.ipynb) | Estimating bitter-tasting allele frequency |
| [PS03](problem-sets/ps03/ps03.ipynb) | Null distributions and discovery reliability |
| [PS04](problem-sets/ps04/ps04.ipynb) | Population structure and null-model calibration |
| [PS05](problem-sets/ps05/ps05.ipynb) | Estimating ancient DNA mixture fractions |
| [PS06](problem-sets/ps06/ps06.ipynb) | Classifying transplant states from methylation |
| [PS07](problem-sets/ps07/ps07.ipynb) | Evaluating a gene-panel classifier |
| [PS08](problem-sets/ps08/ps08.ipynb) | Feature selection and generalization |
| [PS09](problem-sets/ps09/ps09.ipynb) | Tree-based clinical classification |
| [PS10](problem-sets/ps10/ps10.ipynb) | Age-associated methylation and batch effects |

## Supporting notebooks

| Folder | Focus |
| --- | --- |
| [Unit 01](units/unit01/) | Python fundamentals and testing |
| [Unit 02](units/unit02/) | Arrays, simulation, and p-values |
| [Unit 03](units/unit03/) | Random draws and hierarchical simulation |
| [Unit 04](units/unit04/) | Boolean masks and read filtering |
| [Unit 05](units/unit05/) | Dictionaries and log probabilities |
| [Unit 06](units/unit06/) | Array operations and classification metrics |
| [Unit 07](units/unit07/) | Data splitting, cross-validation, and permutation tests |
| [Unit 10](units/unit10/) | Logistic and negative binomial regression |
| [Unit 11](units/unit11/) | Principal component analysis |
| [Unit 12](units/unit12/) | Clustering |
| [scikit-learn](tutorials/scikit-learn/) | Estimator interfaces and cross-validation |
| [statsmodels](tutorials/statsmodels/) | Linear regression and model formulas |
| [agentic-coding](tutorials/agentic-coding/) | Agentic coding and tutor design |

## Start here

PS08 examines feature selection and generalization, PS09 compares tree-based classifiers and feature importance, and PS10 evaluates age associations with batch adjustment and interactions. Supporting PCA and clustering notebooks explore scaling, validation, and misleading structure in simulated data.

## Running the notebooks

One [Conda environment](environment.yml) covers the Python dependencies. Data tables remain beside their notebooks, and shared checking utilities live in [`shared/checks/`](shared/checks/). See [setup and execution](docs/running.md) for commands and working-directory details.

## Background

Developed during Boston University BF550. [Source repositories](docs/sources.md) and their commit histories are preserved. Notebook prose is organized into methods, implementation, validation, and discussion. Executable code and saved outputs are preserved; PS01 provides completed simulation foundations and study-design notes.
