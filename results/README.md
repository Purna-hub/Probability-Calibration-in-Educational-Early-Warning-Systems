# Results index

Every file here is written by one execution of `analysis.ipynb`.
There is exactly one version of each result.

## Start here

| File | What it is |
|---|---|
| `manuscript_numbers.json` | Every quantity reported in the paper, in one manifest. The manuscript is generated from this file. |
| `consistency_checks.csv` | Internal audit run by the final cell of the notebook; it raises rather than warns. |
| `summary.txt` | Headline numbers in plain text. |

## All files

| File | Rows | Columns |
|---|---|---|
| `analysis_summary.json` | - | version, landmark_week, seed, n_boot, ece_bins, primary_model |
| `calibration.csv` | 6 | Probability, Brier [95% CI], Log-loss, ECE [95% CI], MCE, REL, +2 more |
| `calibration_grid_and_remedy.json` | - | margins, equivalence_primary, diagnostic_calibration_partition, diagnostic_agreement, diagnostic_crossfit, grid_full |
| `capacity.csv` | 24 | Probability, Capacity, Contacted, Withdrawals caught, PPV, Recall, +2 more |
| `classifiers.csv` | 6 | Model, AUC [95% CI], PR-AUC [95% CI], Brier, Log-loss, DeLong p |
| `clustered_bootstrap.csv` | 5 | Metric, Point, Registration bootstrap, Width (reg.), Student-clustered bootstrap, Width (clustered), +1 more |
| `clustered_grid_stats.json` | - | n_comparisons, superior_registration, superior_clustered, agree, lost, gained |
| `cox.csv` | 64 | covariate, coef, HR, HR lo, HR hi, z, +1 more |
| `diagnostic_agreement.csv` | 6 | Classifier, Diagnostic decision, Calibrators superior on test (Holm), Calibration helped on test, Decision correct |
| `diagnostic_calibration_partition.csv` | 6 | Classifier, Partition, n, REL, Brier (binned), REL % of binned Brier, +4 more |
| `diagnostic_crossfit.csv` | 6 | Classifier, REL % of binned Brier (half A), Z (half A), p (half A), p (half A, fmt), Diagnostic decision, +5 more |
| `ece_bins.csv` | 4 | Bins, Uncalibrated, Platt, Isotonic, Beta, Temperature, +1 more |
| `equivalence.csv` | 5 | Calibrator, dECE, 90% CI (ECE), TOST p (ECE), ECE verdict, dBrier, +5 more |
| `equivalence_full.json` | - | Platt, Isotonic, Beta, Temperature, Venn-Abers |
| `fail_sensitivity.csv` | 3 | Definition, Cohort, Test n, Base rate, AUC, Brier, +6 more |
| `grid_ece.csv` | 6 | Classifier, Uncalibrated, Platt, Isotonic, Beta, Temperature, +2 more |
| `grid_full.csv` | 36 | Classifier, Calibrator, AUC, Brier, Brier (binned), LogLoss, +6 more |
| `grid_tests_clustered.csv` | 30 | Classifier, Calibrator, dECE, 95% CI, z, p_raw, +5 more |
| `grid_tests_holm.csv` | 30 | Classifier, Calibrator, dECE, 90% CI, z, p_raw, +9 more |
| `landmark_dece.csv` | 25 | Landmark, Calibrator, dECE, 95% CI, Verdict |
| `landmark_sweep.csv` | 5 | Landmark, Cohort, Test n, Base rate, AUC, ECE Uncalibrated, +5 more |
| `local_chronological_stats.json` | - | calibrator, prefix, ece, untreated, reduction, n_reducing |
| `local_recalibration_chronological.csv` | 15 | Prefix, Calibrator, Eval n, ECE untreated, ECE local refit, ECE reduction, +1 more |
| `local_recalibration_retrospective.csv` | 15 | Prefix, Calibrator, Draws retained, Presentations, Eval n, ECE untreated, +4 more |
| `local_recalibration_skips.csv` | 147 | Prefix, Draw, Presentation, Reason |
| `local_recalibration_stats.json` | - | n_draws, draws_retained, presentations, n_skips, lowest_mean, prespecified |
| `lopo.csv` | 22 | Presentation, n, Events, Students, Students in training, Students in calibration, +19 more |
| `lopo_stats.json` | - | n_presentations, median_ece, iqr, minmax, n_above_005, n_above_010 |
| `lopo_strict.csv` | 22 | Presentation, n, Events, Train n, Calib n, AUC, +4 more |
| `lopo_strict_stats.json` | - | n, median_ece, median_ece_primary, median_auc, median_auc_primary, n_above_005 |
| `lopo_variants.csv` | 132 | Presentation, Variant, ECE |
| `manuscript_numbers.json` | - | provenance, cohort, primary, classifiers, calibration, paired_bootstrap |
| `missing_date_sensitivity.csv` | 2 | Policy, Cohort n, Students, Events, Event rate, Undated retained, +10 more |
| `outcome_resolution.csv` | 6 | Calibration date (day), Weeks from start, Resolved withdrawals, Resolved completions, Total resolved, Both classes present, +1 more |
| `overlap_audit.csv` | 2 | design, cohort, test_n, base, auc, brier, +1 more |
| `paired_bootstrap.csv` | 5 | Calibrator, dECE [95% CI], dBrier [95% CI], dLog-loss [95% CI], Verdict (ECE) |
| `per_presentation.csv` | 5 | Held-out presentation, n, Observed rate, Mean predicted, ECE (5 bins), Reliability (REL) |
| `presentation_calendar.csv` | 22 | Presentation, Opens, Closes, Length (days) |
| `risk_bands_all_variants.csv` | 18 | Probability, Band, n, Share, Events, Rate [95% CI], +1 more |
| `schoenfeld.csv` | 64 | Unnamed: 0, test_statistic, p, -log2(p) |
| `sequential_rolling_origin.csv` | 13 | Target, Opens, Source (resolved), Train presentations, Train n, Source n, +14 more |
| `sequential_skipped.csv` | 9 | Target, Opens, Reason |
| `sequential_stats.json` | - | n_pairs, n_skipped, prespecified, n_improved_prespecified, n_improved_oracle, median_untreated |
| `split_schemes.csv` | 3 | Split, Test n, Base rate, AUC, PR-AUC, Brier, +8 more |
| `subgroup_binning.csv` | 2 | Bins, Cohort ECE, Cohort 95% CI, Cohort n, IMD 0-10% ECE, IMD 0-10% 95% CI, +3 more |
| `subgroup_stats.json` | - | target, n, events, observed, predicted, observed_ci |
| `subgroups.csv` | 17 | Attribute, Level, n, Observed, Predicted, ECE [95% CI], +1 more |
| `summary.txt` | - | - |
| `thresholds.csv` | 6 | Threshold, Alerts, Alert rate, Sensitivity, Specificity, PPV, +2 more |

## Figures

| File | Appears as |
|---|---|
| `figs/f10_local_recalibration.png` | Per-presentation reliability and local refit |
| `figs/f1_roc_pr.png` | ROC and precision-recall curves |
| `figs/f2_reliability_six.png` | Reliability diagrams, six probability variants |
| `figs/f3_delta_ece.png` | Paired bootstrap change in ECE |
| `figs/f4_decision_curve.png` | Decision-curve analysis |
| `figs/f5_capacity.png` | Capacity-constrained alerting |
| `figs/f6_bands_km.png` | Risk bands and Kaplan-Meier retention |
| `figs/f7_sweep_overlap.png` | Landmark sweep and window-overlap audit |
| `figs/f8_lopo_22.png` | Leave-one-presentation-out calibration error |
| `figs/f9_reliability_vs_benefit.png` | Benefit against pre-decision reliability |
