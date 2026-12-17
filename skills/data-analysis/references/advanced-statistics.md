# Advanced statistical inference

Start with the question, target population, estimand, independent sampling units, design, observation window and a minimally meaningful difference. Write down assumptions that identify the estimand before selecting a model. Preserve an analysis plan and record deviations. Keep selection, fitting and validation separate.

| Data problem | Candidate analysis | Check before interpreting |
|---|---|---|
| Repeated sites, patients or clusters | Multilevel model, generalized estimating equations or design-based inference | Number of independent clusters, random slopes, residual dependence and small-sample uncertainty |
| Binary, count or rate outcome | Logistic, Poisson or negative binomial regression with appropriate exposure | Separation, overdispersion, calibration, zero mechanism and scale of the reported contrast |
| Time to an event | Survival curve, proportional hazards or a time-dependent alternative | Time origin, at-risk denominators, censoring, delayed entry, proportionality and competing events |
| Spatial or longitudinal fields | Spatial error model, autoregressive process or smooth trend | Residual dependence, leakage across nearby observations and blocked or rolling validation |
| Many comparisons or features | Prespecified test families, multiplicity control, regularization or partial pooling | Family-wise error versus false discovery rate, selection bias and nested validation |
| Intervention without randomization | Explicit causal graph and justified adjustment, matching, weighting or difference-in-differences | Common support, balance, interference, time ordering, parallel trends and sensitivity to omitted confounders |

## Bayesian and computational checks

Specify a likelihood and defensible priors with units. Simulate prior predictions, inspect multiple chains, effective sample sizes, rank-normalized convergence diagnostics, divergences and posterior predictions for the actual scientific quantities. Challenge conclusions with alternate priors, likelihoods and held-out groups. A well-mixed chain does not establish model adequacy.

For resampling, preserve the independent sampling unit and dependence structure. For permutation tests justify exchangeability. For missing data compare plausible missingness mechanisms, include uncertainty from imputation and test sensitivity to informative missingness. For power or precision simulate the intended design, including clustering, attrition and multiplicity. Separate planning from retrospective interpretation.

## Reporting

Report denominators, effects on interpretable scales, interval type, assumptions, diagnostics, sensitivity, exclusions and a reproducible seed where appropriate. Distinguish a confidence interval, credible interval and prediction interval. Avoid interpreting an imprecise null result as proof of equivalence.

A teaching example has one reading of 10 at site A and three readings of 20 at site B. Equal-site weighting gives 15. Equal-reading weighting gives 17.5. Report which population the estimate represents before choosing a standard error. With only two sites avoid confident population-level inference.
