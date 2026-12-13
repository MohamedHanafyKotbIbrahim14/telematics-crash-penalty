# Should the penalty for a crash depend on how you drive?

Code and model results for the paper

> Mohamed Hanafy Kotb Ibrahim (2026). *Should the penalty for a crash depend on how you drive? Telematics and the
> no-claim bonus in motor insurance.* Manuscript submitted for publication.

The paper studies a no-claim bonus in which the penalty for a crash depends on a telematics band. Under the rule
"up 1 / up 2", a driver who crashes moves up one level after a year with little harsh braking (the good band) and two
levels after a year with much (the poor band). The model is calibrated to the SHRP 2 naturalistic driving data and is
solved for 400 sets of parameter values, called scenarios. Every result is a change against the traditional rule
(down 1 level after a year without a crash, up 1 level per crash).

## What is here

| File or folder | What it is |
|---|---|
| `P5_crash_penalty_calibrated_v7_4_2.ipynb` | The whole analysis in one notebook: the calibration from the data, the scenarios, the solver of the model, the rules, the tables, the figures and the numbers quoted in the paper. The notebook writes its own helper scripts. It holds no data and no output. |
| `p5_graphical_abstract.py` | Draws the graphical abstract from the numbers file. |
| `results/P5_numbers_for_the_paper.txt` | The numbers quoted in the paper, each block with its place in the paper. |
| `results/tables/` | Results of the model: one row per scenario and rule, and summaries. |
| `results/calibration/` | Aggregate tables estimated from the data: estimates and averages of groups of drivers only. |
| `requirements.txt` | The Python packages that the notebook needs. |

The results are those of the run reported in the paper (notebook version 7.4.2, 13 December 2026).

## The data are not here

