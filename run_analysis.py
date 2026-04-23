"""
Seattle Weather Data Analysis (2012-2015)
Source: NOAA (National Oceanic and Atmospheric Administration)
Accessed via vega_datasets library
Real weather data: 1,461 days of observations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

os.makedirs('images', exist_ok=True)

# Configure style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11

# Weather-themed color palette
weather_colors = {
    'sun': '#FFD60A',
    'rain': '#4361EE',
    'drizzle': '#7209B7',
    'snow': '#90E0EF',
    'fog': '#8D99AE'
}
theme_colors = ['#023E8A', '#0077B6', '#00B4D8', '#90E0EF', '#CAF0F8']

# Load data
df = pd.read_csv('seattle_weather.csv')
df['date'] = pd.to_datetime(df['date'])
print(f'Loaded: {df.shape[0]} days of real weather data')
print(f'Period: {df["date"].min().date()} to {df["date"].max().date()}')

# ============ Feature Engineering ============
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['month_name'] = df['date'].dt.month_name()
df['day_of_year'] = df['date'].dt.dayofyear
df['season'] = df['month'].apply(lambda m:
    'Winter' if m in [12, 1, 2] else
    'Spring' if m in [3, 4, 5] else
    'Summer' if m in [6, 7, 8] else 'Fall')

# Temperature range
df['temp_range'] = df['temp_max'] - df['temp_min']
df['temp_avg'] = (df['temp_max'] + df['temp_min']) / 2

print(f'\nFeatures after engineering: {df.shape[1]}')

# ============ VIZ 1: Weather Type Distribution ============
weather_counts = df['weather'].value_counts()

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Bar chart
bars = axes[0].bar(weather_counts.index, weather_counts.values,
                    color=[weather_colors[w] for w in weather_counts.index],
                    edgecolor='black')
axes[0].set_title('Weather Type Frequency (2012-2015)',
                   fontsize=14, fontweight='bold', pad=15)
axes[0].set_xlabel('Weather Type', fontsize=12)
axes[0].set_ylabel('Number of Days', fontsize=12)
axes[0].grid(axis='y', alpha=0.3)

for bar, val in zip(bars, weather_counts.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, val + 15,
                  f'{val}\n({val/len(df)*100:.1f}%)',
                  ha='center', fontsize=10, fontweight='bold')

# Pie chart
axes[1].pie(weather_counts.values, labels=weather_counts.index,
            autopct='%1.1f%%',
            colors=[weather_colors[w] for w in weather_counts.index],
            startangle=90, wedgeprops={'edgecolor': 'white', 'linewidth': 2})
axes[1].set_title('Weather Distribution', fontsize=14, fontweight='bold', pad=15)

plt.tight_layout()
plt.savefig('images/01_weather_distribution.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 01_weather_distribution.png')

# ============ VIZ 2: Monthly Average Temperature ============
monthly_temp = df.groupby('month').agg({
    'temp_max': 'mean',
    'temp_min': 'mean',
    'temp_avg': 'mean'
}).round(2)

month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
               'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

fig, ax = plt.subplots(figsize=(14, 7))
ax.fill_between(month_names, monthly_temp['temp_min'], monthly_temp['temp_max'],
                 alpha=0.3, color=theme_colors[1], label='Temp Range')
ax.plot(month_names, monthly_temp['temp_max'], marker='o', linewidth=2.5,
        markersize=8, color='#E63946', label='Max Temp')
ax.plot(month_names, monthly_temp['temp_min'], marker='o', linewidth=2.5,
        markersize=8, color='#003049', label='Min Temp')
ax.plot(month_names, monthly_temp['temp_avg'], marker='s', linewidth=2.5,
        markersize=8, color='#06A77D', label='Avg Temp', linestyle='--')

ax.set_title('Monthly Temperature Patterns in Seattle',
              fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Temperature (°C)', fontsize=12)
ax.legend(fontsize=11, loc='upper left')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('images/02_monthly_temperature.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 02_monthly_temperature.png')

# ============ VIZ 3: Precipitation by Month ============
monthly_precip = df.groupby('month').agg({
    'precipitation': ['sum', 'mean', 'max']
}).round(2)
monthly_precip.columns = ['total', 'mean', 'max']

fig, ax1 = plt.subplots(figsize=(14, 7))

x = np.arange(len(month_names))
bars = ax1.bar(x, monthly_precip['total'], color=theme_colors[1],
                edgecolor='black', alpha=0.8, label='Total Precipitation')
ax1.set_xlabel('Month', fontsize=12)
ax1.set_ylabel('Total Precipitation (mm)', fontsize=12, color=theme_colors[1])
ax1.set_xticks(x)
ax1.set_xticklabels(month_names)
ax1.tick_params(axis='y', labelcolor=theme_colors[1])
ax1.grid(axis='y', alpha=0.3)

for bar, val in zip(bars, monthly_precip['total']):
    ax1.text(bar.get_x() + bar.get_width()/2, val + 5,
              f'{val:.0f}', ha='center', fontsize=9, fontweight='bold')

ax2 = ax1.twinx()
ax2.plot(x, monthly_precip['mean'], marker='o', linewidth=2.5, markersize=8,
         color='#E63946', label='Daily Average')
ax2.set_ylabel('Daily Average Precipitation (mm)', fontsize=12, color='#E63946')
ax2.tick_params(axis='y', labelcolor='#E63946')

ax1.set_title('Monthly Precipitation Analysis in Seattle',
               fontsize=14, fontweight='bold', pad=15)

# Combined legend
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper center', fontsize=11)

plt.tight_layout()
plt.savefig('images/03_monthly_precipitation.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 03_monthly_precipitation.png')

# ============ VIZ 4: Seasonal Analysis ============
season_stats = df.groupby('season').agg({
    'temp_avg': 'mean',
    'precipitation': 'mean',
    'wind': 'mean'
}).round(2)
season_stats = season_stats.reindex(['Winter', 'Spring', 'Summer', 'Fall'])

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Temperature
axes[0].bar(season_stats.index, season_stats['temp_avg'],
            color=['#90E0EF', '#06A77D', '#FFD60A', '#F77F00'], edgecolor='black')
axes[0].set_title('Average Temperature by Season',
                   fontsize=13, fontweight='bold', pad=15)
axes[0].set_ylabel('Temperature (°C)', fontsize=11)
axes[0].grid(axis='y', alpha=0.3)
for i, v in enumerate(season_stats['temp_avg']):
    axes[0].text(i, v + 0.3, f'{v:.1f}°C', ha='center', fontsize=11, fontweight='bold')

# Precipitation
axes[1].bar(season_stats.index, season_stats['precipitation'],
            color=['#90E0EF', '#06A77D', '#FFD60A', '#F77F00'], edgecolor='black')
axes[1].set_title('Average Daily Precipitation by Season',
                   fontsize=13, fontweight='bold', pad=15)
axes[1].set_ylabel('Precipitation (mm)', fontsize=11)
axes[1].grid(axis='y', alpha=0.3)
for i, v in enumerate(season_stats['precipitation']):
    axes[1].text(i, v + 0.1, f'{v:.1f}', ha='center', fontsize=11, fontweight='bold')

# Wind
axes[2].bar(season_stats.index, season_stats['wind'],
            color=['#90E0EF', '#06A77D', '#FFD60A', '#F77F00'], edgecolor='black')
axes[2].set_title('Average Wind Speed by Season',
                   fontsize=13, fontweight='bold', pad=15)
axes[2].set_ylabel('Wind Speed (m/s)', fontsize=11)
axes[2].grid(axis='y', alpha=0.3)
for i, v in enumerate(season_stats['wind']):
    axes[2].text(i, v + 0.05, f'{v:.1f}', ha='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('images/04_seasonal_analysis.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 04_seasonal_analysis.png')

# ============ VIZ 5: Weather Heatmap (Year-Month) ============
heatmap_data = df.groupby(['year', 'month'])['temp_avg'].mean().unstack()

fig, ax = plt.subplots(figsize=(14, 6))
sns.heatmap(heatmap_data, annot=True, fmt='.1f', cmap='RdYlBu_r',
            linewidths=1, linecolor='white',
            cbar_kws={'label': 'Avg Temperature (°C)'}, ax=ax)
ax.set_title('Average Temperature Heatmap (Year × Month)',
              fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Month', fontsize=12)
ax.set_ylabel('Year', fontsize=12)
ax.set_xticklabels(month_names, rotation=0)
plt.tight_layout()
plt.savefig('images/05_temperature_heatmap.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 05_temperature_heatmap.png')

# ============ VIZ 6: Weather vs Temperature ============
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Temperature by weather type
weather_order = ['sun', 'drizzle', 'rain', 'fog', 'snow']
sns.boxplot(data=df, x='weather', y='temp_avg', order=weather_order,
            palette=[weather_colors[w] for w in weather_order], ax=axes[0],
            hue='weather', legend=False)
axes[0].set_title('Temperature Distribution by Weather Type',
                   fontsize=14, fontweight='bold', pad=15)
axes[0].set_xlabel('Weather Type', fontsize=12)
axes[0].set_ylabel('Average Temperature (°C)', fontsize=12)
axes[0].grid(axis='y', alpha=0.3)

# Precipitation by weather type
sns.boxplot(data=df, x='weather', y='precipitation', order=weather_order,
            palette=[weather_colors[w] for w in weather_order], ax=axes[1],
            hue='weather', legend=False)
axes[1].set_title('Precipitation by Weather Type',
                   fontsize=14, fontweight='bold', pad=15)
axes[1].set_xlabel('Weather Type', fontsize=12)
axes[1].set_ylabel('Precipitation (mm)', fontsize=12)
axes[1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('images/06_weather_patterns.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 06_weather_patterns.png')

# ============ VIZ 7: Daily Temperature Timeline ============
fig, ax = plt.subplots(figsize=(16, 7))

# Rolling 30-day average for smoother trend
df_sorted = df.sort_values('date')
df_sorted['temp_rolling'] = df_sorted['temp_avg'].rolling(window=30, center=True).mean()

ax.plot(df_sorted['date'], df_sorted['temp_avg'],
        color='lightblue', alpha=0.4, linewidth=0.5, label='Daily')
ax.plot(df_sorted['date'], df_sorted['temp_rolling'],
        color='#E63946', linewidth=2.5, label='30-Day Rolling Avg')
ax.fill_between(df_sorted['date'], df_sorted['temp_rolling'].fillna(0),
                 alpha=0.2, color='#E63946')

ax.set_title('Seattle Daily Temperature (2012-2015)',
              fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Date', fontsize=12)
ax.set_ylabel('Average Temperature (°C)', fontsize=12)
ax.legend(fontsize=11)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('images/07_daily_timeline.png', dpi=100, bbox_inches='tight')
plt.close()
print('Saved: 07_daily_timeline.png')

# Save cleaned data
df.to_csv('seattle_weather_processed.csv', index=False)

# Print insights
print('\n' + '='*50)
print('KEY INSIGHTS - REAL WEATHER DATA')
print('='*50)
print(f'Total observation days: {len(df):,}')
print(f'Years: {df["year"].min()}-{df["year"].max()}')
print(f'\nWeather frequency:')
print(df['weather'].value_counts())
print(f'\nRainy days (rain + drizzle): {((df["weather"] == "rain") | (df["weather"] == "drizzle")).sum()} days')
print(f'Sunny days: {(df["weather"] == "sun").sum()} days')
print(f'\nAverage temperature: {df["temp_avg"].mean():.1f}°C')
print(f'Hottest day: {df["temp_max"].max()}°C on {df.loc[df["temp_max"].idxmax(), "date"].date()}')
print(f'Coldest day: {df["temp_min"].min()}°C on {df.loc[df["temp_min"].idxmin(), "date"].date()}')
print(f'\nTotal precipitation: {df["precipitation"].sum():.0f} mm')
print(f'Annual avg precipitation: {df["precipitation"].sum()/4:.0f} mm/year')
