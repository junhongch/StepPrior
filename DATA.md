# Data dictionary

Version 2.0.0-rc.1. Each view is UTF-8 JSON Lines. `index.json` lists the relative paths and expected row counts. The companion version inventory is gzip-compressed. IDs are strings, dates use the original precision, and an empty ID or URL means unavailable or inapplicable. Lists are ordered unless stated otherwise.

## Disputes

The split name is `evaluation`. A pair is one claim and one identified precedent. Several pairs can share the same review passage, target or claim.

| Configuration | Key | Content |
|---|---|---|
| disputes | pair_id | claim_id, claim_text and claim_context. Attach the authorized source text separately. |
| dispute_index | pair_id | Group and candidate IDs, channel, field, target and prior titles, bibliographic IDs, links, cutoff, date precision, flags and content hashes. |
| dispute_keys | pair_id | Machine label, original judge labels when present and arbitration status. |
| objections | pair_id | Short reviewer passage. Withhold during prediction. |
| quotes | pair_id, quote_index | Evidence excerpt, source location, cached match rule and a pair-local element_id when recorded. |
| elements | pair_id, element_id | Core or setting element and text. Element numbers are not aligned across papers. |
| claim_groups | claim_id | All pair IDs, strict subset, discipline, multiple-prior status and the 40-group audit flag. |
| candidates | candidate_id | 14,267 screened passage pointers. 435 of these yield retained pairs. The remaining pointers are unlabeled. |

The 611 pairs cover 475 claim units, 423 manuscripts and 593 prior works. Four original identifiers carry distinct text variants. There are 443 full-text and 168 abstract-only pairs. The three labels are `full_disclosure`, `partial_overlap` and `not_covering`. A negative label says that the supplied material does not establish coverage.

`prior_version_id` identifies the cited version. `evidence_version_id` identifies the version actually used. The IDs differ in 82 pairs. `t_cut` is the target cutoff. `before` means the latest possible date is earlier. `indeterminate` straddles the cutoff, `unknown` lacks a usable date, and `on_or_after` fails the strict rule. Strict requires both dates before cutoff, equal version IDs, full text and no unresolved identity. Six pairs have an identity flag. The 365 strict pairs comprise 336 partial, 21 negative and 8 full labels.

`work_url` points to a work. Three title-only references use a title-and-abstract lookup and have no exact evidence URL. A work link never overrides a frozen version. Use the SHA-256 digests of the original UTF-8 title, abstract and extracted body text to compare local copies. PDF extraction may vary. Record any mismatch. Full article bodies are not included.

The 1,247 excerpts retain their original multiplicity. 1,240 match after normalization, six require alphanumeric matching and one uses ordered fragments. Only 30 pairs include explicit quote-to-element references. A quote may illustrate a difference. Verify support before using it as a positive training label.

## Probes

Use `validation` for the 563 development examples and `test` for the 2,855 held-out examples. The two splits have 449 and 2,222 source IDs respectively, with no overlap. `source_date` is the latest underlying source date for a probe. It is not a strict prior-art cutoff.

| Configuration | Key | Content |
|---|---|---|
| probes | probe_id | Problem and method, with no origin or answer fields. |
| probe_keys | probe_id | Kind, domain, source date, single-paper ID or two role IDs, reversed item when present and omission eligibility. |
| sources | source_id | Title, version group, domain, date, DOI and other available lookup identifiers, abstract origin, digest and work link. |
| abstracts | source_id | Source abstract. |
| components | probe_id, component_id | Construction description and kept/omitted status for trims. |
| role_coverage | probe_id, source_id, part | Assigned source role and full/partial/none coverage of each part in a composition. |
| role_quotes | probe_id, source_id, part, quote_index | Original construction quotes for problem and method. |
| development_links | probe_id, element_index, quote_index | 2,538 directly stated, machine-derived element–excerpt associations from 449 development single-paper items. Development only. |

| Transformation | Validation | Test | Interpretation |
|---|---:|---:|---|
| Paraphrase | 153 | 747 | Original problem and core method retained. Peripheral observations can be omitted. |
| Trimmed | 296 | 1,474 | Preserve a core component and record omissions. One test item lacks an omission. |
| Composition | 114 | 634 | Problem and method come from two distinct papers in the same domain. |

## Version inventory

`versions` uses the `corpus` split. The 1,002,933 rows enumerate 882,047 arXiv and 120,886 ACL Anthology document versions. Fields are version_id, version_cluster, source, source_id, doi, arxiv_id, text_version_date and public_date. This inventory is incomplete with respect to the reference papers. It contains no PDFs or full text.

## Storage and model inputs

The full candidate places third-party prose under `texts/`. A reduced metadata and annotation export omits that folder and its configurations. It cannot reproduce the full evidence task. Raw review handles, private paths, model call logs and unpublished prediction files are excluded from both. Split assignment and separate keys protect the prompt boundary only if applications respect them. They do not make a public answer file secret.
