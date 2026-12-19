<p align="center">
  <a href="https://fangli-ying.github.io/StepPrior/"><img src="../assets/stepprior.png" width="442" alt="StepPrior，一隻戴著眼鏡、拿著鉛筆讀論文的小熊貓。"></a>
</p>

<p align="center">
  <b><a href="https://fangli-ying.github.io/StepPrior/">🌐 專案首頁</a> &nbsp;·&nbsp; <a href="https://huggingface.co/datasets/junhongch/StepPrior">🤗 資料集</a> &nbsp;·&nbsp; <a href="https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb">🔬 在 Colab 執行</a> &nbsp;·&nbsp; <a href="../DATA.md">📖 資料字典</a></b>
</p>

<p align="center">
  <a href="../README.md">English</a> &nbsp;|&nbsp; <a href="../docs/README.zh-CN.md">简体中文</a> &nbsp;|&nbsp; <strong>繁體中文</strong> &nbsp;|&nbsp; <a href="../docs/README.ja.md">日本語</a>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="../assets/badge-python.svg" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/datasets/junhongch/StepPrior"><img src="../assets/badge-dataset.svg" alt="Dataset 2.0.0-rc.1"></a>
  <a href="../LICENSE"><img src="../assets/badge-code.svg" alt="Code MIT"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="../assets/badge-annotations.svg" alt="Annotations CC BY 4.0"></a>
</p>

---

<p align="center">
  <strong>用於科學新穎性評估的細粒度證據歸因資料集</strong><br>
  <sub>Junhong Chen &nbsp;·&nbsp; Yiming Lu &nbsp;·&nbsp; Zhiyong Chen &nbsp;·&nbsp; Fangli Ying &nbsp;·&nbsp; 華東理工大學</sub>
</p>

## 👋 專案簡介

**StepPrior** 用來檢驗科學新穎性判斷背後的證據。面對一項研究主張，模型能否指出哪些部分已有先例，找到對應的原文，再說明這項工作的創新之處？

- **[真實爭議 Disputes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/disputes/evaluation)** 從公開的同儕審查意見出發，沿著審查者指出的文獻尋找證據。資料集收錄 **611 對研究主張與先例論文**，以及 **1,247 段原文摘錄**。
- **[受控樣本 Probes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation)** 從已知來源建構主張，觀察主張改變時，模型能否辨認同一篇論文扮演的不同角色。共 **3,418 條主張**，來自九個領域的 **2,671 篇論文**。

## 🐾 一個構想，兩篇論文

能否使用自適應分箱來校正照片曝光？下圖將一篇論文的研究問題與另一篇論文的方法結合成一條測試樣本。

![論文 A 提供曝光校正問題，論文 B 提供深度估計中的自適應分箱方法。StepPrior 將兩者結合成測試樣本。](../assets/example-tw.png)

[🔎 查看這條主張](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation?row=68) · [🗝️ 核對來源](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probe_keys/validation?row=68) · [📓 跟著範例查證據](../Quickstart.ipynb)

<details>
<summary><b>這兩篇論文各自做了什麼？</b></summary>

[Afifi 等人](https://openaccess.thecvf.com/content/CVPR2021/html/Afifi_Learning_Multi-Scale_Photo_Exposure_Correction_CVPR_2021_paper.html)研究了照片曝光校正。[AdaBins](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_AdaBins_Depth_Estimation_Using_Adaptive_Bins_CVPR_2021_paper.html) 將自適應分箱用於深度估計。兩者的組合由 StepPrior 建構。把整個構想歸給其中任何一篇，都會誇大原論文的貢獻。

</details>

<details>
<summary><b>同儕審查中的新穎性爭議是什麼樣的？</b></summary>

[VRG-SLT 的一位審查者](https://openreview.net/forum?id=7kRFnSFN89&noteId=T44KEzBFwu)指出兩篇相關研究。受到質疑的主張涉及如何將離散的手語編碼與文字對齊。

| 先例論文 | 摘錄能支持的內容 | 模型標註 |
| :-- | :-- | :-- |
| [G2P-DDM](https://arxiv.org/abs/2208.09141v3) | 將連續姿態編碼為離散表示 | 部分重疊 |
| [YouTube-ASL](https://arxiv.org/abs/2306.15162v2) | 微調預訓練語言模型 | 部分重疊 |

這兩段原文都沒有說明如何完成對齊。可以在 `claim_groups` 中查找 `cg_9aa7948e320bbce53a595087`，以兩個配對編號查詢 `dispute_index` 和 `quotes`，核對論文及原文證據。

</details>

## 🚀 快速開始

[在 Colab 執行筆記本](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb)，跟著兩個範例查找證據，無需 GPU 或模型金鑰。也可以在本機執行 `pip install datasets`，再執行以下程式碼。

```python
from datasets import load_dataset

probes = load_dataset("junhongch/StepPrior", "probes", split="validation")
row = next(p for p in probes if p["probe_id"] == "q_20a60d777696")
print(row["problem"], row["method"], sep="\n")
```

評測時只將 `problem` 和 `method` 傳給模型。取得預測結果後，再用 `probe_id` 連結答案表。

## 🧰 使用方式

使用 **Python 3.10 或更新版本** 下載並驗證完整資料。[讀取和評分工具](../stepprior.py)僅使用 Python 標準函式庫。

```bash
git clone https://github.com/junhongch/StepPrior.git
cd StepPrior
python -m pip install -U huggingface_hub
hf download junhongch/StepPrior --repo-type dataset --local-dir StepPrior-data
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python -m unittest -v
```

| 想做什麼 | 從這裡開始 |
| :-- | :-- |
| 瀏覽主張和證據摘錄 | [線上資料集](https://huggingface.co/datasets/junhongch/StepPrior) · [17 個資料表的欄位說明](../DATA.md) |
| 檢查來源重疊與省略的步驟 | [範例筆記本](../Quickstart.ipynb) · [資料切分方式](../DATA.md#probes) |
| 對模型預測進行評分 | [輸入格式與評分指令](../EVALUATION.md#running-the-companion-code) |
| 了解標註、日期和使用範圍 | [資料來源與限制](../PROVENANCE.md) |

## 🧪 實驗結果

在同一組候選論文上，我們比較了通用證據選擇器與使用 StepPrior 訓練後的選擇器。

| 評測指標 | 通用選擇器 | 經 StepPrior 訓練 |
| :-- | --: | --: |
| 證據首位命中率 · 1,268 次查詢 | 69.6% | **72.9%** |
| 驗證 F1 · [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) | 34.9 | **37.9** |
| 通過全部證據檢查的解釋 · [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker) | 71 / 96 | **75 / 96** |

最後一列來自三個模型對 32 項提案的評估，通過證據檢查的比例變化之 95% 區間包含零。[評測協定](../EVALUATION.md)介紹了選擇器和驗證器。這裡提供讀取、驗證及評分工具，不包含訓練後的模型權重或語意驗證器。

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

## 🤝 授權與聯絡

程式碼採用 [MIT 授權](../LICENSE)，原創標註和資料編排採用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方原文保留各自的[原始使用條款](../PROVENANCE.md#rights)。如需更正或移除紀錄，請提供資料版本、紀錄編號和來源並[聯絡維護者](mailto:caipirinhamockct@gmail.com)。
