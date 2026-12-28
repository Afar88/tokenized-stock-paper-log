# Paper trading: latest run

- **Run:** 2026-12-28 17:53 UTC (workflow_dispatch), status **OK**, scan took 22s
- **Mode:** paper only (dry run). Live trading is disabled.
- **Routes quoted:** 53 of 53 eligible; executable 53, non-executable 0, HL book failures 0, fallbacks used 0
- **Best executable entry net:** +0.009% on AMZNc (base) vs xyz:AMZN via kyberswap (total edge -0.006%); entry threshold is +0.15%
- **Market regime:** us_market_open
- **Entries opened this run:** 0; positions closed this run: 0
- **Open positions:** 0; unrealized PnL $+0.00; realized PnL $+0.00 over 0 closed trades (win rate 0.0%, liquidations 0)
- **Idle reserve:** $5,000.00; funding accrued on closed trades $+0.00

## Top executable routes

| Route | Buy px | HL short VWAP | Entry net | Funding APR (7d median) | Total edge | Gate |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| AMZNc (base) vs xyz:AMZN via kyberswap | $273.4687 | $273.5200 | +0.009% | +5.47% | -0.006% | pass |
| TSLAc (base) vs xyz:TSLA via kyberswap | $382.8185 | $382.7900 | -0.017% | +5.47% | -0.032% | pass |
| TSLAx (solana) vs xyz:TSLA via jupiter_lite | $382.8602 | $382.7900 | -0.028% | +5.47% | -0.043% | pass |
| AMZNx (solana) vs xyz:AMZN via jupiter_lite | $273.5720 | $273.5200 | -0.029% | +5.47% | -0.044% | pass |
| MUc (base) vs xyz:MU via kyberswap | $739.5361 | $739.3000 | -0.041% | +5.47% | -0.056% | pass |

Per-run history for the day is in `reports/YYYY-MM-DD.md` (UTC). Not financial advice.
