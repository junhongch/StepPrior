<p align="center">
  <img src="assets/cover.webp" width="100%" alt="StepPrior — Trace the evidence behind scientific novelty claims. 611 claim–paper pairs, 3,418 probes and 2,671 probe sources.">
</p>

<p align="center">
  <strong>A Dataset for Fine-Grained Evidence Attribution in Scientific Novelty Assessment</strong>
</p>
<p align="center">
  Junhong Chen &nbsp;·&nbsp; Yiming Lu &nbsp;·&nbsp; Zhiyong Chen &nbsp;·&nbsp; Fangli Ying<br>
  <sub>East China University of Science and Technology &nbsp; · &nbsp; Shanghai, China</sub>
</p>
<p align="center">
  <a href="https://huggingface.co/datasets/junhongch/StepPrior"><img height="38" alt="Hugging Face" src="assets/dataset.png"></a>
  <a href="https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb"><img height="38" alt="Open in Colab" src="assets/colab.png"></a>
  <a href="https://fangli-ying.github.io/StepPrior/"><img height="38" alt="Project page" src="assets/project.png"></a>
  <a href="DATA.md"><img height="38" alt="Data dictionary" src="assets/guide.png"></a>
</p>

## Which paper supports which part?

A reviewer points to a related paper. Does that paper establish the research problem, the proposed method, or the way the two fit together? **StepPrior** lets you check each part of a claim against the passages that support it.

![A constructed probe combines the task of correcting photo exposure from one paper with adaptive bins for depth estimation from another.](assets/example.webp)

In this [validation example](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation?row=68), [Paper A](https://openaccess.thecvf.com/content/CVPR2021/html/Afifi_Learning_Multi-Scale_Photo_Exposure_Correction_CVPR_2021_paper.html) supplies the problem. [AdaBins](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_AdaBins_Depth_Estimation_Using_Adaptive_Bins_CVPR_2021_paper.html) supplies the method. We constructed the combination. Neither paper alone establishes the full claim.

[Inspect the two source IDs](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probe_keys/validation?row=68) &nbsp;·&nbsp; [Trace the supporting passages in the notebook](Quickstart.ipynb)

## Two ways to test attribution

| Collection | What stays fixed? | What can you test? |
| :-- | :-- | :-- |
| [**Disputes**](https://huggingface.co/datasets/junhongch/StepPrior/viewer/disputes/evaluation) | A claim challenged in a public review | How much does each cited paper establish? Explore **611 pairs** and **1,247 excerpts** across 423 manuscripts. |
| [**Probes**](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation) | A source paper reused across claims | Does the explanation change when we paraphrase, omit a step or combine sources? Explore **3,418 claims** from **2,671 papers** in nine domains. |

<details>
<summary><b>Follow a real dispute</b> &nbsp;·&nbsp; Does either paper describe the alignment step?</summary>

A [reviewer of VRG-SLT](https://openreview.net/forum?id=7kRFnSFN89&noteId=T44KEzBFwu) raised two precedents for a sign language translation system. The disputed claim connects discrete sign codes to text.

| Cited paper | What the recorded excerpt supports | Reference label |
| --- | --- | --- |
| [G2P-DDM](https://arxiv.org/abs/2208.09141v3) | Encoding continuous poses as discrete representations | Partial overlap |
| [YouTube-ASL](https://arxiv.org/abs/2306.15162v2) | Fine-tuning a pretrained language model | Partial overlap |

Neither excerpt describes how the sign codes are aligned with text. To check this case, look up `cg_9aa7948e320bbce53a595087` in `claim_groups` and follow its pair IDs into `dispute_index` and `quotes`. The labels are machine judgments about the available evidence.

</details>

## Quick start

[Run the notebook in Colab](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb) to follow the example above. It uses standard Python and public data. No model credentials or GPU are needed.

To load the claims directly, install [Datasets](https://huggingface.co/docs/datasets/installation) with `pip install datasets`.

```python
from datasets import load_dataset

probes = load_dataset("junhongch/StepPrior", "probes", split="validation")
example = next(p for p in probes if p["probe_id"] == "q_20a60d777696")
print(example["problem"])
print(example["method"])
```

Pass only the problem and method to the model. Join the reference fields by `probe_id` after prediction. The [data dictionary](DATA.md) maps all 17 configurations.

<details>
<summary><b>Download the full dataset and verify it locally</b> &nbsp;·&nbsp; Python 3.10+</summary>

```bash
git clone https://github.com/junhongch/StepPrior.git
cd StepPrior
python -m pip install -U huggingface_hub
hf download junhongch/StepPrior --repo-type dataset --local-dir StepPrior-data
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python -m unittest -v
```

The [loader and scorers](stepprior.py) use the Python standard library. Verification checks file hashes, row counts, identifiers, source splits and evidence links. The snapshot includes both JSONL records and Parquet views of the same rows.

</details>

## Evaluation

Use the [evaluation protocol](EVALUATION.md) to score overlap labels, matched coverage judgments and sentence retrieval. The repository includes a loader, mechanical scoring functions, tests and a walkthrough. To reproduce the downstream experiments, supply your own selector, semantic verifier and model weights.

| Reported measure | Generic selector | Trained on StepPrior |
| :-- | --: | --: |
| Evidence Hit@1 · 1,268 queries | 69.6% | **72.9%** |
| Verified F1 · [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) | 34.9 | **37.9** |
| Supported explanations · [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker) | 71 / 96 | **75 / 96** |

The last row covers 32 proposals evaluated by three models. The 95% interval for the change in supported explanations spans zero. See [how the comparisons were run](EVALUATION.md#external-evaluation).

## Citation and reuse

Cite the dataset version you used. [Citation file](CITATION.cff) &nbsp;·&nbsp; [Version history](CHANGELOG.md) &nbsp;·&nbsp; [Sources and limitations](PROVENANCE.md)

```bibtex
@misc{chen2026stepprior,
  title   = {{StepPrior}: A Dataset for Fine-Grained Evidence Attribution
             in Scientific Novelty Assessment},
  author  = {Chen, Junhong and Lu, Yiming and Chen, Zhiyong and Ying, Fangli},
  year    = {2026},
  version = {2.0.0-rc.1},
  url     = {https://huggingface.co/datasets/junhongch/StepPrior}
}
```

[MIT](LICENSE) covers the code. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the original annotations and compilation. Third-party text retains its [source terms](PROVENANCE.md#rights).

For a correction or removal, [contact the maintainer](mailto:caipirinhamockct@gmail.com) with the version, record ID and source.
