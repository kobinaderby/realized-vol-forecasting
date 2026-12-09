## Day 1 - Reading and research math day

- It is apparent that implied volatility is the metric used by traders to estimate the future probability of a price change. High implied volatility signals that the market sees a high probability of price movement; this typically increases the potential reward. 

- Realized or historical volatility is not a measure of the future probability of price movement. Rather, it is a metric that tracks the history of price change and, in statistical terms, the standard deviation from the average price of an option. 

- VIX is the 30-day volatility forecast for the S&P 500. Vix usually moves in the opposite direction of the S&P 500 as a function of its definition, because it is used to measure "fear" in the market, when the market is crashing, this implies that there is a probability of high price changes or substantial price swings. Definitionally, market volatility goes up, and when the market is doing well or the market is more robust, then volatility goes down because price movement is much more predictable. 

## Progress

I was able to figure out some statistical and mathematical dynamics of the market. I was able to prove that you can find the sum of log returns, and it is accurate. This is why log returns are a better market metric than simple returns, because simple returns are not additive. 

### Proof - Log returns add up

General case:

$$
r_1 + r_2 + \cdots + r_T = \ln\left(\frac{C_T}{C_0}\right) = \ln(C_T) - \ln(C_0)
$$

Case $T = 3$:

$$
r_1 + r_2 + r_3 = \ln\left(\frac{C_T}{C_0}\right)
$$

$$
\ln\left(\frac{C_1}{C_0}\right) + \ln\left(\frac{C_2}{C_1}\right) + \ln\left(\frac{C_3}{C_2}\right) = \ln\left(\frac{C_3}{C_0}\right)
$$

$$
\Rightarrow \; \ln(C_1) - \ln(C_0) + \ln(C_2) - \ln(C_1) + \ln(C_3) - \ln(C_2) = \ln(C_3) - \ln(C_0)
$$

$$
\Downarrow
$$

$$
\ln(C_3) - \ln(C_0) = \ln(C_3) - \ln(C_0)
$$