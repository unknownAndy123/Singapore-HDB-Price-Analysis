# Singapore HDB Resale Price Analysis

An exploratory data analysis (EDA) project examining trends in Singapore's
public housing (HDB) resale market, using real transaction data from 2017–2026.

## 📊 Project Overview

This project analyzes over 230,000 HDB resale transactions to uncover patterns
in pricing across time, location, flat type, and lease characteristics. The
goal is to demonstrate a complete data analysis workflow: data cleaning,
feature engineering, visualization, and insight generation.

## 📁 Data Source

The dataset is sourced from **[data.gov.sg](https://data.gov.sg/datasets?resultId=d_8b84c4ee58e3cfc0ece0d773c8ca6abc&topics=housing)**,
Singapore's official open data portal — Resale Flat Prices dataset, containing
~232,700 resale transactions from January 2017 to June 2026.

| Field | Description |
|---|---|
| `month` | Transaction month |
| `town` | HDB town/estate |
| `flat_type` | Flat type (1 ROOM – MULTI-GENERATION) |
| `block`, `street_name` | Address details |
| `storey_range` | Floor range (e.g. "10 TO 12") |
| `floor_area_sqm` | Floor area in square meters |
| `flat_model` | Flat model/design |
| `lease_commence_date` | Year lease started |
| `remaining_lease` | Remaining lease at time of sale |
| `resale_price` | Transaction price (SGD) |

## 🧹 Data Cleaning & Feature Engineering

Raw data required several transformations before analysis (see
[`src/data_cleaning.py`](src/data_cleaning.py)):

- **`storey_range` → `storey_mid`**: converted text ranges (e.g. "10 TO 12") into a numeric midpoint (11.0)
- **`remaining_lease` → `remaining_lease_months`**: parsed text (e.g. "61 years 04 months") into total months
- **`month` → `datetime` + `year`**: enabled time-based grouping and trend analysis
- **Outlier removal**: filtered 1 record with `floor_area_sqm` > 300 sqm
- **`flat_type` → ordered category**: ensured consistent ordering (1 ROOM → MULTI-GENERATION) in charts

## 📈 Key Findings

### 1. Prices have risen sharply over the analysis period
Median resale price increased from **SGD 410,000 (2017)** to **SGD 630,000 (2026)**,
a **53.7% increase** over 9 years.

### 2. Location matters significantly
- Most expensive town: **Bukit Timah** (median ~SGD 775,000)
- Most affordable town: **Ang Mo Kio** (median ~SGD 418,000)

### 3. Flat type drives price in a clear, stepwise pattern

| Flat Type | Average Price (SGD) |
|---|---|
| 1 ROOM | 214,371 |
| 2 ROOM | 304,942 |
| 3 ROOM | 376,301 |
| 4 ROOM | 535,604 |
| 5 ROOM | 630,761 |
| EXECUTIVE | 738,492 |
| MULTI-GENERATION | 862,626 |

### 4. Remaining lease has only a weak correlation with price
Correlation coefficient between `remaining_lease_months` and `resale_price`
is **0.302** — a weaker relationship than commonly assumed. This suggests
that location, flat type, and floor area are likely stronger price drivers
than remaining lease alone.

## 📊 Visualizations

![HDB Analysis Charts](reports/hdb_analysis.png)

The chart panel above shows:
1. Median resale price trend by year
2. Average resale price by flat type
3. Median resale price by town
4. Floor area vs. resale price (by flat type)

## 🛠️ Tools & Technologies

- **Python 3.14**
- **pandas** – data cleaning and aggregation
- **matplotlib** – data visualization
- **Jupyter Notebook** – interactive development environment

## 📂 Project Structure

```
Singapore-HDB-Price-Analysis/
├── data/
│   └── HDB_resale.csv
├── notebooks/
│   └── hdb_analysis.ipynb
├── reports/
│   └── hdb_analysis.png
├── src/
│   └── data_cleaning.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 🚀 How to Run

```bash
# Clone the repository
git clone https://github.com/unknownAndy123/Singapore-HDB-Price-Analysis.git
cd Singapore-HDB-Price-Analysis

# Install dependencies
pip install -r requirements.txt

# Open the notebook
jupyter notebook notebooks/hdb_analysis.ipynb
```

## 👤 Author

**Andy** — [GitHub](https://github.com/unknownAndy123)

## 📄 License

This project is for educational and portfolio purposes. Data is provided by
data.gov.sg under Singapore's Open Data License.