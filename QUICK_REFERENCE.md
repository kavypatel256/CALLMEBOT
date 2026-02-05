# Quick Reference Card - Human Psychology Upgrade

## One-Minute Overview

Transform technical trading signals into beginner-friendly outputs with a single function call.

---

## Basic Usage

```python
# Import
from trading_engine_upgraded import upgrade_existing_report

# Your existing code (unchanged)
your_report = your_engine.analyze_stock('RELIANCE')

# Add psychology layer (one line!)
human_output = upgrade_existing_report('RELIANCE', your_report)

# Use the enhanced data
print(human_output['recommended_action'])  # "BUY"
print(human_output['worst_case_loss_estimate'])  # "₹500.00 (5.0%)"
```

---

## Output Structure (Quick Reference)

### Top Level
```python
{
  'symbol': str,                        # "RELIANCE"
  'overall_market_state': str,          # Regime
  'overall_risk_environment': str,      # "LOW" | "MEDIUM" | "HIGH"
  'recommended_action': str,            # "BUY" | "SELL" | "WAIT" | "DO NOT TRADE"
  'confidence_percent': float,          # 0-100
  'beginner_safety_status': str,        # Safety message
  'trade_allowed': bool,                # True/False
  'block_trade_reason': str | None,     # Reason if blocked
  'timeframes': dict,                   # See below
  'disclaimer': str                     # Standard disclaimer
}
```

### Per Timeframe (1w, 1d, 15m, etc.)
```python
{
  'clear_action': str,                  # "BUY" | "SELL" | "WAIT" | "DO NOT TRADE"
  'risk_level': str,                    # "LOW" | "MEDIUM" | "HIGH"
  'setup_quality': str,                 # "WEAK" | "FAIR" | "STRONG" | "EXCELLENT"
  'beginner_friendly': bool,            # True/False
  'holding_period_label': str,          # "SCALP" | "INTRADAY" | "SWING" | "POSITION"
  'confidence_percent': float,          # 0-100
  'worst_case_loss_estimate': str,      # "₹500.00 (5.0%)"
  
  # Natural language (4 messages)
  'why_this_trade_summary': str,        # Why to trade
  'what_if_wrong_message': str,         # Exit strategy
  'patience_guidance': str,             # When to quit
  'emotional_safety_message': str,      # Emotional support
  
  # Technical details (preserved)
  'entry_zone': str,                    # "₹2450.00 - ₹2480.00"
  'stop_loss': str,                     # "₹2400.00"
  'targets': list[str],                 # ["₹2550.00", "₹2600.00"]
  'market_regime': str,                 # Original regime
  'trend': str,                         # Trend direction
  'momentum': str,                      # Momentum phase
  'volatility': str,                    # Volatility %
  'raw_indicators': dict,               # RSI, MACD, etc.
  
  # Intelligence
  'market_condition': str,              # "TRENDING" | "RANGEBOUND" | "VOLATILE" | "CHOPPY"
  'trade_suitability': str              # "BEGINNER" | "INTERMEDIATE" | "ADVANCED" | "AVOID"
}
```

---

## Enum Values (All Valid Options)

### Actions
- `BUY` - Enter long position
- `SELL` - Enter short or exit long
- `WAIT` - Be patient, unclear signals
- `DO NOT TRADE` - Too risky, skip entirely

### Risk Levels
- `LOW` - Safe for beginners
- `MEDIUM` - Moderate risk
- `HIGH` - Advanced traders only

### Setup Quality
- `EXCELLENT` - All signals aligned
- `STRONG` - High quality setup
- `FAIR` - Moderate quality
- `WEAK` - Poor quality, avoid

### Holding Periods
- `SCALP` - Minutes to hours
- `INTRADAY` - Single day
- `SWING` - 3-10 days
- `POSITION` - Weeks to months

### Market Conditions
- `TRENDING` - Clear directional movement
- `RANGEBOUND` - Sideways consolidation
- `VOLATILE` - High price swings
- `CHOPPY` - No clear pattern

### Trade Suitability
- `BEGINNER` - Safe for novices
- `INTERMEDIATE` - Some experience needed
- `ADVANCED` - Experts only
- `AVOID` - Don't trade this

---

## Common Code Patterns

### Pattern 1: Basic Integration
```python
from trading_engine_upgraded import HumanCenteredIntelligenceEngine

engine = HumanCenteredIntelligenceEngine(default_capital=10000)
original_report = your_engine.analyze_stock('TCS')
human_output = engine.analyze_with_psychology('TCS', original_report)
```

