<p align="center">
  <a href="https://fangli-ying.github.io/StepPrior/"><img src="assets/stepprior.png" width="442" alt="StepPrior, our red panda mascot reading an open book."></a>
</p>

<p align="center">
  <b><a href="https://fangli-ying.github.io/StepPrior/">🌐 Project Page</a> &nbsp;·&nbsp; <a href="https://huggingface.co/datasets/junhongch/StepPrior">🤗 Dataset</a> &nbsp;·&nbsp; <a href="https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb">🔬 Open in Colab</a> &nbsp;·&nbsp; <a href="DATA.md">📖 Data Guide</a></b>
</p>

<p align="center">
  <strong>English</strong> &nbsp;|&nbsp; <a href="docs/README.zh-CN.md">简体中文</a> &nbsp;|&nbsp; <a href="docs/README.zh-TW.md">繁體中文</a> &nbsp;|&nbsp; <a href="docs/README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="assets/badge-python.svg" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/datasets/junhongch/StepPrior"><img src="assets/badge-dataset.svg" alt="Dataset 2.0.0-rc.1"></a>
  <a href="LICENSE"><img src="assets/badge-code.svg" alt="Code MIT"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="assets/badge-annotations.svg" alt="Annotations CC BY 4.0"></a>
</p>

---

<p align="center">
  <strong>A Dataset for Fine-Grained Evidence Attribution in Scientific Novelty Assessment</strong><br>
  <sub>Junhong Chen &nbsp;·&nbsp; Yiming Lu &nbsp;·&nbsp; Zhiyong Chen &nbsp;·&nbsp; Fangli Ying &nbsp;·&nbsp; East China University of Science and Technology</sub>
</p>

## 👋 Overview

**StepPrior** helps you check what earlier papers actually established. Given a scientific claim, can a model find the passages that support each part and explain what is still new?

- **[Disputes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/disputes/evaluation)** follows a reviewer’s objection back to the cited papers. Compare **611 claim–paper pairs** with **1,247 evidence excerpts**.
- **[Probes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation)** changes a claim while keeping its sources known. Explore **3,418 constructed claims** from **2,671 papers** across nine domains.

## 🐾 One claim, two papers

Can we use adaptive bins to correct photo exposure? This example combines the problem from one paper with a method from another.

![Paper A supplies the exposure problem. Paper B supplies adaptive bins for depth estimation. StepPrior combines them into one test claim.](assets/example-en.png)

[🔎 Inspect the claim](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation?row=68) · [🗝️ Check its sources](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probe_keys/validation?row=68) · [📓 Follow the evidence](Quickstart.ipynb)

<details>
<summary><b>Where did each part come from?</b></summary>

[Afifi et al.](https://openaccess.thecvf.com/content/CVPR2021/html/Afifi_Learning_Multi-Scale_Photo_Exposure_Correction_CVPR_2021_paper.html) studied exposure correction. [AdaBins](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_AdaBins_Depth_Estimation_Using_Adaptive_Bins_CVPR_2021_paper.html) uses adaptive bins for depth estimation. We constructed the combination for this test. Treating either paper as the source of the entire proposal would overstate what it established.

</details>

<details>
<summary><b>What does a real review dispute look like?</b></summary>

A [reviewer of VRG-SLT](https://openreview.net/forum?id=7kRFnSFN89&noteId=T44KEzBFwu) pointed to two earlier papers. The disputed claim concerned aligning discrete sign codes with text.

| Prior paper | What the excerpt supports | Machine label |
| :-- | :-- | :-- |
| [G2P-DDM](https://arxiv.org/abs/2208.09141v3) | Encoding continuous poses as discrete representations | Partial overlap |
| [YouTube-ASL](https://arxiv.org/abs/2306.15162v2) | Fine-tuning a pretrained language model | Partial overlap |

Neither excerpt describes the alignment step. Open `claim_groups` and follow the two pair IDs for `cg_9aa7948e320bbce53a595087` into `dispute_index` and `quotes` to inspect the evidence.

</details>

## 🚀 Quick start

[Open the notebook in Colab](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb) to run both examples. No GPU or model credentials are needed. For local use, install `datasets` with `pip install datasets`.

```python
from datasets import load_dataset

probes = load_dataset("junhongch/StepPrior", "probes", split="validation")
row = next(p for p in probes if p["probe_id"] == "q_20a60d777696")
print(row["problem"], row["method"], sep="\n")
```

Only send `problem` and `method` to the model. Use `probe_id` to join the scoring key after prediction.

## 🧰 Usage

Download and verify a complete snapshot with **Python 3.10+**. The [loader and scoring functions](stepprior.py) use the standard library.

```bash
git clone https://github.com/junhongch/StepPrior.git
cd StepPrior
python -m pip install -U huggingface_hub
hf download junhongch/StepPrior --repo-type dataset --local-dir StepPrior-data
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python -m unittest -v
```

| I want to… | Start here |
| :-- | :-- |
| Browse claims and source passages | [Dataset viewer](https://huggingface.co/datasets/junhongch/StepPrior) · [17 configurations explained](DATA.md) |
| Check source overlap and omissions | [Worked examples](Quickstart.ipynb) · [Data splits](DATA.md#probes) |
| Score predictions | [Input formats and commands](EVALUATION.md#running-the-companion-code) |
| Understand labels, dates and reuse | [Provenance and limitations](PROVENANCE.md) |

## 🧪 Evaluation

The study compares a generic passage selector with the same selector trained on StepPrior. Candidate papers are fixed within each comparison.

| Measure | Generic | StepPrior-trained |
| :-- | --: | --: |
| Evidence Hit@1 · 1,268 queries | 69.6% | **72.9%** |
| Verified F1 · [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) | 34.9 | **37.9** |
| Supported explanations · [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker) | 71 / 96 | **75 / 96** |

The last row covers three models and 32 proposals. The 95% interval for the change in supported explanations includes zero. The [protocol](EVALUATION.md) describes the selector and verifier. The toolkit provides data loading, validation and scoring. It does not include trained weights or a semantic verifier.

## 📚 Citation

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

## 🤝 License and contact

[MIT](LICENSE) covers the code. Original annotations and compilation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party texts retain their [source terms](PROVENANCE.md#rights). For corrections and removal requests, [contact the maintainer](mailto:caipirinhamockct@gmail.com) with the dataset version, record ID and source.
