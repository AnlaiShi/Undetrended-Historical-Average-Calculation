# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 11:19:45 2025

@author: ASHI
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from importlib import util as import_util

# expand the maximum display width
pd.set_option('display.width', 200)   
pd.set_option('display.max_columns', None)

#%%


file_path = r"C:\Users\ASHI\Desktop\11.18.2025\Undetrended Historical Average.xlsx"

all_sheets = pd.read_excel(file_path, sheet_name=None)

print(all_sheets.keys())

# Print all sheet names
print("The following sheets were found:")
for name in all_sheets.keys():
    print(f" - {name}")

print("\n==============================\n")

# Loop through each sheet and print the first few rows
for name, df in all_sheets.items():
    print(f"Location: {name}")
    print(df.head())  # show the first 5 rows
    print("\n------------------------------\n")
    
    
#%%
for city, df in all_sheets.items():
    df_plot = df.set_index("Years")

    plt.figure(figsize=(10, 6))
    for year_label in df_plot.index:
        plt.plot(df_plot.columns, df_plot.loc[year_label], marker='o', label=year_label)

    plt.title(f"{city} HDD Averages")
    plt.xlabel("Month")
    plt.ylabel("HDD")
    plt.legend(title="Average Type")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

#%%

# 1) Read Excel file
file_path = r"C:\Users\ASHI\Desktop\11.18.2025\Undetrended Historical Average.xlsx"
all_sheets = pd.read_excel(file_path, sheet_name=None)

# 2) Select months to include
selected_months = ["Nov", "Dec", "Jan", "Feb_28", "Mar"]

# 3) Create output folder for saving plots
output_dir = Path(file_path).parent / "Undetrended_HDD_Plots_NovMar"
output_dir.mkdir(exist_ok=True)

# 4) Loop through each sheet (city)
for city, df in all_sheets.items():
    if "Years" not in df.columns:
        continue  # Skip if the sheet has no 'Years' column

    # Keep only the months that exist in this sheet
    months = [m for m in selected_months if m in df.columns]
    if not months:
        continue

    # Set 'Years' as index
    df_plot = df.set_index("Years")

    # 5) Start plotting
    plt.figure(figsize=(12, 7))

    for year_label in df_plot.index:
        plt.plot(
            months,                               # x-axis: months
            df_plot.loc[year_label, months],      # y-axis: HDD values
            marker="o",
            markersize=8,                         # larger points
            markeredgecolor="black",              # black outline around markers
            markeredgewidth=0.8,
            linewidth=2.5,                        # thicker lines
            alpha=0.9,                            # slightly transparent
            label=year_label
        )

    # 6) Chart styling
    plt.title(f"{city} HDD Averages (Nov–Mar)", fontsize=14, weight="bold")
    plt.xlabel("Month", fontsize=12)
    plt.ylabel("HDD", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.6)

    # Legend on the right
    plt.legend(title="Average Type", bbox_to_anchor=(1.05, 1), loc="upper left")

    # Automatically expand Y-axis range for better visibility
    y_min = df_plot[months].min().min()
    y_max = df_plot[months].max().max()
    plt.ylim(y_min - 0.1 * (y_max - y_min), y_max + 0.1 * (y_max - y_min))

    plt.tight_layout()
    
    output_file = output_dir / f"{city}_HDD_NovMar.png"
    plt.savefig(output_file, dpi=150)
    print(f"✅ Saved: {output_file}")

    # Show the plot
    plt.show()


























    
    