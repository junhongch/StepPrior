<p align="center">
  <a href="https://fangli-ying.github.io/StepPrior/"><img src="../assets/stepprior.png" width="442" alt="StepPrior，一只戴着眼镜、拿着铅笔读论文的小熊猫。"></a>
</p>

<p align="center">
  <b><a href="https://fangli-ying.github.io/StepPrior/">🌐 项目主页</a> &nbsp;·&nbsp; <a href="https://huggingface.co/datasets/junhongch/StepPrior">🤗 数据集</a> &nbsp;·&nbsp; <a href="https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb">🔬 在 Colab 中运行</a> &nbsp;·&nbsp; <a href="../DATA.md">📖 数据字典</a></b>
</p>

<p align="center">
  <a href="../README.md">English</a> &nbsp;|&nbsp; <strong>简体中文</strong> &nbsp;|&nbsp; <a href="../docs/README.zh-TW.md">繁體中文</a> &nbsp;|&nbsp; <a href="../docs/README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="../assets/badge-python.svg" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/datasets/junhongch/StepPrior"><img src="../assets/badge-dataset.svg" alt="Dataset 2.0.0-rc.1"></a>
  <a href="../LICENSE"><img src="../assets/badge-code.svg" alt="Code MIT"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="../assets/badge-annotations.svg" alt="Annotations CC BY 4.0"></a>
</p>

---

<p align="center">
  <strong>面向科学新颖性评估的细粒度证据归因数据集</strong><br>
  <sub>Junhong Chen &nbsp;·&nbsp; Yiming Lu &nbsp;·&nbsp; Zhiyong Chen &nbsp;·&nbsp; Fangli Ying &nbsp;·&nbsp; 华东理工大学</sub>
</p>

## 👋 项目简介

**StepPrior** 用来检验科学新颖性判断背后的证据。面对一项研究主张，模型能否指出哪些部分已经有人做过，找到对应的原文，再说明这项工作新在哪里？

- **[真实争议 Disputes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/disputes/evaluation)** 从公开评审意见出发，沿着评审指出的文献查找证据。它包含 **611 对主张与先例论文**，以及 **1,247 条原文摘录**。
- **[受控样本 Probes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation)** 从已知来源构造主张，观察主张改变时模型能否认出同一篇论文扮演的不同角色。它包含 **3,418 条主张**，来源覆盖九个领域的 **2,671 篇论文**。

## 🐾 一个想法，两篇论文

能否用自适应分箱来校正照片曝光？下面这条样本把一篇论文的研究问题与另一篇论文的方法组合在了一起。

![论文 A 提供曝光校正问题，论文 B 提供深度估计中的自适应分箱方法。StepPrior 把二者组合成一个测试样本。](../assets/example-cn.png)

[🔎 查看这条主张](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation?row=68) · [🗝️ 核对来源](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probe_keys/validation?row=68) · [📓 跟着示例查证据](../Quickstart.ipynb)

<details>
<summary><b>这两篇论文分别做了什么？</b></summary>

[Afifi 等人](https://openaccess.thecvf.com/content/CVPR2021/html/Afifi_Learning_Multi-Scale_Photo_Exposure_Correction_CVPR_2021_paper.html)研究了照片曝光校正。[AdaBins](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_AdaBins_Depth_Estimation_Using_Adaptive_Bins_CVPR_2021_paper.html) 将自适应分箱用于深度估计。两者的组合由 StepPrior 构造。把整个想法归给其中任何一篇，都会夸大原论文的贡献。

</details>

<details>
<summary><b>真实评审中的新颖性争议是什么样的？</b></summary>

[VRG-SLT 的一位评审](https://openreview.net/forum?id=7kRFnSFN89&noteId=T44KEzBFwu)指出了两篇相关工作。受到质疑的主张涉及如何把离散的手语编码与文本对齐。

| 先例论文 | 摘录能够支持的内容 | 模型标注 |
| :-- | :-- | :-- |
| [G2P-DDM](https://arxiv.org/abs/2208.09141v3) | 把连续姿态编码为离散表示 | 部分重合 |
| [YouTube-ASL](https://arxiv.org/abs/2306.15162v2) | 微调预训练语言模型 | 部分重合 |

这两段原文都没有说明如何完成对齐。可以在 `claim_groups` 中查找 `cg_9aa7948e320bbce53a595087`，用它的两个配对编号查询 `dispute_index` 和 `quotes`，核对论文及原文证据。

</details>

## 🚀 快速开始

[在 Colab 中运行笔记本](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb)，即可跟着两个示例查找证据，无需 GPU 或模型密钥。也可以在本地运行 `pip install datasets`，再执行下面的代码。

```python
from datasets import load_dataset

probes = load_dataset("junhongch/StepPrior", "probes", split="validation")
row = next(p for p in probes if p["probe_id"] == "q_20a60d777696")
print(row["problem"], row["method"], sep="\n")
```

评测时只把 `problem` 和 `method` 发给模型。得到预测后，再用 `probe_id` 关联答案表。

## 🧰 使用方法

用 **Python 3.10 或更高版本** 下载并校验完整数据。[读取和评分工具](../stepprior.py)仅使用 Python 标准库。

```bash
git clone https://github.com/junhongch/StepPrior.git
cd StepPrior
python -m pip install -U huggingface_hub
hf download junhongch/StepPrior --repo-type dataset --local-dir StepPrior-data
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python -m unittest -v
```

| 你想做什么 | 从这里开始 |
| :-- | :-- |
| 浏览主张和证据摘录 | [在线数据集](https://huggingface.co/datasets/junhongch/StepPrior) · [17 个数据表的字段说明](../DATA.md) |
| 检查来源是否重叠、哪些步骤被省略 | [示例笔记本](../Quickstart.ipynb) · [数据划分](../DATA.md#probes) |
| 对模型预测进行评分 | [输入格式与评分命令](../EVALUATION.md#running-the-companion-code) |
| 了解标注、日期和使用范围 | [数据来源与局限](../PROVENANCE.md) |

## 🧪 实验结果

在同一组候选论文上，我们比较了通用证据选择器与使用 StepPrior 训练后的选择器。

| 评测指标 | 通用选择器 | 经 StepPrior 训练 |
| :-- | --: | --: |
| 证据首位命中率 · 1,268 次查询 | 69.6% | **72.9%** |
| 验证 F1 · [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) | 34.9 | **37.9** |
| 通过全部证据检查的解释 · [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker) | 71 / 96 | **75 / 96** |

最后一行来自三个模型对 32 项提案的评估，有据解释占比变化的 95% 区间包含零。[评测协议](../EVALUATION.md)介绍了选择器和验证器。仓库提供读取、校验和评分工具，不包含训练后的模型权重或语义验证器。

## 📚 引用方式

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

## 🤝 许可与联系

代码采用 [MIT 许可](../LICENSE)，原创标注和数据编排采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方原文保留各自的[原始使用条款](../PROVENANCE.md#rights)。如需更正或移除记录，请提供数据版本、记录编号和来源并[联系维护者](mailto:caipirinhamockct@gmail.com)。
