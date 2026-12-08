# LeanPlanner — S&OP Plan Variation & Inventory Waterfall Analytics

<p align="center">
  <img src="assets/leanplanner_sop_architecture.svg" alt="LeanPlanner S&OP Architecture" width="100%" />
</p>

<p align="center">
  <a href="README.en.md"><img src="https://img.shields.io/badge/Language-English-1d4ed8?style=flat-square" alt="English"/></a>
  <img src="https://img.shields.io/badge/Power%20BI-PBIP%20%2F%20TMDL%20%2B%20DAX-F2C811?style=flat-square" alt="PBIP/TMDL"/>
  <img src="https://img.shields.io/badge/Python-3.11%2B%20Stdlib-3776AB?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square" alt="CI"/>
</p>

## Visão Geral
Motor analítico de **Planejamento Integrado (S&OP)** projetado para reconciliar múltiplas versões de plano de demanda (`V1 → V2 → Consumo Realizado`), auditar fechamento em cascata de estoques (*Opening + Receipts - Consumption = Closing*) e estruturar modelos tabulares **Power BI (PBIP/TMDL)** com governança de código.

## Como Executar

```bash
python -m src.sop_reconciler
python -m unittest discover -s tests -v
```

> **Governança:** Edição pública sanitizada com dados **100% sintéticos**.
