# 🌦️ Seattle Weather Data Analysis (2012-2015)

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)
![Data Source](https://img.shields.io/badge/Source-NOAA-orange.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

> Comprehensive analysis of **4 years of real weather data** from Seattle, USA using Python. This project explores weather patterns, seasonal trends, and challenges the common stereotype about Seattle being perpetually rainy.

---

## 📊 Dataset Information

- **Source:** NOAA (National Oceanic and Atmospheric Administration)
- **Accessed via:** `vega_datasets` Python library
- **Records:** 1,461 days (4 complete years)
- **Period:** January 1, 2012 — December 31, 2015
- **Features:** Date, Precipitation (mm), Max Temperature (°C), Min Temperature (°C), Wind Speed (m/s), Weather Type

---

## 🎯 Project Objectives

- Study weather patterns in Seattle over a 4-year period
- Analyze seasonal variations in temperature and precipitation
- Investigate the relationship between weather types and meteorological measurements
- Challenge common stereotypes about Seattle's weather
- Provide insights for tourism, agriculture, and energy planning

---

## 🛠️ Tools & Libraries

- **Python 3.9+**
- **Pandas** — Data manipulation
- **NumPy** — Numerical computations
- **Matplotlib & Seaborn** — Data visualization
- **Jupyter Notebook** — Interactive analysis

---

## 🧹 Data Processing

The dataset was remarkably clean (no missing values, no duplicates). Focus was on **feature engineering**:

| New Feature | Description |
|-------------|-------------|
| `year`, `month`, `month_name` | Temporal components |
| `season` | Winter / Spring / Summer / Fall |
| `temp_avg` | Average of min/max temperature |
| `temp_range` | Daily temperature variation |
| `day_of_year` | 1-365 indexing |

---

## 📈 Key Findings

### 🌤️ Weather Distribution (Challenging the Stereotype!)

| Weather Type | Days | Percentage |
|-------------|------|------------|
| ☀️ Sun | 714 | **48.9%** |
| 🌫️ Fog | 411 | 28.1% |
| 🌧️ Rain | 259 | 17.7% |
| 💧 Drizzle | 54 | 3.7% |
| ❄️ Snow | 23 | 1.6% |

### 🔑 Top Insights

**1. Seattle Is Actually Sunny!**  
Contrary to popular belief, 48.9% of days in Seattle are sunny. Only 21.4% are rainy (rain + drizzle combined). The city's reputation for constant rain is largely a myth.

**2. Fog Is a Major Factor**  
At 28.1%, foggy days are more common than rainy ones — a less-known aspect of Seattle's climate.

**3. Seasonal Patterns Are Strong**  
Summer (June-August) is warmest and driest; Winter (December-February) sees most precipitation.

**4. Moderate Temperatures Year-Round**  
Annual average: 12.3°C, with rare extremes due to Pacific Ocean moderation.

**5. Temperature Extremes on Record**
- 🔥 Hottest day: **35.6°C** (August 11, 2014)
- 🥶 Coldest day: **-7.1°C** (December 7, 2013)

**6. Annual Precipitation: 1,106 mm/year**  
Higher than U.S. average, but concentrated in winter months.

---

## 📊 Visualizations

### Weather Type Distribution
![Weather Distribution](images/01_weather_distribution.png)

### Monthly Temperature Patterns
![Monthly Temperature](images/02_monthly_temperature.png)

### Seasonal Analysis
![Seasonal Analysis](images/04_seasonal_analysis.png)

### Temperature Heatmap
![Heatmap](images/05_temperature_heatmap.png)

---

## 💡 Practical Applications

- **Tourism Planning:** Best time to visit Seattle is June-September
- **Agriculture:** Precipitation patterns inform crop selection
- **Machine Learning:** Excellent dataset for classification problems (predicting weather type)
- **Energy Management:** Seasonal temperature patterns help optimize energy consumption
- **Urban Planning:** Understanding fog patterns aids in transportation safety

---

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn vega_datasets jupyter

# Run the notebook
jupyter notebook Weather_Analysis.ipynb

# Or run the script
python run_analysis.py
```

---

## 📁 Project Structure

```
seattle-weather-analysis/
│
├── Weather_Analysis.ipynb        # Main analysis notebook
├── run_analysis.py               # Standalone script
├── seattle_weather.csv           # Original NOAA dataset
├── seattle_weather_processed.csv # Processed dataset
├── images/                       # 7 visualizations
├── requirements.txt              # Dependencies
└── README.md                     # This file
```

---

## 👤 About the Developer

**[Mennatullah Mourad]**  
Data Analyst | Python Developer  
Specialized in Data Cleaning, Analysis, and Visualization

📧 mennamourad963@gmail.com 
🔗 [www.linkedin.com/in/mennatullah-mourad-13384b36a]

---

## 📄 License

MIT License — Feel free to use and reference this analysis.

---

⭐ **Found this interesting? Give it a star!**
