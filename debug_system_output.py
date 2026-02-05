"""
Test to see EXACTLY what the trading system returns
"""
import sys
import io
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig
from stock_sector_lookup import detect_sector
import json

# Initialize
config = TwoEngineConfig(
    capital=10_00_000,
    enable_engine1=True,
    enable_engine2=True,
    auto_log_trades=False
)
system = TradingSystemOrchestrator(config)

# Test with ANANDRATHI
symbol = "ANANDRATHI"
sector = detect_sector(symbol)

print(f"Analyzing {symbol}...")
result = system.analyze_stock(symbol, sector=sector, index='NIFTY')

print("\n" + "="*70)
print("RAW RESULT STRUCTURE:")
print("="*70)
print(f"Type: {type(result)}")
print(f"Keys: {result.keys() if isinstance(result, dict) else 'Not a dict'}")
print()

for key, value in result.items():
    print(f"{key}: {type(value).__name__}")
    if key == 'signals' and isinstance(value, list):
        print(f"  Number of signals: {len(value)}")
        for i, sig in enumerate(value):
            print(f"  Signal {i}: {type(sig)}")
            if isinstance(sig, dict):
                for k, v in sig.items():
                    print(f"    {k}: {type(v).__name__}")
    elif not isinstance(value, (list, dict)):
        print(f"  Value: {value}")
    print()

print("="*70)
print("SPECIFIC DATA WE NEED:")
print("="*70)
print(f"current_price: {result.get('current_price', 'NOT FOUND')}")
print(f"regime: {result.get('regime', 'NOT FOUND')}")
print(f"vix: {result.get('vix', 'NOT FOUND')}")
print(f"trend: {result.get('trend', 'NOT FOUND')}")
print(f"volatility: {result.get('volatility', 'NOT FOUND')}")
print(f"Number of signals: {len(result.get('signals', []))}")
