# Recession Investing Experiment

**Should you stop investing when a recession looks likely?** This project backtests that idea on the S&P 500 (SPY).

It compares three strategies, each investing **$200 every 14 days** starting in **January 2005**:

1. **Always Invest (DCA)**: buy every time, no matter what.
2. **Google Trends filter**: pause buying while search interest in "recession" is 20 or higher, then invest the saved cash once it drops.
3. **Sahm Rule filter**: pause buying while the Sahm Rule recession indicator is triggered, then invest the saved cash once it clears.

## Results

Red shading marks the periods when the strategy paused buying.

![Google Trends strategy vs. always investing](images/google_trends_strategy.png)

![Sahm Rule strategy vs. always investing](images/sahm_rule_strategy.png)

Final values as of August 2025, from $107,000 in total contributions:

| Strategy | Final value |
| --- | --- |
| Always Invest (DCA) | **$359,240** |
| Google Trends filter | $353,765 |
| Sahm Rule filter | $349,382 |

**Takeaway:** pausing during recession scares did *not* beat simply investing every time. Both filtered strategies finished slightly behind plain DCA.

### The Sahm Rule signal

![US unemployment rate with Sahm Rule recession periods](images/unemployment_sahm_rule.png)

## Run it yourself

```bash
pip install pandas numpy matplotlib
python main.py       # strategy backtests
python fred_api.py   # unemployment + Sahm Rule chart
```

Change the contribution amount, frequency, or start date at the top of [main.py](main.py).

## Data

| File | Contents |
| --- | --- |
| `spy.csv` | Daily SPY prices |
| `googleTrendsFear.csv` | Monthly Google Trends interest for "recession" |
| `US_unemployment_rate_monthly.csv` | Monthly US unemployment rate |
| `US_unemployment_rate_with_Sahm_rule.csv` | Unemployment rate plus Sahm Rule calculations and recession flag |

## Disclaimer

This is an educational experiment, not financial advice. Past performance does not guarantee future results.

## License

[MIT](LICENSE)
