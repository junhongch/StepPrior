<p align="center">
  <a href="https://fangli-ying.github.io/StepPrior/"><img src="../assets/stepprior.png" width="442" alt="StepPrior のマスコット。眼鏡をかけたレッサーパンダが論文を読んでいます。"></a>
</p>

<p align="center">
  <b><a href="https://fangli-ying.github.io/StepPrior/">🌐 プロジェクト</a> &nbsp;·&nbsp; <a href="https://huggingface.co/datasets/junhongch/StepPrior">🤗 データセット</a> &nbsp;·&nbsp; <a href="https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb">🔬 Colab で開く</a> &nbsp;·&nbsp; <a href="../DATA.md">📖 データ仕様</a></b>
</p>

<p align="center">
  <a href="../README.md">English</a> &nbsp;|&nbsp; <a href="../docs/README.zh-CN.md">简体中文</a> &nbsp;|&nbsp; <a href="../docs/README.zh-TW.md">繁體中文</a> &nbsp;|&nbsp; <strong>日本語</strong>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="../assets/badge-python.svg" alt="Python 3.10+"></a>
  <a href="https://huggingface.co/datasets/junhongch/StepPrior"><img src="../assets/badge-dataset.svg" alt="Dataset 2.0.0-rc.1"></a>
  <a href="../LICENSE"><img src="../assets/badge-code.svg" alt="Code MIT"></a>
  <a href="https://creativecommons.org/licenses/by/4.0/"><img src="../assets/badge-annotations.svg" alt="Annotations CC BY 4.0"></a>
</p>

---

<p align="center">
  <strong>科学研究の新規性評価に向けた、主張と根拠の対応を検証するデータセット</strong><br>
  <sub>Junhong Chen &nbsp;·&nbsp; Yiming Lu &nbsp;·&nbsp; Zhiyong Chen &nbsp;·&nbsp; Fangli Ying &nbsp;·&nbsp; 華東理工大学</sub>
</p>

## 👋 概要

**StepPrior** は、研究の新規性に関する判断の根拠を検証するためのデータセットです。ある研究の主張について、モデルはどの部分が先行研究ですでに示されているかを特定し、該当箇所を示したうえで、新しさを説明できるでしょうか。

- **[査読での論点 Disputes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/disputes/evaluation)** では、公開査読で指摘された先行研究にさかのぼります。**主張と論文のペア 611 件**と**根拠となる抜粋 1,247 件**を収録しています。
- **[出典が既知の検証用データ Probes](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation)** では、主張を変えたときに、同じ論文が果たす役割の変化をモデルが捉えられるかを調べます。9 分野の **2,671 本の論文**から **3,418 件の主張**を作成しました。

## 🐾 一つのアイデアと二つの論文

適応的なビンを使って写真の露出を補正できるでしょうか。この例では、ある論文の研究課題と別の論文の手法を組み合わせています。

![論文 A の露出補正という課題と、論文 B の深度推定に使われた適応的なビンを組み合わせた検証用の主張。](../assets/example-ja.png)

