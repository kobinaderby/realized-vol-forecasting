# Realized Volatility Forecasting: GARCH vs HAR-RV vs VIX

> **Status: in progress.** This README describes the plan and gets updated as the work goes.

## Question

Which of these forecasts S&P 500 realized volatility best: a GARCH model fitted to past returns, a HAR-RV regression on past realized vol, or the VIX, the market's own implied forecast? Does the answer change across forecast horizons and market cycles?

This is important because trading decisions are usually made on the gap between implied volatility and realized volatility. However, implied volatility represents a forecast, while realized volatility is historical, and you cannot trade because of the difference in time horizon. One must predict the realized volatility in order to be able to trade on the discrepancy between the two. 

## Models

| Model | Idea |
| --- | --- |
| **GARCH(1,1)** | Volatility tomorrow is a weighted mix of a long-run level, yesterday's squared shock, and yesterday's variance. |
| **HAR-RV** (Corsi, 2009) | Regress future realized vol on past daily, weekly and monthly realized vol: traders at different horizons each leave a footprint. |
| **VIX** | The options market's 30-day implied vol. It carries a variance risk premium, so it's expected to sit above realized vol on average. |

## Plan

1. Data: S&P 500 daily prices and VIX history, then realized vol computed from returns.
2. Fit each model on a rolling or expanding window and produce out-of-sample forecasts.
3. Compare forecasts with MSE and QLIKE loss, Mincer-Zarnowitz regressions, and Diebold-Mariano tests.
4. Split results by regime (calm vs stressed markets) and by horizon (1 day, 1 week, 1 month).

## Layout

```
data/        raw and processed data (raw/ is not committed)
notebooks/   exploration
src/         data loading, models, evaluation
results/     tables and figures
```

## Log

- *Nov 2026*: repo set up, plan written.
