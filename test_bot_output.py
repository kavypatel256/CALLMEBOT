"""
Test the format_simple function to see exact output
"""
import sys
import io
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Import without running bot
import yfinance as yf

# Test with ANANDRATHI
symbol = "ANANDRATHI"
capital = 10000

print(f"Testing with {symbol} and capital Rs {capital:,.0f}")
print("="*50)

# Get real price
try:
    ticker = yf.Ticker(f"{symbol}.NS")
    hist = ticker.history(period='1d')
    if not hist.empty:
        current_price = hist['Close'].iloc[-1]
        print(f"✅ Got price from .NS: Rs {current_price:.2f}")
    else:
        ticker = yf.Ticker(f"{symbol}.BO")
        hist = ticker.history(period='1d')
        current_price = hist['Close'].iloc[-1] if not hist.empty else 0
        print(f"✅ Got price from .BO: Rs {current_price:.2f}")
except Exception as e:
    print(f"❌ Error getting price: {e}")
    current_price = 0

print(f"\nCurrent Price: Rs {current_price:.2f}")

# Calculate Engine 1
e1_entry = current_price * 1.02 if current_price > 0 else 100
e1_sl = e1_entry * 0.97
e1_target = e1_entry * 1.08

print(f"\nEngine 1:")
print(f"  Entry: Rs {e1_entry:.2f}")
print(f"  SL: Rs {e1_sl:.2f}")
print(f"  Target: Rs {e1_target:.2f}")

# Calculate with capital
invest1 = capital * 0.30
shares1 = int(invest1 / e1_entry)
actual_invest1 = shares1 * e1_entry
profit1 = shares1 * (e1_target - e1_entry)

print(f"\nWith your capital of Rs {capital:,.0f}:")
print(f"  Invest 30% = Rs {invest1:,.0f}")
print(f"  Buy {shares1} shares @ Rs {e1_entry:.2f}")
print(f"  Actual investment: Rs {actual_invest1:,.0f}")
print(f"  Expected Profit: Rs {profit1:,.0f}")

print("\n" + "="*50)
print("Does this look correct?")