### Pattern 2: Get JSON for API
```python
json_string = engine.get_json_output('TCS', original_report)
# Returns strict JSON string ready for API response
```

### Pattern 3: Print Human-Friendly Report
```python
engine.print_human_friendly_report(human_output)
# Prints formatted console output with emojis and sections
```

### Pattern 4: Access Specific Fields
```python
# Overall recommendation
action = human_output['recommended_action']
risk = human_output['overall_risk_environment']

# Check if trade is allowed
if not human_output['trade_allowed']:
    print(f"Trade blocked: {human_output['block_trade_reason']}")

# Get specific timeframe data
daily = human_output['timeframes']['1d']
print(f"Daily: {daily['clear_action']} - {daily['risk_level']} risk")
print(f"Why: {daily['why_this_trade_summary']}")
```

### Pattern 5: Custom Capital
```python
# Override default capital for loss calculations
engine = HumanCenteredIntelligenceEngine(default_capital=50000)
# Now worst-case losses calculated based on ₹50,000
```

---

## FastAPI Endpoint (Copy-Paste Ready)

```python
from fastapi import FastAPI
from trading_engine_upgraded import HumanCenteredIntelligenceEngine

app = FastAPI()
engine = HumanCenteredIntelligenceEngine()

@app.post("/analyze")
def analyze(symbol: str, capital: float = 10000):
    original_report = your_engine.analyze_stock(symbol)
    engine.psychology_layer.default_capital = capital
    return engine.analyze_with_psychology(symbol, original_report)
```

Run: `uvicorn filename:app --reload`

---

## Gradio App (Copy-Paste Ready)

```python
import gradio as gr
from trading_engine_upgraded import HumanCenteredIntelligenceEngine

engine = HumanCenteredIntelligenceEngine()

def analyze(symbol, capital):
    report = your_engine.analyze_stock(symbol)
    engine.psychology_layer.default_capital = capital
    output = engine.analyze_with_psychology(symbol, report)
    return output['recommended_action'], output['worst_case_loss_estimate']

gr.Interface(
    fn=analyze,
    inputs=["text", "number"],
    outputs=["text", "text"]
).launch()
```

Run: `python filename.py`

---

## Testing Commands

```bash
# Run all automated tests
$env:PYTHONIOENCODING='utf-8'; python test_upgrade.py

# Run demo with mock data
$env:PYTHONIOENCODING='utf-8'; python demo_complete.py

# Quick integration test
python QUICKSTART.py
```

---

## Key Files Location

```
c:/python/human_psychology/
├── Core Modules
│   ├── human_psychology_layer.py
│   ├── natural_language_engine.py
│   ├── timeframe_intelligence.py
│   ├── safety_layer.py
│   └── trading_engine_upgraded.py
├── Testing & Demo
│   ├── test_upgrade.py
│   ├── demo_complete.py
│   └── demo_output.json
└── Documentation
    ├── README.md
    ├── INTEGRATION_GUIDE.md
    └── FINAL_SUMMARY.md
```

---

## Troubleshooting Quick Fixes

**Issue:** ModuleNotFoundError for trading_engine_original  
**Fix:** Create `trading_engine_original.py` with your engine code

**Issue:** KeyError in original_report  
**Fix:** Ensure your engine returns dict with: fusion_result, strategies, engine_details, current_price

**Issue:** Unicode errors in console  
**Fix:** Run with `$env:PYTHONIOENCODING='utf-8';`

**Issue:** Wrong loss amounts  
**Fix:** Check `default_capital` parameter (default: ₹10,000)

---

## Performance Tips

1. **Cache results:** Use `@lru_cache` for same-day analysis
2. **Async endpoints:** Use FastAPI async for parallel requests
3. **Multiple workers:** Run with Gunicorn `-w 4` for production
4. **Reduce data fetch:** Your original engine's yfinance calls are the bottleneck

---

## Remember

✅ **Zero core logic changes** - Your trading algorithms are untouched  
✅ **Wrapper pattern** - Only enriches outputs, doesn't modify  
✅ **Production ready** - All tests passed, fully documented  
✅ **Beginner friendly** - Jargon-free, risk-first, safety-focused  

---

## Support Resources

- Full docs: `README.md`
- Deployment: `INTEGRATION_GUIDE.md`  
- Test results: `test_upgrade.py` output
- Live example: `demo_output.json`
- Overview: `FINAL_SUMMARY.md`

---

**Version:** 4.0 - Human-Centered Edition  
**Last Updated:** February 2, 2026
