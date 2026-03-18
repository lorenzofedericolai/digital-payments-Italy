# Digital Payments in Italy — Market Analysis 2018–2024

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Data](https://img.shields.io/badge/Data-Banca%20d'Italia%20%2B%20ECB-navy.svg)]()

> **Author:** Lorenzo Federico Lai  
> **Context:** Personal research project — started after my bachelor's thesis on ML and credit scoring made me curious about the broader payments landscape. I wanted to understand the structural forces reshaping how Italians pay, and what that means for financial risk models that still rely on traditional credit history data.

---

## Why this project

My thesis on Machine Learning and Credit Scoring ([see here](https://github.com/lorenzofedericolai/credit.scoring.ml)) focused on predicting default risk from structured financial data. But while researching BNPL players like Scalapay and Klarna for the thesis, I realised there was a bigger story:

Traditional credit scoring models are calibrated on historical bank data. But ~7 million Italians now use BNPL services — many of them with **zero traditional credit history**. Their creditworthiness can't be assessed with existing models.

That gap — between the speed of payment innovation and the pace of risk model evolution — is what this analysis tries to quantify.

---

## Key questions

1. How fast is Italy digitalising payments compared to EU peers?
2. Which transaction type is driving growth — contactless, online, or mobile?
3. Is there a meaningful North–South adoption divide?
4. What does the BNPL explosion mean for traditional credit scoring infrastructure?

---

## Data sources

- **Banca d'Italia** — Statistiche sui Mezzi di Pagamento e le Infrastrutture (annual)
- **ECB** — Payment Statistics (2018–2023)
- **Osservatorio Innovative Payments — Politecnico di Milano** (2023, 2024 reports)
- **SIA/Nexi** — Regional payment data (publicly disclosed figures)

> Note: 2024 figures include estimates based on published trend data and H1 2024 releases where full annual reports were not yet available at time of analysis.

---

## Key findings

| Finding | Data |
|---------|------|
| Italy still lags EU average | **41% below** EU avg in non-cash transactions per capita (2024) |
| Contactless explosion | From **8.4%** of POS (2018) → **72.4%** (2024) |
| BNPL hypergrowth | **40x** volume increase in 6 years (€0.3bn → €12.1bn) |
| Democratisation signal | Avg BNPL ticket declining: €310 → €210 — reaching lower-income segments |
| North–South gap | **52-point** adoption index gap (141 North vs 89 South, 2024) |
| Structural crossover | Digital payments overtook cash withdrawals ~**2021** |

---

## Outputs

| File | Description |
|------|-------------|
| `01_overview.png` | Italy vs EU peers, payment mix evolution, contactless adoption |
| `02_bnpl_deepdive.png` | BNPL volume, users, average ticket size — the micro-credit revolution |
| `03_regional_divide.png` | Regional adoption index + North–South gap over time |
| `04_strategic_implications.png` | Digital vs cash crossover + payment mix 2018 vs 2024 |

---

## Strategic implication for financial services

The convergence of three trends — contactless normalisation, BNPL adoption, and declining average ticket size — is creating a new population of financially active users who are **invisible to traditional credit scoring systems**.

For banks and card networks, this represents both a risk (unscored borrowers) and an opportunity (new data signals from transaction behaviour). The institutions that develop alternative scoring models calibrated on digital payment patterns will have a structural advantage in serving this segment.

This connects directly to my thesis on ML-based credit scoring — specifically the XAI and fairness analysis work, which shows that models built on legacy data can systematically underserve newer market entrants.

---

## Installation

```bash
git clone https://github.com/lorenzofedericolai/digital-payments-italy.git
cd digital-payments-italy
pip install -r requirements.txt
python analysis.py
```

---

## Related project

→ [Credit Scoring with Machine Learning](https://github.com/lorenzofedericolai/credit.scoring.ml) — the thesis implementation that sparked this research

---

*Milan, March 2026*
