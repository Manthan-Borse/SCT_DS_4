# SkillCraft Task 4 - Data Visualization on Accident Dataset
# Author: Manthan Borse
# Dataset Source: https://github.com/navneeta88/SCT_DS_4

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.switch_backend('TkAgg')  # Use TkAgg backend for display

# ✅ Load dataset directly from GitHub (raw link)
url = "https://raw.githubusercontent.com/navneeta88/SCT_DS_4/91aa4b383c9e32b89bee36261438e3095348fc29/Dataset_Task4.csv"
df = pd.read_csv(url)

print("✅ Dataset Loaded Successfully — Shape:", df.shape)
print("\n📊 Sample Records:\n", df.head())

# 🧹 Clean and preprocess data
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

if 'Time' in df.columns:
    df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M', errors='coerce').dt.hour
    df.dropna(subset=['Hour'], inplace=True)

# 🎨 1. Accidents by Severity
plt.figure(figsize=(10, 5))
sns.countplot(x='Severity', data=df, palette='viridis')
plt.title('Accidents by Severity Level')
plt.xlabel('Severity Level')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig('outputs/accidents_by_severity.png')
plt.close()

# 🎨 2. Weather Conditions Distribution
plt.figure(figsize=(10, 6))
weather_counts = df['Weather_Condition'].value_counts().head(10)
sns.barplot(x=weather_counts.values, y=weather_counts.index, palette='coolwarm')
plt.title('Top 10 Weather Conditions During Accidents')
plt.xlabel('Number of Accidents')
plt.ylabel('Weather Condition')
plt.tight_layout()
plt.savefig('outputs/weather_conditions_distribution.png')
plt.close()

# 🎨 3. Accidents by Time of Day
plt.figure(figsize=(10, 5))
sns.countplot(x='Sunrise_Sunset', data=df, palette='magma')
plt.title('Accidents by Time of Day')
plt.xlabel('Time of Day')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig('outputs/accidents_by_time_of_day.png')
plt.close()

# 🎨 4. Traffic Signal Analysis
plt.figure(figsize=(10, 5))
sns.countplot(x='Traffic_Signal', data=df, palette='Set2')
plt.title('Accidents by Traffic Signal Presence')
plt.xlabel('Traffic Signal Present')
plt.ylabel('Number of Accidents')
plt.tight_layout()
plt.savefig('outputs/traffic_signal_analysis.png')
plt.close()

print("\n✅ All graphs have been saved in the 'outputs' folder with the following names:")
print("1. accidents_by_severity.png")
print("2. weather_conditions_distribution.png")
print("3. accidents_by_time_of_day.png")
print("4. traffic_signal_analysis.png")
