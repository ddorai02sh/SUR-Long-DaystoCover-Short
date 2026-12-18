# Sources and editorial scope

## Supplied final documents

- reports/Strategy_Report.pdf: final strategy report, 26 pages.
- reports/Final_Presentation.pdf: final slide deck in PDF form, 33 pages.

File names were cleaned without changing document bytes, original language, contact details or metadata. SHA256 equality with the supplied files was verified. Their cover images are first-page renderings, not rewritten documents.

## Shared engine

4_code/strategy_v8.py and 4_code/build_processed_data.py are unchanged copies of the previously supplied shared research code. Legacy Korean comments and source-file names are preserved to avoid silently changing behavior.

## Aggregate results

- weighting_comparison.csv copies the existing aggregate summary; decimals are formatted as percentages in the presentation.
- results/archive/ retains original fund-level return, capacity and exposure snapshots.
- monthly_returns.csv, monthly_costs.csv, capacity_estimates.csv and exposure.csv normalize those snapshots for review.
- attribution_comparison.csv, control_trials.csv, signal_exposure.csv, matching_summary.csv and regression_checks.csv come from the previous retrospective matched-control experiment.
- experiment_metadata.json and reproduction_audit.json record that earlier experiment, not a newly dated one.
- parameter_sensitivity.csv, blend_sensitivity.csv, anchored_comparison.csv and signal_quintiles.csv are English-normalized archived diagnostics.
- diagnostic_provenance.json contains source hashes and counts: 44 parameter rows, 11 blend pairs and 66 anchored variants.

Generic Cxx IDs follow the original anchored table's row order; reference variants retain descriptive labels. No licensed security-level price, EPS or short-interest panel is included.

## Benchmark

The TR series was reconstructed from historical constituents, dividend-adjusted prices and capitalization. It is not an official KOSPI200 TR download; construction and weighting differences can matter.

## New presentation

The English narrative, figures, notebook walkthroughs and artifact checks are new portfolio presentation tools based on supplied local outputs. A team member's separate public archive is acknowledged as another presentation of the shared research; its README and figures were not copied.

Seohyun Jang maintains this edition. Team authorship is retained, and unverified individual contribution percentages are not invented. AI tools assisted with presentation and tooling.

## Supporting PDFs

research_brief.pdf is a four-page summary of the reviewed aggregate results. team_report_en.pdf is an earlier English translation with contact details and old author metadata removed. That archival translation may contain older figures and conventions. The supplied final Korean documents are separate, unchanged artifacts.

The original report's macro narrative was not revalidated in this editorial update. No new security-level backtest, control generation or sensitivity simulation was run; the saved-result review, arithmetic tests and visualizations were rerun.

## Rights

No open-source redistribution license has been assigned without the joint rights holders' agreement. Team and vendor permissions govern public distribution.
