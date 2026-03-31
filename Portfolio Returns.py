#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan  6 15:34:56 2025

@author: leopera
"""


import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
import seaborn as sns

## Upload of the dataset
file_path = '/Users/leopera/Desktop/Portfolio_return.xlsx'
sheet_name = "Hedging_Results"

data = pd.read_excel(file_path, sheet_name=sheet_name)
data.set_index("Dates", inplace=True)

weight = 0.25

## portfolio returns no fx

portfolio_return = (
    data['China_no_fx'] * weight +
    data['EU_no_fx'] * weight +
    data['BR_no_fx'] * weight +
    data['CZ_no_fx'] * weight
)

data['Portfolio_Return'] = portfolio_return

data['Cumulative_Return'] = (1 + data['Portfolio_Return']).cumprod()
print(data[['Portfolio_Return', 'Cumulative_Return']].head())

# Plot 
plt.figure(figsize=(12, 6))
plt.plot(data.index, data['Cumulative_Return'], label='Cumulative Return', linewidth=2)
plt.title('Cumulative Portfolio Returns', fontsize=16)
plt.xlabel('Date', fontsize=14)
plt.ylabel('Cumulative Return', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.show()


# statistics
total_return = data['Cumulative_Return'].iloc[-1] - 1
sharpe_ratio = data['Portfolio_Return'].mean() / data['Portfolio_Return'].std()
drawdown = (data['Cumulative_Return']/ data['Cumulative_Return'].cummax() - 1).min()

n_periods = data.shape[0]
years = n_periods / 12  # Poiché i dati sono mensili
initial_value = 1  # Assumendo un capitale iniziale di 1
final_value = data['Cumulative_Return'].iloc[-1]
annualized_return = ((final_value / initial_value) ** (1 / years) - 1) * 100

# Stampa dei risultati
print(f"Portfolio Strategy:")
print(f"Total Return: {total_return:.2%}")
print(f"Sharpe Ratio: {sharpe_ratio:.2f}")
print(f"Maximum Drawdown: {drawdown:.2%}")
print(f"Annualized Return: {annualized_return:.2f}%")


## portfolio return fx
portfolio_return_fx = (
    data['China_fx'] * weight +
    data['EU_fx'] * weight +
    data['BR_fx'] * weight +
    data['CZ_fx'] * weight
)

data['Portfolio_Return_fx'] = portfolio_return_fx

data['Cumulative_Return_fx'] = (1 + data['Portfolio_Return_fx']).cumprod()

plt.figure(figsize=(12, 6))
plt.plot(data.index, data['Cumulative_Return_fx'], label='Cumulative Return FX', linewidth=2)
plt.title('Cumulative Portfolio Returns FX', fontsize=16)
plt.xlabel('Date', fontsize=14)
plt.ylabel('Cumulative Return FX', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.show()

total_return_fx = data['Cumulative_Return_fx'].iloc[-1] - 1
sharpe_ratio_fx = data['Portfolio_Return_fx'].mean() / data['Portfolio_Return_fx'].std()
drawdown_fx = (data['Cumulative_Return_fx']/ data['Cumulative_Return_fx'].cummax() - 1).min()

n_periods = data.shape[0]
years = n_periods / 12  # Poiché i dati sono mensili
initial_value = 1  # Assumendo un capitale iniziale di 1
final_value_fx = data['Cumulative_Return_fx'].iloc[-1]
annualized_return_fx = ((final_value_fx / initial_value) ** (1 / years) - 1) * 100

# Stampa dei risultati
print(f" Portfolio Strategy FX:")
print(f"Total Return FX: {total_return_fx:.2%}")
print(f"Sharpe Ratio FX: {sharpe_ratio_fx:.2f}")
print(f"Maximum Drawdown FX: {drawdown_fx:.2%}")
print(f"Annualized Return FX: {annualized_return_fx:.2f}%")

## portfolio return Hedged
portfolio_return_hedged = (
    data['China_hedged'] * weight +
    data['EU_hedged'] * weight +
    data['BR_hedged'] * weight +
    data['CZ_hedged'] * weight
)

data['Portfolio_Return_hedged'] = portfolio_return_hedged

data['Cumulative_Return_hedged'] = (1 + data['Portfolio_Return_hedged']).cumprod()

plt.figure(figsize=(12, 6))
plt.plot(data.index, data['Cumulative_Return_hedged'], label='Cumulative Return Hedged', linewidth=2)
plt.title('Cumulative Portfolio Returns Hedged', fontsize=16)
plt.xlabel('Date', fontsize=14)
plt.ylabel('Cumulative Return Hedged', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()
plt.show()

total_return_hedged = data['Cumulative_Return_hedged'].iloc[-1] - 1
sharpe_ratio_hedged = data['Portfolio_Return_hedged'].mean() / data['Portfolio_Return_hedged'].std()
drawdown_hedged = (data['Cumulative_Return_hedged']/ data['Cumulative_Return_hedged'].cummax() - 1).min()

n_periods = data.shape[0]
years = n_periods / 12  # Poiché i dati sono mensili
initial_value = 1  # Assumendo un capitale iniziale di 1
final_value_hedged = data['Cumulative_Return_hedged'].iloc[-1]
annualized_return_hedged = ((final_value_hedged / initial_value) ** (1 / years) - 1) * 100

# Stampa dei risultati
print(f" Portfolio Strategy Hedged:")
print(f"Total Return Hedged: {total_return_hedged:.2%}")
print(f"Sharpe Ratio Hedged: {sharpe_ratio_hedged:.2f}")
print(f"Maximum Drawdown Hedged: {drawdown_hedged:.2%}")
print(f"Annualized Return Hedged: {annualized_return_hedged:.2f}%")

## PLOT
plt.figure(figsize=(12, 6))

plt.plot(data.index, data['Cumulative_Return'], label='Cumulative Return (No FX)', linewidth=2)
plt.plot(data.index, data['Cumulative_Return_fx'], label='Cumulative Return (FX)', linewidth=2)
plt.plot(data.index, data['Cumulative_Return_hedged'], label='Cumulative Return (Hedged)', linewidth=2)

# Add title and labels
plt.title('Cumulative Portfolio Returns: No FX, FX, and Hedged', fontsize=16)
plt.xlabel('Date', fontsize=14)
plt.ylabel('Cumulative Return', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True)
plt.tight_layout()

# Show the plot
plt.show()



































