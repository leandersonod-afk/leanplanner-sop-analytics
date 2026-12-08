# LeanPlanner — S&OP Plan Variation & Inventory Waterfall Analytics

<p align="center">
  <img src="assets/leanplanner_sop_architecture.svg" alt="LeanPlanner S&OP Architecture" width="100%" />
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Idioma-Portugu%C3%AAs-0284c7?style=flat-square" alt="Portuguese"/></a>
  <img src="https://img.shields.io/badge/Power%20BI-PBIP%20%2F%20TMDL%20%2B%20DAX-F2C811?style=flat-square" alt="PBIP/TMDL"/>
  <img src="https://img.shields.io/badge/Python-3.11%2B%20Stdlib-3776AB?style=flat-square" alt="Python"/>
  <img src="https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=flat-square" alt="CI"/>
</p>

## Overview
**Integrated Planning (S&OP)** reconciliation engine designed to track demand plan drift across revisions (`V1 → V2 → Actual Consumption`), audit stock waterfall balances (*Opening + Receipts - Consumption = Closing*), and define Git-friendly **Power BI (PBIP/TMDL)** semantic tables with clean `VAR`/`DIVIDE` DAX measures.

## Quickstart

```bash
python -m src.sop_reconciler
python -m unittest discover -s tests -v
```

> **Governance Notice:** 100% synthetic demonstration dataset — zero corporate or confidential data.