[🔎 主張を読む](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probes/validation?row=68) · [🗝️ 出典を確認する](https://huggingface.co/datasets/junhongch/StepPrior/viewer/probe_keys/validation?row=68) · [📓 根拠をたどる](../Quickstart.ipynb)

<details>
<summary><b>それぞれの論文は何を示したのでしょうか？</b></summary>

[Afifi らの研究](https://openaccess.thecvf.com/content/CVPR2021/html/Afifi_Learning_Multi-Scale_Photo_Exposure_Correction_CVPR_2021_paper.html)は写真の露出補正を扱い、[AdaBins](https://openaccess.thecvf.com/content/CVPR2021/html/Bhat_AdaBins_Depth_Estimation_Using_Adaptive_Bins_CVPR_2021_paper.html) は深度推定に適応的なビンを使いました。この組み合わせは StepPrior で検証用に作成したものです。どちらか一方の論文に主張全体を帰属させると、その貢献を過大に評価してしまいます。

</details>

<details>
<summary><b>実際の査読ではどんな議論があったのでしょうか？</b></summary>

[VRG-SLT の査読者](https://openreview.net/forum?id=7kRFnSFN89&noteId=T44KEzBFwu)は二つの先行研究を挙げました。論点は、離散化した手話の符号とテキストをどのように対応付けるかです。

| 先行研究 | 抜粋が裏付ける内容 | モデルによるラベル |
| :-- | :-- | :-- |
| [G2P-DDM](https://arxiv.org/abs/2208.09141v3) | 連続した姿勢の系列を離散表現に変換する | 部分的な重複 |
| [YouTube-ASL](https://arxiv.org/abs/2306.15162v2) | 事前学習済み言語モデルを微調整する | 部分的な重複 |

いずれの抜粋も対応付けの手順を説明していません。`claim_groups` で `cg_9aa7948e320bbce53a595087` を検索し、二つのペア ID を使って `dispute_index` と `quotes` から出典と根拠を確認できます。

</details>

## 🚀 クイックスタート

[Colab でノートブックを開く](https://colab.research.google.com/github/junhongch/StepPrior/blob/main/Quickstart.ipynb)と、どちらの例も試せます。GPU やモデルの API キーは不要です。ローカルで使う場合は `pip install datasets` を実行し、次のコードを試してください。

```python
from datasets import load_dataset

probes = load_dataset("junhongch/StepPrior", "probes", split="validation")
row = next(p for p in probes if p["probe_id"] == "q_20a60d777696")
print(row["problem"], row["method"], sep="\n")
```

モデルには `problem` と `method` だけを渡します。予測後に `probe_id` を使って正解データと照合してください。

## 🧰 使い方

**Python 3.10 以降**でデータセット全体をダウンロードし、整合性を確認できます。[読み込み・採点ツール](../stepprior.py)は Python 標準ライブラリだけで動作します。

```bash
git clone https://github.com/junhongch/StepPrior.git
cd StepPrior
python -m pip install -U huggingface_hub
hf download junhongch/StepPrior --repo-type dataset --local-dir StepPrior-data
python stepprior.py ./StepPrior-data verify
python stepprior.py ./StepPrior-data summary
python -m unittest -v
```

| 目的 | 参照先 |
| :-- | :-- |
| 主張と抜粋を閲覧する | [データビューア](https://huggingface.co/datasets/junhongch/StepPrior) · [17 種類のテーブルの解説](../DATA.md) |
| 出典の重複や省略された手順を確認する | [ノートブック](../Quickstart.ipynb) · [データ分割](../DATA.md#probes) |
| 予測を採点する | [入力形式とコマンド](../EVALUATION.md#running-the-companion-code) |
| ラベルや日付、利用条件を確認する | [出典と制約](../PROVENANCE.md) |

## 🧪 評価結果

候補となる論文を固定し、汎用の根拠文選択モデルと、同じモデルを StepPrior で訓練した場合を比較しました。

| 指標 | 汎用モデル | StepPrior で訓練後 |
| :-- | --: | --: |
| 根拠文の Hit@1 · 1,268 クエリ | 69.6% | **72.9%** |
| Verified F1 · [NovGauge](https://huggingface.co/datasets/ZitaGo/NovGauge) | 34.9 | **37.9** |
| 根拠の検証にすべて合格した説明 · [Idea Novelty Checker](https://github.com/simra-shahid/idea_novelty_checker) | 71 / 96 | **75 / 96** |

最終行は、3 モデルで 32 件の提案を評価した結果です。合格率の差の 95% 区間はゼロを含みます。[評価手順](../EVALUATION.md)に根拠文の選択と検証の方法を記載しています。このリポジトリはデータの読み込み・整合性確認・採点に対応し、学習済みの重みや意味的な検証を行うモデルは含みません。

## 📚 引用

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

## 🤝 ライセンスと連絡先

コードは [MIT](../LICENSE)、独自の注釈とデータの編集・構成は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) で提供しています。第三者の文章には[元の利用条件](../PROVENANCE.md#rights)が適用されます。訂正・削除のご依頼は、バージョン、レコード ID、出典を添えて[管理者](mailto:caipirinhamockct@gmail.com)までお知らせください。
