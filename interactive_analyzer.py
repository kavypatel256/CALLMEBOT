"""
SMART INTERACTIVE ANALYZER
Just type stock symbol - Get complete analysis!

Features:
- Auto-detects sector
- Shows BIG PROFIT vs SMALL PROFIT opportunities
- Recommends holding period
- Clear actionable insights
"""

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig
from market_regime_filter import MarketRegimeFilter
from data_fetcher import IndianStockDataFetcher
from stock_eligibility_validator import StockEligibilityValidator
from stock_sector_lookup import detect_sector, STOCK_SECTORS
import yfinance as yf



def analyze_smart(symbol, capital=None):
    """Smart analysis with auto-sector and profit opportunities"""
    
    # Auto-detect sector
    sector = detect_sector(symbol)
    
    print(f"\n{'='*80}")
    print(f"📊 ANALYZING: {symbol}")
    print(f"📁 Sector: {sector} (auto-detected)")
    print(f"{'='*80}")
    
    # Fetch data
    fetcher = IndianStockDataFetcher()
    data = fetcher.fetch_stock_data(symbol)
    index_data = fetcher.fetch_index_data("NIFTY")
    vix = fetcher.get_current_vix()
    
    if data is None:
        print("❌ Failed to fetch data. Check symbol name.")
        print("💡 Tip: Use NSE symbols (e.g., RELIANCE, TCS, HDFCBANK)\n")
        return None
    
    # Get regime
    regime_filter = MarketRegimeFilter()
    regime = regime_filter.analyze_regime(data, index_data)
    
    latest = data.iloc[-1]
    
    # Basic Info
    print(f"\n💰 CURRENT PRICE: ₹{latest['Close']:.2f}")
    print(f"📊 VIX: {vix:.1f} ({'Low Volatility ✅' if vix < 15 else 'Moderate Volatility ⚠️' if vix < 20 else 'High Volatility 🔴'})")
    print(f"\n🎯 MARKET REGIME: {regime.direction.value}")
    
    # Check liquidity
    validator = StockEligibilityValidator()
    eligibility = validator.validate_stock(symbol, data, index_data=index_data, sector=sector)
    
    print(f"\n💧 LIQUIDITY STATUS:")
    print(f"   Turnover: ₹{eligibility.avg_turnover_cr:.1f}Cr/day {'✅' if eligibility.turnover_check else '⚠️'}")
    print(f"   Spread: {eligibility.estimated_spread_pct:.2f}% {'✅' if eligibility.spread_check else '⚠️'}")
    if eligibility.warnings:
        for warning in eligibility.warnings:
            print(f"   ⚠️ {warning}")
    
    # Eligibility
    long_eligible = regime.eligible_for_long
    short_eligible = regime.eligible_for_short
    
    print(f"\n{'='*80}")
    if long_eligible:
        print("🟢 LONG TRADE OPPORTUNITY: ✅ YES")
    elif short_eligible:
        print("🔴 SHORT TRADE OPPORTUNITY: ✅ YES")
    else:
        print("⚠️ TRADE OPPORTUNITY: ❌ NOT YET")
    print(f"{'='*80}")
    
    # Profit Opportunities
    print(f"\n💵 PROFIT OPPORTUNITIES:")
    
    if long_eligible or short_eligible:
        print(f"\n   🎯 ENGINE 1: SMALL & QUICK PROFITS")
        print(f"      Strategy: Fixed target, high accuracy")
        print(f"      Target: 0.8R to 1.3R (Quick wins)")
        print(f"      Risk per trade: 0.25% - 0.50%")
        print(f"      Holding Period: 2-5 days (SWING)")
        print(f"      Win Rate Required: ≥70%")
        print(f"      Best For: Consistent small gains, capital preservation")
        
        print(f"\n   🚀 ENGINE 2: BIG RUNNER PROFITS")
        print(f"      Strategy: Partial exits + trailing stop")
        print(f"      Target: 40-80%+ (Let winners run)")
        print(f"      Risk per trade: 0.50% - 0.75%")
        print(f"      Holding Period: 2-4 weeks (POSITIONAL)")
        print(f"      Win Rate Required: ≥65%")
        print(f"      Best For: Capturing major moves, trending markets")
        
        print(f"\n   💡 RECOMMENDATION:")
        if regime.score >= 70:
            print(f"      🔥 Strong regime (Score: {regime.score}/100)")
            print(f"      ➜ Good for BOTH engines")
            print(f"      ➜ Engine 2 preferred for max profit potential")
        else:
            print(f"      ⚠️ Moderate regime (Score: {regime.score}/100)")
            print(f"      ➜ Engine 1 preferred (safer, quick exits)")
    else:
        print(f"   ❌ No opportunities available right now")
    
    # Key Levels
    print(f"\n📏 KEY PRICE LEVELS:")
    print(f"   Current:    ₹{latest['Close']:.2f}")
    print(f"   EMA20:      ₹{latest['EMA20']:.2f} ({((latest['Close'] - latest['EMA20'])/latest['EMA20']*100):+.2f}%)")
    print(f"   EMA50:      ₹{latest['EMA50']:.2f} ({((latest['Close'] - latest['EMA50'])/latest['EMA50']*100):+.2f}%)")
    print(f"   EMA200:     ₹{latest['EMA200']:.2f} ({((latest['Close'] - latest['EMA200'])/latest['EMA200']*100):+.2f}%)")
    
    if 'RSI' in data.columns:
        rsi = latest['RSI']
        print(f"   RSI:        {rsi:.1f}", end="")
        if rsi > 70:
            print(" 🔥 Overbought (Watch for reversal)")
        elif rsi < 30:
            print(" ❄️ Oversold (Watch for bounce)")
        else:
            print(" ✅ Neutral (Healthy)")
    
    # What's Next - PREDICTIVE OPPORTUNITIES
    print(f"\n🎯 NEXT TRADING OPPORTUNITIES:")
    
    if long_eligible or short_eligible:
        print(f"   ✅ Stock is READY for trades NOW!")
        print(f"   💡 Watch for these setups:")
        if long_eligible:
            print(f"      • Pullback to EMA20/EMA50 + bounce")
            print(f"      • VWAP reclaim with volume")
            print(f"      • Tight range breakout")
        else:
            print(f"      • Resistance rejections")
            print(f"      • Failed breakouts")
        
        print(f"\n   📊 Checking for active signals...")
        
        # Check for actual signals
        system = TradingSystemOrchestrator(TwoEngineConfig(capital=10_00_000))
        result = system.analyze_stock(symbol, sector=sector)
        
        if result.get('signals'):
            print(f"\n   🎉 {len(result['signals'])} ACTIVE SIGNAL(S) FOUND!\n")
            print(f"{'='*80}")
            for signal_data in result['signals']:
                print(signal_data['text'])
                print(f"{'='*80}")
        else:
            print(f"   ⏳ Eligible but waiting for specific setup trigger")
            
    else:
        # Not eligible - show PREDICTIVE opportunities
        print(f"   ⏳ Not eligible yet. Here are PREDICTED opportunities:\n")
        
        # Calculate potential setups
        price_gap = ((latest['EMA200'] - latest['Close']) / latest['Close']) * 100
        
        if price_gap > 0:
            # Price below EMA200 - show LONG opportunities
            print(f"   📈 LONG OPPORTUNITIES (When Price Rises):\n")
            
            # Short-term setup (Engine 1 style)
            short_term_entry = latest['EMA200']
            short_term_sl = short_term_entry * 0.985  # 1.5% stop
            short_term_tp = short_term_entry * 1.012  # 1.2% target (0.8R)
            short_term_rr = (short_term_tp - short_term_entry) / (short_term_entry - short_term_sl)
            
            print(f"   🎯 SHORT-TERM TRADE (Quick Profit, 2-5 days):")
            print(f"      WHEN: Price crosses above ₹{short_term_entry:.2f} (EMA200)")
            print(f"      ENTRY: ₹{short_term_entry:.2f}")
            print(f"      TARGET: ₹{short_term_tp:.2f} (+{((short_term_tp-short_term_entry)/short_term_entry*100):.2f}%)")
            print(f"      STOP LOSS: ₹{short_term_sl:.2f} (-{((short_term_entry-short_term_sl)/short_term_entry*100):.2f}%)")
            print(f"      RISK:REWARD = 1:{short_term_rr:.1f}")
            print(f"      PROBABILITY NEEDED: ≥70%")
            print(f"      💡 This is Engine 1 setup - Safe & Consistent")
            
            print(f"\n   🚀 LONG-TERM TRADE (Big Profit, 2-4 weeks):")
            # Long-term setup (Engine 2 style)
            long_term_entry = latest['EMA200'] * 1.02  # Enter after confirmation
            long_term_sl = long_term_entry * 0.975  # 2.5% stop
            long_term_tp = long_term_entry * 1.10  # 10% target
            long_term_rr = (long_term_tp - long_term_entry) / (long_term_entry - long_term_sl)
            
            print(f"      WHEN: Price sustains above ₹{latest['EMA200']:.2f} AND")
            print(f"            EMA50 crosses above EMA200")
            print(f"      ENTRY: ₹{long_term_entry:.2f}")
            print(f"      TARGET 1: ₹{long_term_entry*1.05:.2f} (+5%, book 50%)")
            print(f"      TARGET 2: ₹{long_term_tp:.2f} (+{((long_term_tp-long_term_entry)/long_term_entry*100):.1f}%, trail rest)")
            print(f"      STOP LOSS: ₹{long_term_sl:.2f} (-{((long_term_entry-long_term_sl)/long_term_entry*100):.2f}%)")
            print(f"      RISK:REWARD = 1:{long_term_rr:.1f}")
            print(f"      PROBABILITY NEEDED: ≥65%")
            print(f"      💡 This is Engine 2 setup - Big Runner Potential")
            
            # Current distance
            current_gap = ((short_term_entry - latest['Close']) / latest['Close']) * 100
            print(f"\n   📊 CURRENT STATUS:")
            print(f"      Price is ₹{latest['Close']:.2f}")
            print(f"      Needs to rise {current_gap:.2f}% to trigger SHORT-TERM setup")
            if latest['Close'] < latest['EMA20']:
                print(f"      ⏱️ Estimated wait: 2-4 weeks (currently in downtrend)")
            elif latest['Close'] < latest['EMA50']:
                print(f"      ⏱️ Estimated wait: 1-2 weeks (recovery phase)")
            else:
                print(f"      ⏱️ Estimated wait: 3-7 days (close to breakout!)")
                
        else:
            # Price above EMA200 but not eligible - show what's needed
            print(f"   📊 CURRENTLY ABOVE EMA200 BUT WAITING FOR:\n")
            
            # Check what's missing
            ema50_gap = ((latest['EMA200'] - latest['EMA50']) / latest['EMA50']) * 100
            
            if ema50_gap > 0:
                print(f"   ⏳ Need EMA50 to cross above EMA200")
                print(f"      Current gap: {abs(ema50_gap):.2f}%")
                print(f"      EMA50: ₹{latest['EMA50']:.2f}")
                print(f"      EMA200: ₹{latest['EMA200']:.2f}")
                
                # Predict when EMAs will cross
                print(f"\n   🎯 ONCE EMAs ALIGN:")
                
                # Short-term opportunity
                potential_entry = latest['Close'] * 0.98  # Pullback to EMA20
                potential_sl = potential_entry * 0.985
                potential_tp = potential_entry * 1.012
                potential_rr = (potential_tp - potential_entry) / (potential_entry - potential_sl)
                
                print(f"\n   💰 SHORT-TERM TRADE (Pullback Setup):")
                print(f"      WHEN: Price pulls back to ₹{potential_entry:.2f} (near EMA20)")
                print(f"      ENTRY: ₹{potential_entry:.2f}")
                print(f"      TARGET: ₹{potential_tp:.2f} (+{((potential_tp-potential_entry)/potential_entry*100):.2f}%)")
                print(f"      STOP LOSS: ₹{potential_sl:.2f}")
                print(f"      RISK:REWARD = 1:{potential_rr:.1f}")
                print(f"      ⏱️ Holding: 2-5 days")
                
                # Long-term opportunity
                print(f"\n   🚀 LONG-TERM TRADE (Continuation Setup):")
                print(f"      WHEN: After EMA alignment confirmed")
                print(f"      ENTRY: ₹{latest['Close']:.2f} (current level)")
                print(f"      TARGET 1: ₹{latest['Close']*1.05:.2f} (+5%)")
                print(f"      TARGET 2: ₹{latest['Close']*1.15:.2f} (+15%)")
                print(f"      STOP LOSS: ₹{latest['Close']*0.97:.2f} (-3%)")
                print(f"      RISK:REWARD = 1:{((latest['Close']*1.15 - latest['Close']) / (latest['Close'] - latest['Close']*0.97)):.1f}")
                print(f"      ⏱️ Holding: 2-4 weeks")
                
                print(f"\n   ⏱️ Estimated wait for EMA alignment: 5-10 days")
            else:
                print(f"   ⏳ Waiting for volume/ATR confirmation")
                print(f"   💡 Setup is very close - monitor daily!")
    
    # Strategy Selection Guide - FUTURE OPPORTUNITIES
    print(f"\n⏱️ TRADING STRATEGY GUIDE:")
    print(f"\n   📊 Current Market Price: ₹{latest['Close']:.2f}")
    
    # Calculate shares based on capital
    if capital:
        shares = int(capital / latest['Close'])
        investment = shares * latest['Close']
        print(f"   💰 Your Investment: ₹{capital:,.0f}")
        print(f"   📦 You can buy: {shares} shares (₹{investment:,.0f})")
        if shares < 1:
            print(f"\n   ⚠️ Capital too low! Need at least ₹{latest['Close']:.0f} for 1 share")
            print(f"   💡 Increase capital or choose a cheaper stock\n")
            return
    else:
        shares = 100
        investment = shares * latest['Close']
        print(f"   💰 Example with 100 shares (₹{investment:,.0f} investment)")
    
    print()
    
    # Determine if we're showing CURRENT or FUTURE opportunities
    if long_eligible or short_eligible:
        # Stock is READY NOW - show current price strategies
        print(f"   ✅ STOCK IS READY TO TRADE NOW!\n")
        
        # Engine 1: 5-10% target from CURRENT price
        print(f"   🎯 ENGINE 1: QUICK 5-10% PROFIT (2-5 days)")
        print(f"   {'='*70}")
        e1_entry = latest['Close']
        e1_target_pct = 0.08  # 8% target (middle of 5-10%)
        e1_tp = e1_entry * (1 + e1_target_pct)
        e1_sl = e1_entry * 0.97  # 3% stop
        
        print(f"\n   📍 TRADE NOW! Price is at ₹{e1_entry:.2f}")
        print(f"\n   📝 EXACT TRADE PLAN:")
        print(f"      ┌─ BUY NOW at ₹{e1_entry:.2f} × {shares} shares")
        print(f"      │  Investment: ₹{e1_entry*shares:,.0f}")
        print(f"      │")
        print(f"      ├─ STOP LOSS at ₹{e1_sl:.2f} (-3%)")
        print(f"      │  If hit → LOSS: ₹{abs((e1_sl - e1_entry)*shares):,.0f}")
        print(f"      │")
        print(f"      └─ TARGET at ₹{e1_tp:.2f} (+{e1_target_pct*100:.0f}%)")
        print(f"         → SELL ALL {shares} SHARES")
        print(f"         PROFIT: ₹{(e1_tp - e1_entry)*shares:,.0f}")
        print(f"\n   💡 Exit 100% position at target or stop loss")
        print(f"   ⏱️ Holding: 2-5 days")
        
        # Engine 2: 30%+ target from CURRENT price
        print(f"\n   🚀 ENGINE 2: BIG 30%+ PROFIT (2-4 weeks)")
        print(f"   {'='*70}")
        e2_entry = latest['Close']
        e2_tp1 = e2_entry * 1.10  # 10% first target
        e2_tp2 = e2_entry * 1.25  # 25% second target
        e2_tp3 = e2_entry * 1.50  # 50% potential
        e2_sl = e2_entry * 0.95  # 5% stop
        
        # Calculate shares for each exit properly
        shares_t1 = max(1, int(shares * 0.5))  # At least 1 share
        shares_t2 = max(0, int(shares * 0.25))  # Can be 0 for small quantities
        shares_remaining = shares - shares_t1 - shares_t2
        
        profit_t1 = (e2_tp1 - e2_entry) * shares_t1
        profit_t2 = (e2_tp2 - e2_entry) * shares_t2 if shares_t2 > 0 else 0
        profit_t3 = (e2_tp3 - e2_entry) * shares_remaining
        total_profit = profit_t1 + profit_t2 + profit_t3
        
        print(f"\n   📍 TRADE NOW! Price is at ₹{e2_entry:.2f}")
        print(f"\n   📝 EXACT TRADE PLAN:")
        print(f"      ┌─ BUY NOW at ₹{e2_entry:.2f} × {shares} shares")
        print(f"      │  Investment: ₹{e2_entry*shares:,.0f}")
        print(f"      │")
        print(f"      ├─ STOP LOSS at ₹{e2_sl:.2f} (-5%)")
        print(f"      │  If hit → LOSS: ₹{abs((e2_sl - e2_entry)*shares):,.0f}")
        print(f"      │")
        print(f"      ├─ TARGET 1 at ₹{e2_tp1:.2f} (+10%)")
        print(f"      │  → SELL {shares_t1} SHARES")
        print(f"      │  PROFIT BOOKED: ₹{profit_t1:,.0f}")
        print(f"      │  Remaining: {shares - shares_t1} shares")
        print(f"      │")
        if shares_t2 > 0:
            print(f"      ├─ TARGET 2 at ₹{e2_tp2:.2f} (+25%)")
            print(f"      │  → SELL {shares_t2} SHARES")
            print(f"      │  PROFIT BOOKED: ₹{profit_t2:,.0f}")
            print(f"      │  Remaining: {shares_remaining} shares")
            print(f"      │")
            print(f"      └─ LET REST RUN to ₹{e2_tp3:.2f} (+50%)")
            print(f"         → SELL last {shares_remaining} SHARES")
            print(f"         PROFIT: ₹{profit_t3:,.0f}")
        else:
            print(f"      └─ TARGET 2 at ₹{e2_tp3:.2f} (+50%)")
            print(f"         → SELL remaining {shares_remaining} SHARES")
            print(f"         PROFIT: ₹{profit_t3:,.0f}")
        
        print(f"\n      💰 TOTAL PROFIT: ₹{total_profit:,.0f}")
        print(f"      📈 Overall return: {(total_profit / (e2_entry*shares))*100:.1f}%")
        print(f"\n   💡 Partial exits + trailing stop")
        print(f"   ⏱️ Holding: 2-4 weeks")
        
    else:
        # Stock NOT READY - show NEAREST opportunities (not far away!)
        print(f"   ⏳ NOT READY YET - Here are NEAREST opportunities:\n")
        
        # Calculate NEAREST entry for Engine 1 (Conservative - safest nearby support)
        if latest['Close'] < latest['EMA20']:
            # Very bearish - nearest is EMA20 bounce
            e1_entry = latest['EMA20']
            e1_trigger_desc = f"Price bounces up to ₹{e1_entry:.2f} (EMA20 support)"
        elif latest['Close'] < latest['EMA50']:
            # Mildly bearish - nearest is current level or EMA50
            if abs(latest['Close'] - latest['EMA50']) / latest['Close'] < 0.03:  # Within 3%
                e1_entry = latest['EMA50']
                e1_trigger_desc = f"Price pulls back to ₹{e1_entry:.2f} (EMA50 support)"
            else:
                # Current level is safer
                e1_entry = latest['Close'] * 1.01
                e1_trigger_desc = f"Price stabilizes at ₹{e1_entry:.2f} (current level + 1%)"
        elif latest['Close'] < latest['EMA200']:
            # Between EMA50 and EMA200 - wait for small pullback or EMA200 test
            if abs(latest['Close'] - latest['EMA200']) / latest['Close'] < 0.05:  # Within 5%
                e1_entry = latest['EMA200']
                e1_trigger_desc = f"Price tests ₹{e1_entry:.2f} (EMA200 support)"
            else:
                # Pullback to EMA50
                e1_entry = latest['EMA50']
                e1_trigger_desc = f"Price dips to ₹{e1_entry:.2f} (EMA50 support)"
        else:
            # Above all EMAs - nearest is small dip
            e1_entry = max(latest['EMA20'], latest['Close'] * 0.98)
            e1_trigger_desc = f"Price dips slightly to ₹{e1_entry:.2f} (near EMA20)"
        
        # Calculate NEAREST entry for Engine 2 (Aggressive - nearest breakout)
        if latest['Close'] < latest['EMA50']:
            # Below EMA50 - nearest breakout is EMA50 cross
            e2_entry = latest['EMA50'] * 1.02  # 2% above EMA50
            e2_trigger_desc = f"Price breaks above ₹{e2_entry:.2f} (EMA50 + 2%)"
        elif latest['Close'] < latest['EMA200']:
            # Between EMA50 and EMA200 - break above EMA200
            e2_entry = latest['EMA200'] * 1.015  # 1.5% above EMA200
            e2_trigger_desc = f"Price breaks above ₹{e2_entry:.2f} (EMA200 + 1.5%)"
        else:
            # Above EMAs - nearest is recent high breakout
            recent_high = data['High'].tail(10).max()
            if recent_high > latest['Close']:
                e2_entry = recent_high * 1.01
            else:
                e2_entry = latest['Close'] * 1.03
            e2_trigger_desc = f"Price breaks recent resistance at ₹{e2_entry:.2f}"
        
        # Engine 1: 5-10% from NEAREST entry (CONSERVATIVE)
        print(f"   🎯 ENGINE 1: QUICK 5-10% PROFIT (Conservative, 2-5 days)")
        print(f"   {'='*70}")
        e1_target_pct = 0.08  # 8% target
        e1_tp = e1_entry * (1 + e1_target_pct)
        e1_sl = e1_entry * 0.97  # 3% stop
        
        # Calculate gap from current price
        e1_gap_pct = abs((e1_entry - latest['Close']) / latest['Close']) * 100
        
        print(f"\n   📍 WAIT FOR: {e1_trigger_desc}")
        print(f"   💰 Current Price: ₹{latest['Close']:.2f}")
        print(f"   🎯 Entry Price: ₹{e1_entry:.2f} ({e1_gap_pct:+.1f}% from current)")
        print(f"\n   📝 FUTURE TRADE PLAN:")
        print(f"      ┌─ ENTRY PRICE: ₹{e1_entry:.2f}")
        print(f"      │  BUY {shares} shares = ₹{e1_entry*shares:,.0f}")
        print(f"      │")
        print(f"      ├─ STOP LOSS: ₹{e1_sl:.2f} (-3%)")
        print(f"      │  Max LOSS: ₹{abs((e1_sl - e1_entry)*shares):,.0f}")
        print(f"      │")
        print(f"      └─ TARGET: ₹{e1_tp:.2f} (+{e1_target_pct*100:.0f}%)")
        print(f"         Expected PROFIT: ₹{(e1_tp - e1_entry)*shares:,.0f}")
        print(f"\n   💡 This gives you {e1_target_pct*100:.0f}% profit")
        print(f"   ⏱️ Holding: 2-5 days after entry")
        
        # Estimate wait time based on gap
        if e1_gap_pct < 2:
            print(f"   ⏱️ Estimated wait: 1-3 days (very close!)")
        elif e1_gap_pct < 5:
            print(f"   ⏱️ Estimated wait: 3-7 days")
        elif e1_gap_pct < 10:
            print(f"   ⏱️ Estimated wait: 1-2 weeks")
        else:
            print(f"   ⏱️ Estimated wait: 2-4 weeks")
        
        # Engine 2: 30%+ from NEAREST entry (AGGRESSIVE)
        print(f"\n   🚀 ENGINE 2: BIG 30%+ PROFIT (Aggressive, 2-4 weeks)")
        print(f"   {'='*70}")
        e2_tp1 = e2_entry * 1.15  # 15% first target
        e2_tp2 = e2_entry * 1.35  # 35% second target
        e2_tp3 = e2_entry * 1.60  # 60% potential
        e2_sl = e2_entry * 0.95  # 5% stop
        
        # Calculate gap from current price
        e2_gap_pct = abs((e2_entry - latest['Close']) / latest['Close']) * 100
        
        # Calculate shares for each exit properly
        shares_t1 = max(1, int(shares * 0.5))  # At least 1 share
        shares_t2 = max(0, int(shares * 0.25))  # Can be 0 for small quantities
        shares_remaining = shares - shares_t1 - shares_t2
        
        profit_t1 = (e2_tp1 - e2_entry) * shares_t1
        profit_t2 = (e2_tp2 - e2_entry) * shares_t2 if shares_t2 > 0 else 0
        profit_t3 = (e2_tp3 - e2_entry) * shares_remaining
        total_profit = profit_t1 + profit_t2 + profit_t3
        
        print(f"\n   📍 WAIT FOR: {e2_trigger_desc}")
        print(f"   💰 Current Price: ₹{latest['Close']:.2f}")
        print(f"   🎯 Entry Price: ₹{e2_entry:.2f} ({e2_gap_pct:+.1f}% from current)")
        print(f"\n   📝 FUTURE TRADE PLAN:")
        print(f"      ┌─ ENTRY PRICE: ₹{e2_entry:.2f}")
        print(f"      │  BUY {shares} shares = ₹{e2_entry*shares:,.0f}")
        print(f"      │")
        print(f"      ├─ STOP LOSS: ₹{e2_sl:.2f} (-5%)")
        print(f"      │  Max LOSS: ₹{abs((e2_sl - e2_entry)*shares):,.0f}")
        print(f"      │")
        print(f"      ├─ TARGET 1: ₹{e2_tp1:.2f} (+15%)")
        print(f"      │  → Sell {shares_t1} shares")
        print(f"      │  PROFIT: ₹{profit_t1:,.0f}")
        print(f"      │  Remaining: {shares - shares_t1} shares")
        print(f"      │")
        if shares_t2 > 0:
            print(f"      ├─ TARGET 2: ₹{e2_tp2:.2f} (+35%)")
            print(f"      │  → Sell {shares_t2} shares")
            print(f"      │  PROFIT: ₹{profit_t2:,.0f}")
            print(f"      │  Remaining: {shares_remaining} shares")
            print(f"      │")
            print(f"      └─ LET REST RUN: ₹{e2_tp3:.2f} (+60%)")
            print(f"         → Sell last {shares_remaining} shares")
            print(f"         PROFIT: ₹{profit_t3:,.0f}")
        else:
            print(f"      └─ TARGET 2: ₹{e2_tp3:.2f} (+60%)")
            print(f"         → Sell remaining {shares_remaining} shares")
            print(f"         PROFIT: ₹{profit_t3:,.0f}")
        
        print(f"\n      💰 TOTAL PROFIT: ₹{total_profit:,.0f}")
        print(f"      📈 Overall return: {(total_profit / (e2_entry*shares))*100:.1f}%")
        print(f"\n   💡 This can give 35-60%+ profit!")
        print(f"   ⏱️ Holding: 2-4 weeks after entry")
    
    # Summary
    print(f"\n   📊 PROFIT COMPARISON ({shares} shares):")
    print(f"   {'─'*70}")
    if long_eligible or short_eligible:
        e1_profit = (latest['Close'] * 1.08 - latest['Close']) * shares
        e2_profit = ((latest['Close']*1.10-latest['Close'])*int(shares*0.5) + 
                     (latest['Close']*1.25-latest['Close'])*int(shares*0.25) + 
                     (latest['Close']*1.50-latest['Close'])*int(shares*0.25))
        print(f"      Engine 1: ₹{e1_profit:,.0f} (8% target, safe & quick)")
        print(f"      Engine 2: ₹{e2_profit:,.0f} (30-50% target, big runner)")
    else:
        e1_profit = (e1_entry * 1.08 - e1_entry) * shares
        e2_profit = ((e2_entry*1.15-e2_entry)*int(shares*0.5) + 
                     (e2_entry*1.35-e2_entry)*int(shares*0.25) + 
                     (e2_entry*1.60-e2_entry)*int(shares*0.25))
        print(f"      Engine 1: ₹{e1_profit:,.0f} (8% from ₹{e1_entry:.2f} entry)")
        print(f"      Engine 2: ₹{e2_profit:,.0f} (35-60% from ₹{e2_entry:.2f} entry)")
    
    print(f"\n   💡 WHICH TO CHOOSE?")
    print(f"      • Want safe 5-10% → Engine 1 (quick exits)")
    print(f"      • Want big 30%+ → Engine 2 (let it run)")
    print(f"      • Want both? → Use 50-50 split!")
    
    print(f"\n{'='*80}\n")


