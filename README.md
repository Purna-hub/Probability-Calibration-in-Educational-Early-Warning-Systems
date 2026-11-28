# Probability calibration in educational early-warning systems: model-specific benefits and transferability across course presentations

Analysis code for the manuscript of the same name.

One execution of `analysis.ipynb` produces **every** table, figure and number
reported in the paper. Nothing is transcribed by hand: the manuscript is
generated from `results/manuscript_numbers.json`.

## Contents

| Path | What it is |
|---|---|
| `analysis.ipynb` | The complete analysis, executed, with outputs retained |
| `results/` | Every table as CSV, every summary as JSON (written by the notebook) |
| `results/manuscript_numbers.json` | Single manifest of every quantity reported in the paper |
| `results/consistency_checks.csv` | Internal audit run by the final cell; it raises rather than warns |
| `figs/` | Every figure at 300 dpi (written by the notebook) |
| `requirements.txt` | Pinned environment, written by the notebook from the live interpreter |
| `run_analysis.py` | Executes the notebook in place using only pinned packages |
| `verification/` | Script and report checking every number in the paper against the manifest |

There is exactly one version of each result. No superseded outputs are kept
under alternative filenames.

## Data

The Open University Learning Analytics Dataset (OULAD) is **not redistributed
here**. Download it yourself:

1. Go to <https://analyse.kmi.open.ac.uk/open-dataset> and download
   `anonymisedData.zip` (CC BY 4.0).
2. Either leave the zip in the working directory, or extract the seven CSV
   files (`studentInfo.csv`, `studentRegistration.csv`, `studentVle.csv`,
   `vle.csv`, `studentAssessment.csv`, `assessments.csv`, `courses.csv`) into
   a `data/` subdirectory. Step 1 of the notebook searches both.

Cite the dataset as Kuzilek, J., Hlosta, M., & Zdrahal, Z. (2017). Open
University Learning Analytics dataset. *Scientific Data*, 4, 170171.

## Reproducing

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_analysis.py
```

`requirements.txt` pins everything the run needs, including the kernel and
notebook-execution packages, so nothing has to be installed unpinned.
`run_analysis.py` executes the notebook in place using those pinned packages;
it does not depend on a `jupyter` command being on the path.

Runtime is roughly 25-40 minutes on a four-core machine; the dominant costs are
the six-classifier grid with bootstrap inference, the
22-fold leave-one-presentation-out loop, and the
200-draw local-recalibration experiment.

Executed with Python 3.13.18, NumPy 2.4.4, pandas
2.3.3, scikit-learn 1.8.0, SciPy 1.17.1.

## Determinism

A single seed (42) governs the splits, the model fits and the
bootstrap. The local-recalibration experiment seeds each configuration
independently through `numpy.random.SeedSequence`, so the order in which
configurations are iterated cannot change their results. Re-running the
notebook from a clean checkout reproduces every reported value exactly.

## What the notebook computes

- Landmark-aligned cohort construction at week 8, with the
  undated-withdrawal policy as an explicit switch and both settings reported.
- Six classifiers x five post-hoc calibrators, with paired bootstrap
  inference, pre-specified equivalence margins
  (ECE +/-0.01, Brier +/-0.005,
  log-loss +/-0.01) and Holm correction across all
  30 comparisons.
- A pre-decision reliability diagnostic computed on the calibration partition,
  plus a cross-fitted variant in which the half producing the diagnostic is
  disjoint from the half fitting the maps.
- Leave-one-presentation-out evaluation over all 22
  module-presentations.
- Local recalibration on random and chronological prefixes of the held-out
  presentation.
- Student-clustered bootstrap, matched-bin subgroup calibration, landmark
  sweep, outcome-definition sensitivity and a window-overlap audit.

## Citation

See `CITATION.cff`. Please cite the paper rather than the repository alone.

## Licence

MIT (see `LICENSE`). The OULAD dataset is CC BY 4.0 and is not redistributed here.
