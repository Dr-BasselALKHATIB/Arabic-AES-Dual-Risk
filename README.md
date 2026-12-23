# Arabic AES — Dual-Risk Framework

Research companion repository for **A Budget-Constrained Dual-Risk Framework for Human-in-the-Loop Automated Arabic Grading** (manuscript in preparation).

## Overview
The framework distinguishes human grading disagreement from model grading deviation, predicts both risks using random forests and single-inference Qwen3-4B features, and allocates automatic acceptance, human review or expert assessment using multiple-choice knapsack optimization. Intervention effectiveness and costs are simulated, not measured operational outcomes.

## Experimental design
- 1,356 Arabic responses; six questions; 807 training, 279 validation and 270 test responses.
- Eight allocation strategies; 225 sensitivity configurations per strategy.
- 2,000 paired question-stratified group bootstrap resamples, conditional on fixed fitted models.
- Leave-one-question-out evaluation and optimizer ablation on development data.

## Main findings
Human and model risk ROC-AUC: 0.6504 and 0.8180. Primary normalized residual loss: 0.6250; relative reduction versus constant baseline: 8.97% (Holm-adjusted p = 0.0315). Differences against competitive learned alternatives were not statistically significant. Overall sensitivity mean loss: 0.6050. Human-risk generalization to unseen questions remains limited.

## Repository contents
- `notebooks/`: final Colab notebook, with stored outputs cleared for publication.
- `config/`: original frozen configuration, SHA-256, run manifest and publication manifest.
- `results/`: aggregate experimental CSVs and bootstrap samples.
- `figures/`: manuscript figures.
- `data/README.md`: required inherited inputs and access instructions.
- `scripts/verify_results.py`: verifies published experimental file hashes.
- `requirements.txt`: package versions recorded by the original run.

## Reproduction
1. Obtain the six exact input files listed in [data/README.md](data/README.md).
2. Place them in the specified Google Drive folders.
3. Open `notebooks/Arabic_AES_Dual_Risk_FINAL.ipynb` in Google Colab. Use the recorded Python 3.13.18 environment and package versions where available.
4. Run all cells in order. The notebook mounts Drive and writes a new isolated results directory. No new LLM inference is required.
5. To verify the supplied aggregate outputs locally, run `python scripts/verify_results.py`.

The original run ID is `20261223_094244_7c46d51a`. The original manifest includes private outputs not distributed here; use the publication manifest for the public subset. Full reproduction requires the inherited checkpoints and source data. The notebook has not been rerun during packaging.

## Data and licensing
Raw essays, individual grading records, response-level outputs and model binaries are withheld pending permission review. No software license has been selected yet. The underlying dataset and model remain subject to their respective terms.

## Citation
See `CITATION.cff`. Manuscript publication details will be added when available.
