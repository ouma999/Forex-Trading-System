# 💱 Forex Trading System

## Overview
A machine learning system that generates live BUY/SELL signals for 6 forex pairs using technical indicators, macro features and session timing.

## Pairs Covered
- EUR/USD, GBP/USD, USD/JPY, AUD/USD, USD/CHF, XAU/USD (Gold)

## Features
- 57 technical + macro features per pair
- LightGBM ensemble model
- Telegram alert system
- Session-aware signals (London/NY/Tokyo)
- Risk management (Stop Loss + Take Profit)
- 1H timeframe

## Setup
```bash
pip install yfinance ta lightgbm scikit-learn requests schedule pandas numpy
```

## Usage
1. Run `Forex_Trading_System.ipynb` in Google Colab
2. Configure Telegram bot token and chat ID
3. Run daily during London/NY sessions

## Trading Sessions (UTC)
- Tokyo: 00:00 - 09:00
- London: 07:00 - 16:00  
- NY Overlap: 13:00 - 16:00 (BEST)
- New York: 13:00 - 22:00

## Risk Management
- Never risk more than 2% per trade
- Always set Stop Loss before entering
- Lot size: 0.01 per $100 in account
