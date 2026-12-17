# StepPrior

**Which part was done before?** StepPrior is a research dataset for checking what a prior paper actually supports. It connects review objections to cited passages and pairs controlled claims with known source papers.

**Junhong Chen · Yiming Lu · Zhiyong Chen · Fangli Ying**  
East China University of Science and Technology, Shanghai, China

[Quick start in Colab](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb) · [Data dictionary](DATA.md) · [Evaluation](EVALUATION.md) · [Citation](CITATION.cff)

## Two views of the same attribution question

| Collection | Unit | Coverage | What changes |
|---|---|---|---|
| Disputes | 611 claim–prior pairs | 475 claims from 423 manuscripts, 593 priors, 1,247 excerpts | Fix the claim and compare the papers cited by reviewers. |
| Probes | 3,418 constructed claims | 2,671 distinct papers across 9 domains | Fix a source and vary how the claim uses it. |

Probes comprise 900 paraphrases, 1,770 trims and 748 compositions. The 563 validation and 2,855 test items share no source IDs. The companion index covers 14,267 candidate review passages and a manifest of 1,002,933 document versions. The manifest contains identifiers and dates, without paper bodies.

## Access

Version **2.0.0-rc.1**. This repository hosts the loader, scoring helpers, an executable tutorial and documentation. The [dataset repository](https://huggingface.co/datasets/junhongch/StepPrior) is being prepared for release. Access to the text-bearing candidate is restricted while source permissions are reviewed. No model results are claimed here.

## Quick start

The tutorial starts with a self-contained count and split example. For record-level use, obtain the dataset snapshot and pass the directory containing `index.json`. Python 3.10 or newer is sufficient.

```sh
python -m unittest -v
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python stepprior.py ./StepPrior-data example
```

```python
from stepprior import StepPrior

data = StepPrior("./StepPrior-data")
item = next(data.rows("probes", "validation"))
print(item["problem"], item["method"])
```

Keep input records separate from reference keys. The [evaluation protocol](EVALUATION.md) describes query construction, scoring units and held-out splits. Run [the notebook](Quickstart.ipynb) to inspect source reuse and validate the snapshot locally.

## Use, rights and corrections

Use the dataset for research on evidence attribution, explanation and novelty assessment. Machine labels and constructed claims are unsuitable for automated rejection or allegations of misconduct. A missed passage cannot establish novelty.

Original software and its documentation are released under [MIT](LICENSE). Original dataset annotations and the original compilation are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party texts and underlying databases retain their respective terms. See [rights and provenance](PROVENANCE.md).

For corrections, attribution requests or removals, email [Junhong Chen](mailto:caipirinhamockct@gmail.com) with the release version, record ID and supporting source. Please do not post personal details in public issues. Versioned changes are recorded in [CHANGELOG.md](CHANGELOG.md).
