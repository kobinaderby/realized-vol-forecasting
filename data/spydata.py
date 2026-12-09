import yfinance as yf
import numpy as np
import pandas as pd
import math

prices = yf.download(tickers = "SPY", start = "2005-01-01", auto_adjust = True)
prices.to_csv("SPY_Daily_Prices_Since_2005.csv")

