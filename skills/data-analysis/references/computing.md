# Reproducible computing and graphs

Read the user's existing language, project conventions and dependency lock. Identify inputs, units, data types, missing values, locale and time zone before selecting an engine.

| Environment | Intake and analysis | Write and verify |
|---|---|---|
| Python | Inspect modules or notebooks before execution. Use csv or pandas with explicit dtypes and NA policy. Check aggregation with a hand worked case. | Keep functions importable. Write tables, labeled charts and tested scripts. Record interpreter and package versions. |
| R | Inspect scripts, R Markdown or Quarto. Use read.csv with explicit missing markers, inspect factors, fit the appropriate model and check residuals. | Save tables and figures via write.csv and a graphics device or ggplot2. Record sessionInfo, contrast coding and random seed. |
| MATLAB | Inspect .m files and variable names, classes and dimensions in authorized MAT files. Use readtable for mixed data, verify column orientation and one-based indexing. | Use functions, tables, writetable, tiledlayout and exportgraphics when supported. Include assertions, release and toolbox requirements. Do not launch a paid runtime without authorization. |
| Excel | Inspect sheet relationships, formulas, data validation, filters and cached outputs. Check 1900 versus 1904 date systems and percentage units. | Preserve input rows. Create a calculation sheet with formulas and a summary with editable charts. Independently verify totals and reopen after recalculation. State when cached values remain unverified. |

## Graphs and parallel analysis

Choose plots by question. Compare raw marks with aggregates, label axes, units, intervals and group sizes, distinguish missing intervals from zeros and include accessible alternatives. Export both source values and an editable or vector version when feasible. For network graphs define node and edge IDs, direction, weighting, self-loops and disconnected components. Validate counts and a small path by hand before interpreting centrality.

Start with serial computation. Partition independent groups, keep paired units together, and combine sums and counts for weighted means. Compare results under shuffled input and worker counts. Set independent reproducible random streams by partition. Use Python process pools for independent CPU tasks, R parallel clusters with guaranteed shutdown or MATLAB parfor with independent iterations when available. Benchmark startup, transfer, runtime, memory and numerical tolerance. Do not claim speedup without measurements.

For a shared check use values 1, 2, missing and 6. The nonmissing count is 3, sum 9 and mean 3. Verify the same missingness policy in every environment before comparing results.
