# Predictive Analytics Using Historical Data

A beginner-friendly time-series forecasting project that predicts future monthly revenue from historical sales. It includes data cleaning, feature engineering, a Random Forest regression model, chronological evaluation, forecast visualizations, and exported results.

## Objectives
- Clean and prepare historical monthly data.
- Explore trend and seasonality.
- Build a regression-based forecasting model using lag and calendar features.
- Evaluate performance on a chronological holdout set.
- Forecast the next 12 months.
- Visualize actual vs predicted revenue and feature importance.

## Repository structure
```text
Predictive_Analytics_Forecasting_Project/
├── data/
│   └── historical_sales.csv
├── src/
│   └── forecast_sales.py
├── outputs/                  # Generated when script runs
├── Predictive_Analytics.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset
`data/historical_sales.csv` contains 84 monthly observations from January 2019 through December 2025. Columns:
- `Date`: month start date
- `RevenueINR`: monthly revenue in INR
- `MarketingSpendINR`: illustrative monthly marketing spend
- `Orders`: monthly order count

**Data note:** The included dataset is synthetic and created for educational use. It does not represent a real business.

## Run the project
Requires Python 3.9+.

```bash
pip install -r requirements.txt
python src/forecast_sales.py
```

The script:
1. Parses dates, removes invalid rows and duplicate months, and interpolates missing values.
2. Creates month/year/time and lag/rolling-average features.
3. Uses the last 12 months as a test set, preserving time order.
4. Trains a Random Forest regression model.
5. Reports MAE, RMSE, MAPE and R².
6. Refits on all historical observations and recursively forecasts 12 months ahead.

## Generated outputs
- `model_metrics.csv` — evaluation metrics
- `actual_vs_predicted.png` — holdout actual vs predicted
- `next_12_month_forecast.csv` — next 12 monthly forecasts
- `revenue_forecast.png` — historical series and forecast
- `feature_importance.csv` and `feature_importance.png` — influential model features

## Model interpretation
- **MAE:** average absolute forecast error, in INR.
- **RMSE:** penalizes larger errors more strongly, in INR.
- **MAPE:** average absolute percentage error.
- **R²:** proportion of variance explained on the holdout period; it can be negative if the model performs worse than a simple mean baseline.

The forecast is a learning baseline, not a guaranteed prediction. Random Forest does not inherently model time-series uncertainty or extrapolate long-term trend well. Compare against seasonal-naive and statistical models (e.g., ETS/SARIMA), use rolling-origin validation, and add real business drivers before production use.

## Suggested improvements
- Compare Random Forest with seasonal naive, Exponential Smoothing and SARIMA.
- Add prediction intervals.
- Use daily/weekly data if available.
- Include holidays, promotions, price changes and marketing campaigns.
- Build an interactive Streamlit or Power BI dashboard.