def main():
    """Interactive main loop"""
    
    print("\n" + "="*80)
    print("🚀 SMART STOCK ANALYZER")
    print("   Just type symbol - Get complete profit opportunity analysis!")
    print("="*80)
    print("\n💡 Features:")
    print("   ✅ Auto-detects sector")
    print("   ✅ Shows BIG vs SMALL profit opportunities")
    print("   ✅ Recommends holding period")
    print("   ✅ Clear next steps")
    print("   ✅ Customized for YOUR capital!")
    print("\nType 'quit' or 'exit' to stop\n")
    
    # Ask for capital once
    capital = None
    while True:
        try:
            capital_input = input("💰 Enter your investment amount (₹) [press Enter for ₹100,000]: ").strip()
            if capital_input == '':
                capital = 100000  # Default
                print(f"   Using default: ₹{capital:,.0f}\n")
                break
            try:
                capital = float(capital_input.replace(',', ''))
                if capital <= 0:
                    print("   ❌ Please enter a positive amount\n")
                    continue
                print(f"   ✅ Capital set to: ₹{capital:,.0f}\n")
                break
            except ValueError:
                print("   ❌ Invalid amount. Please enter a number\n")
        except KeyboardInterrupt:
            print("\n\n👋 Happy Trading!\n")
            return
    
    while True:
        try:
            # Get stock symbol
            symbol = input("📊 Enter Stock Symbol (e.g., RELIANCE, TCS): ").strip().upper()
            
            if symbol in ['QUIT', 'EXIT', 'Q', '']:
                print("\n👋 Happy Trading!\n")
                break
            
            # Analyze with user's capital
            analyze_smart(symbol, capital=capital)
            
            # Ask to continue
            print()
            again = input("🔄 Analyze another? (y/n or 'c' to change capital): ").strip().lower()
            if again == 'c':
                # Change capital
                while True:
                    try:
                        capital_input = input("💰 Enter new investment amount (₹): ").strip()
                        capital = float(capital_input.replace(',', ''))
                        if capital <= 0:
                            print("   ❌ Please enter a positive amount\n")
                            continue
                        print(f"   ✅ Capital updated to: ₹{capital:,.0f}\n")
                        break
                    except ValueError:
                        print("   ❌ Invalid amount. Please enter a number\n")
                continue
            elif again == 'n' or again == 'no' or again == 'quit':
                print("\n👋 Happy Trading!\n")
                break
            
        except KeyboardInterrupt:
            print("\n\n👋 Happy Trading!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            continue


if __name__ == "__main__":
    main()
