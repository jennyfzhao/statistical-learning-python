# Study design: estimating a bitter-tasting allele frequency

These project notes were completed during portfolio revision with AI assistance. They describe the model used in the companion PS02 analysis rather than a historical record of a pre-analysis plan.

## Biological setting

The teaching example records 68 tasters among 100 students after exposure to a PTC strip. Perception is associated with variation in TAS2R38. The simplified model collapses variation into a dominant bitter-tasting allele, T, and an alternative allele, t. One T copy is sufficient for taster status.

## Model and estimand

The estimand is the frequency p of T in the population represented by the sampled individuals. Each individual receives two independent allele draws with probability p of T. The modeled taster probability is therefore 1 − (1 − p)². Independence of the two draws represents a random-pairing assumption; it need not hold in a structured population.

The classroom sample is not a random population sample. The result should be interpreted within the example, without treating it as an estimate for all ancestries or geographic populations. The model also simplifies the relationship between genotype and reported taste and omits strip-batch effects.

## Computational approach

The companion analysis samples two alleles per individual, converts them to taster status, and counts tasters in a simulated class. Repeating this procedure at each candidate allele frequency estimates how often simulated counts fall near the observed count. The acceptance tolerance is a modeling choice, so PS02 compares multiple tolerances.

The compatibility curve describes simulation-based support under that tolerance rule. An accepted range from this procedure is not automatically a calibrated confidence or credible interval. The analytic inverse, p = 1 − sqrt(1 − 0.68), is about 0.434 under the same simplified model and provides a useful comparison with the grid search.

## Validation

At p = 0, simulated individuals have no T copies and no tasters. At p = 1, every individual is a taster. For intermediate p, the expected taster proportion is 2p − p², which is at least p. A fresh generator with the same seed should reproduce the same simulated sequence. Function checks validate implementation details; they do not establish the suitability of the biological model.

## Interpretation and limitations

Four ambiguous reports were ultimately counted as tasters in the example. Reclassifying them changes the observed count and can change the inferred allele frequency. Population structure, ancestry-dependent variation, incomplete correspondence between genotype and taste, and systematic reporting or strip effects could shift the estimate even when every computational check passes.

## Related notebooks

- [Simulation foundations](ps01.ipynb)
- [Allele-frequency estimation](../ps02/ps02.ipynb)