The SHRP 2 naturalistic driving data are licensed, and the author does not have permission to share them. They can be
requested from the Virginia Tech Transportation Institute through the InSight website (https://insight.shrp2nds.us)
under a data-use license.

The notebook reads one file, `SHRP2_merged_P4.csv`, which lists the trips of each driver. Its scripts use, among
others, these columns: `Participant_ID`, `Vehicle ID`, `Trip ID`, `Trip Duration`, `Mean Speed`,
`Trip Day Number in Study`, `Study_Month`, `Maximum Deceleration`, `Number of Longitudinal Decels > Threshold`,
`N_events_total`, `N_crashes`, `N_near_crashes`, `N_at_fault_crash`, `Mean_Severity`, `Age_Group` and `Gender`.

Do not add the data file, or the table `P5_v2_outputs/calibration/drivers.csv` that the notebook writes (one row per
driver), to a public copy of this repository. The file `.gitignore` leaves both out.

## How to run the notebook

1. Install Python 3 and the packages: `pip install -r requirements.txt`.
2. Put the notebook and the data file in one folder.
3. Open the notebook in Jupyter and run all cells from top to bottom.

The first code cell holds the settings: `RUN_MODE` (`"pilot"` solves 40 scenarios, `"full"` all 400), `N_WORKERS`
(the number of CPU cores to use) and `NODES` (40 is fast; the paper uses 200). The notebook writes two folders next
to itself: `P5_v2_code/` with the helper scripts and `P5_v2_outputs/` with the results. Solved scenarios are stored,
so a run that is stopped continues where it stopped.

A full run from the start takes 15 hours or more on 12 cores. The run reported in the paper used Python 3.14.5,
NumPy 2.4.5, pandas 3.0.3, SciPy 1.17.1 and Matplotlib 3.10.9.

## Without the data

The tables in `results/tables/` hold the results of the model behind the tables and figures of the paper. For
example, in `P5_full_main_runs.csv`, take the 100 rows with `design` equal to `data` and `rule_code` equal to `g1p2`.
The median of `crash_change_pct` is the change in crashes under up 1 / up 2 in Table 5 of the paper (-2.2%).

The graphical abstract can be drawn from the stored numbers:

    python p5_graphical_abstract.py results/P5_numbers_for_the_paper.txt

## The tables

| Table | Rows |
|---|---|
| `P5_full_main_runs.csv` | One row per scenario and rule: 400 scenarios, 12 rules and variants. |
| `P5_full_main_scenarios.csv` | One row per scenario: its parameter values and the traditional rule. |
| `P5_full_main_summary.csv` | One row per rule: medians and percentiles over the 400 scenarios. |
| `P5_full_main_groups.csv` | The same for sets of scenarios: the 100 data-consistent scenarios, the 300 wide scenarios, and scenarios grouped by the ratio alpha/rho and by the spread in harsh braking. |
| `P5_full_main_pairs.csv` | Two rules compared scenario by scenario: in how many scenarios each has fewer crashes. |
| `P5_full_main_driver_groups_runs.csv`, `P5_full_main_driver_groups.csv` | Results by group of drivers: nearly always in the good band, in between, and nearly always in the poor band. |
| `P5_full_main_cutoff_runs.csv`, `P5_full_main_cutoff_check.csv` | Up 1 / up 2 with other cut-offs between the bands, for the 100 data-consistent scenarios. |

In the column `design`, `data` marks the 100 data-consistent scenarios and `wide` the 300 wide scenarios. A row
with `converged` equal to `False` is left out of every summary.

## The rules

| Code in the tables | Name in the paper | Year without a crash | Year with a crash |
|---|---|---|---|
| `g1p2` | Up 1 / up 2 | down 1 level | up 1 level in the good band, up 2 in the poor band |
| `g1p3` | Up 1 / up 3 | down 1 level | up 1 level in the good band, up 3 in the poor band |
| `g0p2` | No move / up 2 | down 1 level | no move in the good band, up 2 in the poor band |
| `ey_g1p2` | Up 1 / up 2, band every year | down 1 level in the good band, no move in the poor band | up 1 level in the good band, up 2 in the poor band |
| `disc_for_g1p2` | Discount of equal strength | down 1 level | up 1 level; a year in the good band lowers the next year's premium |
| `coin_g1p2` | Control: band at random | as up 1 / up 2 | as up 1 / up 2, with a band that carries no information |
| `g1p2_nocare` | Control: care cannot change the band | as up 1 / up 2 | as up 1 / up 2 |
| `plus2` | Control: up 2 for everyone | down 1 level | up 2 levels |
| `g1p2_luck`, `g0p2_luck` | Up 1 / up 2 and no move / up 2 if all differences in harsh braking between drivers were luck of the year | | |
| `g1p2_earlier`, `g0p2_earlier` | The same two rules in an earlier version of the model; not used in the paper | | |

## Where the paper's tables and figures come from

| In the paper | Source |
|---|---|
| Table 5, Table S2, Figures 3, 4 and S2 | `results/tables/P5_full_main_runs.csv` |
| Figure 5 | `results/tables/P5_full_main_driver_groups_runs.csv` |
| Figure 2 | `results/calibration/P5_braking_by_half_from_SHRP2.csv` |
| Figure S1 | `results/calibration/P5_braking_stability_from_SHRP2.csv` |
| Numbers in the text | `results/P5_numbers_for_the_paper.txt` |

Figure 1 of the paper is a flowchart drawn in LaTeX. The notebook draws the other figures in its step 8 and writes
the numbers file in its step 9. The notebook and the numbers file still name some figures by an earlier numbering:

| File that the notebook writes | Figure in the paper |
|---|---|
| `P5_fig_braking_by_half.pdf` | Figure 2 |
| `P5_fig3_crashes_by_rule.pdf` | Figure 3 |
| `P5_fig4_penalty_or_discount.pdf` | Figure 4 |
| `P5_figS2_who_pays.pdf` | Figure 5 |
| `P5_fig2_stable_share.pdf` | Figure S1 |
| `P5_figS1_band_adds.pdf` | Figure S2 |

## Use of AI

The code was written with the assistance of Claude Fable 5.2 (Anthropic). The author reviewed the code and its results and
takes full responsibility for them.

## Contact

Mohamed Hanafy Kotb Ibrahim, School of Risk and Actuarial Studies, UNSW Business School, UNSW Sydney.
mohamed_hanafy.ibrahim@unsw.edu.au
