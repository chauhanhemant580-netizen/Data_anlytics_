# Customer Segmentation Analysis

A beginner-friendly customer analytics project that uses **K-Means clustering** to group customers based on demographics, purchase behavior, and engagement. It includes a synthetic dataset, a reproducible Python workflow, segment profiles, and visualizations.

## Project objectives
- Explore customer demographics and purchasing behavior.
- Prepare numeric and categorical data for machine learning.
- Apply K-Means clustering with standardized features.
- Compare cluster counts using the Elbow Method and Silhouette Score.
- Visualize segments using a 2D PCA projection.
- Export customer-level segment labels and segment profiles for reporting.

## Repository structure
```text
Customer_Segmentation_GitHub_Project/
├── data/
│   └── customer_data.csv
├── src/
│   └── segment_customers.py
├── outputs/                 # Generated when the script runs
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset
`data/customer_data.csv` contains 1,200 **synthetic** customer records. Fields include:
- `CustomerID`: unique customer identifier
- `Gender`, `Age`, `Region`, `MembershipTier`: customer demographics/profile
- `AnnualIncomeINR`: annual income in INR
- `PurchaseFrequency90D`: purchases in the last 90 days
- `AverageOrderValueINR`: average order value in INR
- `SpendScore`: illustrative engagement/spending score (1–100)
- `DaysSinceLastPurchase`: recency in days
- `Returns90D`: returns in the last 90 days
- `MarketingChannel`: channel attributed to the customer

The dataset is simulated for learning and portfolio demonstration. It does not represent real customers or a real company.

## Requirements
- Python 3.9+
- pandas
- numpy
- matplotlib
- scikit-learn

## Run locally
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the analysis:
   ```bash
   python src/segment_customers.py
   ```

The script chooses the candidate cluster count with the highest silhouette score among k=2..8. Review the metrics and segment profiles before assigning business labels to clusters.

## Generated outputs
After running, the `outputs/` folder contains:
- `cluster_selection_metrics.csv` — inertia and silhouette score for each k
- `segment_profiles.csv` — average customer characteristics and segment sizes
- `customers_with_segments.csv` — original data with a `Cluster` label
- `customer_segments_pca.png` — 2D visualization of clusters
- `elbow_method.png` — elbow curve
- `silhouette_scores.png` — silhouette score comparison

## How to interpret the segments
Cluster numbers are arbitrary and can change when the data or model changes. Inspect `segment_profiles.csv` and give each cluster a business-friendly name based on its actual characteristics. Example actions:
- High-value, frequent customers: loyalty rewards and early access.
- Frequent, lower-order-value customers: bundles and cross-sell offers.
- High-value but infrequent customers: personalized reminders and curated offers.
- Customers with long purchase recency: win-back campaigns and feedback surveys.

These are possible strategies, not guaranteed findings from every run.

## Methodology
1. Load and inspect the customer data.
2. Separate numeric and categorical features.
3. Standardize numeric variables and one-hot encode categorical variables.
4. Evaluate K-Means for several values of k.
5. Fit the selected model and attach cluster labels.
6. Summarize, visualize, and export the results.

## Important considerations
- K-Means is sensitive to feature scaling and outliers.
- Cluster labels are not rankings.
- Correlation does not establish causation.
- For production use, validate data quality, privacy, stability over time, and business usefulness.
- Do not include direct identifiers or sensitive attributes without a lawful purpose and appropriate safeguards.

## Future improvements
- Add RFM (Recency, Frequency, Monetary) segmentation.
- Compare K-Means with DBSCAN and hierarchical clustering.
- Add a Streamlit dashboard or Power BI report.
- Tune features and cluster count with business validation.
