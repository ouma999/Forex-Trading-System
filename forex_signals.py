
import yfinance as yf
import pandas as pd
import numpy as np
import ta
import pickle
import requests
import schedule
import time
import warnings
from datetime import datetime
warnings.filterwarnings('ignore')

# ── Config — replace with your values ────────────────────────────────
BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'
CHAT_ID   = 'YOUR_TELEGRAM_CHAT_ID'

# ── Load model ────────────────────────────────────────────────────────
with open('forex_model.pkl', 'rb') as f:
    saved        = pickle.load(f)
    model        = saved['model']
    scaler       = saved['scaler']
    feature_cols = saved['feature_cols']

print("✅ Model loaded! Starting signal checker...")
