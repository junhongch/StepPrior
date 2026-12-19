# Evaluation protocol

Use the reference labels only after the model has answered. The tools below score your predictions. The [project overview](https://github.com/junhongch/StepPrior#-evaluation) reports selected aggregate results.

## Disputes

Use the 365 pairs with `strict=true`. Present the claim, its local context and the version-matched prior text from a lawful local copy. Hide the reviewer statement, labels and selected passages. Use three-class macro-F1. Joint success requires a correct label and a separately supported explanation. The 40 groups marked `strict_all_partial` include 86 eligible pairs. For each group, present all eligible prior texts. Count an overclaim if any one prior receives credit for the entire claim.

For the complementary-coverage audit, extract core elements once per claim before exposing the prior papers. Two assessors independently attach excerpts to supported elements, with a third adjudicating disagreements. Compare the size of the union with the largest individual set. Report added coverage, no gain and unresolved groups. A complete union alone does not show that any one paper connects the steps.

## Controlled probes

Always separate validation and test by source. Mask probe kind, IDs, source counts and construction metadata from prompts. For a composition, put the two sources among four similar same-domain distractors and use a fixed shuffled order. Reversed pairs share their pool and order. Score correct recovery of both sources and the stricter assignment of both roles. For 1,473 eligible test trims, shuffle the kept and omitted descriptions, then score retained-component recall and the rate of restored omissions per item.

For 747 paraphrases, ask if the source supports the entire claim. Repeat this question on 439 composition links involving 333 shared sources. The matched score requires both decisions to be correct. Average per source first. For direct selection, use the correct abstract for the assigned problem or method of each of 634 compositions. Measure cumulative Hit@1 and Hit@3 over 1,268 queries. Map reference spans to sentence IDs locally and inspect cases in which another passage might also support the step.

## External evaluation

Use identical proposal text, candidate order, instructions and decision budget. Compare a direct checker (A), four RINoBench training examples (B), one dispute and one of each type of StepPrior probe (C), a generic evidence selector (D) and the same selector adapted on verified StepPrior links (E). D and E share the evidence format and verifier, use no historical examples and select at most three sentences per step and paper. Exclude all held-out papers, versions and near duplicates from training and demonstrations.

Use all five conditions on [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker). Compare E against D for the effect of selector training, E against A for the full workflow, C against B for example source and C against A for adding examples. Resample ideas by reference class, retaining all systems and conditions for each idea in the same bootstrap draw. Report balanced accuracy and the rate of explanations that pass all four checks: attribution, quote location, specific comparison and inference within evidence. Also score decisions jointly with explanations. A second reader sees one explanation without the verdict, given fixed papers, under A, D and E.

Use A, D and E for [RINoBench](https://github.com/TimSchopf/RINoBench) grade error and [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) F1 and Verified F1. Only score labeled dimensions where both abstracts are available. Verified F1 retains the original denominator, crediting only verified true positives. External datasets and models are not redistributed.

## Running the companion code

Run `python stepprior.py PATH ACTION --predictions FILE.jsonl`. Scores use the 0 to 1 scale. Report percentages in tables. The scoring functions reject missing or repeated prediction IDs.

| ACTION | One row of input |
|---|---|
| disputes | `pair_id`, `label` (one of the three labels or `invalid`), optional independent Boolean `verified` for all rows. Missing verification leaves the joint metric null. |
| coverage | `probe_id`, `source_id`, `full` (Boolean or null for an invalid response). All 747 paraphrases and 439 held-out links are required. |
| hits | `probe_id`, `role` (problem or method), `ranked_ids` and `reference_ids`. Supply the reference IDs from a frozen independent alignment, outside the model prompt. Use an empty ranking for a failed response. |

The companion covers mechanical score calculations only. Semantic checks, training, sentence alignment, full-text acquisition and the external runs require separate inputs. The package does not include per-item model predictions or trained selector weights.
