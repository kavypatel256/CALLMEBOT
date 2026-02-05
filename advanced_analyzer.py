"""
ADVANCED STOCK ANALYZER
Shows detailed regime analysis and next opportunity indicators

Features:
- Detailed long/short eligibility breakdown
- Distance from key levels
- What's needed for trade setup
- Watchlist for near-eligible stocks
"""

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig
from market_regime_filter import MarketRegimeFilter
from data_fetcher import IndianStockDataFetcher

def analyze_with_details(symbol, sector):
    """Analyze with full details and next opportunity"""
    
    print(f"\n{'='*80}")
    print(f"📊 ANALYZING: {symbol} ({sector})")
    print(f"{'='*80}")
    
    # Fetch data
    fetcher = IndianStockDataFetcher()
    data = fetcher.fetch_stock_data(symbol)
    index_data = fetcher.fetch_index_data("NIFTY")
    vix = fetcher.get_current_vix()
    
    if data is None:
        print("❌ Failed to fetch data\n")
        return None
    
    # Get regime details
    regime_filter = MarketRegimeFilter()
    regime = regime_filter.analyze_regime(data, index_data)
    
    latest = data.iloc[-1]
    
    print(f"\n📈 CURRENT PRICE: ₹{latest['Close']:.2f}")
    print(f"📉 VIX: {vix:.1f}")
    
    # Market Regime Analysis
    print(f"\n🔍 MARKET REGIME: {regime.direction.value}")
    print(f"   Regime Score: {regime.score}/100")
    
    # Long Analysis
    print(f"\n🟢 LONG ELIGIBILITY:")
    long_eligible = regime.eligible_for_long
    print(f"   Status: {'✅ ELIGIBLE' if long_eligible else '❌ NOT ELIGIBLE'}")
    
    # Show individual checks
    price_above_ema200 = latest['Close'] > latest['EMA200']
    ema50_above_ema200 = latest['EMA50'] > latest['EMA200']
    
    print(f"   ├─ Price > EMA200: {'✅' if price_above_ema200 else '❌'} "
          f"(Current: {latest['Close']:.2f}, EMA200: {latest['EMA200']:.2f}, "
          f"Gap: {((latest['Close'] - latest['EMA200'])/latest['EMA200']*100):+.2f}%)")
    
    print(f"   ├─ EMA50 > EMA200: {'✅' if ema50_above_ema200 else '❌'} "
          f"(EMA50: {latest['EMA50']:.2f}, Gap: {((latest['EMA50'] - latest['EMA200'])/latest['EMA200']*100):+.2f}%)")
    
    if index_data is not None:
        index_latest = index_data.iloc[-1]
        index_above_ema200 = index_latest['Close'] > index_latest['EMA200']
        print(f"   ├─ Index > EMA200: {'✅' if index_above_ema200 else '❌'} "
              f"(NIFTY: {index_latest['Close']:.2f}, Gap: {((index_latest['Close'] - index_latest['EMA200'])/index_latest['EMA200']*100):+.2f}%)")
    
    atr_expanding = regime.atr_expanding
    volume_ok = regime.volume_above_average
    
    print(f"   ├─ ATR Expanding: {'✅' if atr_expanding else '❌'}")
    print(f"   └─ Volume > Avg: {'✅' if volume_ok else '❌'}")
    
    # Short Analysis
    print(f"\n🔴 SHORT ELIGIBILITY:")
    short_eligible = regime.eligible_for_short
    print(f"   Status: {'✅ ELIGIBLE' if short_eligible else '❌ NOT ELIGIBLE'}")
    
    price_below_ema200 = latest['Close'] < latest['EMA200']
    ema50_below_ema200 = latest['EMA50'] < latest['EMA200']
    
    print(f"   ├─ Price < EMA200: {'✅' if price_below_ema200 else '❌'}")
    print(f"   ├─ EMA50 < EMA200: {'✅' if ema50_below_ema200 else '❌'}")
    
    if index_data is not None:
        index_below_ema200 = index_latest['Close'] < index_latest['EMA200']
        print(f"   ├─ Index < EMA200: {'✅' if index_below_ema200 else '❌'}")
    
    print(f"   ├─ ATR Expanding: {'✅' if atr_expanding else '❌'}")
    print(f"   └─ Volume > Avg: {'✅' if volume_ok else '❌'}")
    
    # Next Opportunity Analysis
    print(f"\n🎯 NEXT OPPORTUNITY:")
    
    if long_eligible:
        print("   ✅ Ready for LONG trades NOW!")
        print("   💡 Watch for pullbacks to EMA20/EMA50 or VWAP reclaims")
    elif short_eligible:
        print("   ✅ Ready for SHORT trades NOW!")
        print("   💡 Watch for rallies to resistance or failed breakouts")
    else:
        # Calculate what's needed
        print("   ⏳ Waiting for clear trend...")
        
        # Long opportunity
        price_to_ema200 = ((latest['EMA200'] - latest['Close']) / latest['Close']) * 100
        if price_to_ema200 > 0:
            print(f"\n   📈 For LONG setup:")
            print(f"      • Price needs to rise {price_to_ema200:.2f}% to cross EMA200 (₹{latest['EMA200']:.2f})")
            
            if not ema50_above_ema200:
                ema_gap = ((latest['EMA200'] - latest['EMA50']) / latest['EMA50']) * 100
                print(f"      • EMA50 needs to cross above EMA200 (gap: {ema_gap:.2f}%)")
            
            if index_data is not None and not index_above_ema200:
                print(f"      • Wait for NIFTY to cross above its EMA200")
            
            print(f"      • Current distance: ₹{latest['EMA200'] - latest['Close']:.2f}")
            
            # Estimate time
            if latest['Close'] < latest['EMA20']:
                print(f"      ⚠️ Stock below EMA20 - may take time to turn bullish")
            elif latest['Close'] < latest['EMA50']:
                print(f"      ⏱️ Stock between EMA20-EMA50 - close to turning bullish")
            else:
                print(f"      🔥 Stock above EMA50 - just needs to cross EMA200!")
        
        # Short opportunity  
        else:
            price_to_ema200_short = ((latest['Close'] - latest['EMA200']) / latest['Close']) * 100
            print(f"\n   📉 For SHORT setup:")
            print(f"      • Price needs to fall {price_to_ema200_short:.2f}% to cross below EMA200")
            
            if not ema50_below_ema200:
                print(f"      • EMA50 needs to cross below EMA200")
            
            if index_data is not None and not index_below_ema200:
                print(f"      • Wait for NIFTY to fall below its EMA200")
    
    # Key Levels
    print(f"\n📏 KEY LEVELS:")
    print(f"   EMA20:  ₹{latest['EMA20']:.2f} ({((latest['Close'] - latest['EMA20'])/latest['EMA20']*100):+.2f}%)")
    print(f"   EMA50:  ₹{latest['EMA50']:.2f} ({((latest['Close'] - latest['EMA50'])/latest['EMA50']*100):+.2f}%)")
    print(f"   EMA200: ₹{latest['EMA200']:.2f} ({((latest['Close'] - latest['EMA200'])/latest['EMA200']*100):+.2f}%)")
    print(f"   VWAP:   ₹{latest.get('VWAP', 0):.2f}")
    
    # RSI
    if 'RSI' in data.columns:
        rsi = latest['RSI']
        rsi_status = "Overbought" if rsi > 70 else "Oversold" if rsi < 30 else "Neutral"
        print(f"   RSI:    {rsi:.1f} ({rsi_status})")
    
    # Watchlist score (how close to being tradeable)
    watchlist_score = 0
    if abs((latest['Close'] - latest['EMA200'])/latest['EMA200']) < 0.05:  # Within 5%
        watchlist_score += 40
    if abs((latest['EMA50'] - latest['EMA200'])/latest['EMA200']) < 0.03:  # EMAs converging
        watchlist_score += 30
    if atr_expanding:
        watchlist_score += 15
    if volume_ok:
        watchlist_score += 15
    
    print(f"\n⭐ WATCHLIST PRIORITY: {watchlist_score}/100")
    if watchlist_score >= 70:
        print("   🔥 HIGH - Very close to triggering setup!")
    elif watchlist_score >= 40:
        print("   ⚠️ MEDIUM - Keep on radar")
    else:
        print("   💤 LOW - Wait for trend to develop")
    
    return {
        'symbol': symbol,
        'sector': sector,
        'long_eligible': long_eligible,
        'short_eligible': short_eligible,
        'watchlist_score': watchlist_score,
        'regime': regime.direction.value,
        'price': latest['Close']
    }


# Main execution
if __name__ == "__main__":
    print("\n" + "="*80)
    print("🚀 ADVANCED STOCK ANALYZER - with Next Opportunity Detection")
    print("="*80)
    
    # Your watchlist
    watchlist = {
        "RELIANCE": "ENERGY",
        "TCS": "IT",
        "HDFCBANK": "BANKING",
        "ICICIBANK": "BANKING",
        "INFY": "IT",
        "WIPRO": "IT",
        "SBIN": "BANKING",
        "TATAMOTORS": "AUTO",
        "MARUTI": "AUTO"
    }
    
    results = []
    
    for symbol, sector in watchlist.items():
        result = analyze_with_details(symbol, sector)
        if result:
            results.append(result)
    
    # Summary
    print(f"\n{'='*80}")
    print("📊 SUMMARY")
    print(f"{'='*80}")
    
    # Group by eligibility
    long_ready = [r for r in results if r['long_eligible']]
    short_ready = [r for r in results if r['short_eligible']]
    high_priority = [r for r in results if r['watchlist_score'] >= 70 and not r['long_eligible'] and not r['short_eligible']]
    
    print(f"\n🟢 LONG READY ({len(long_ready)}):")
    if long_ready:
        for r in long_ready:
            print(f"   ✅ {r['symbol']} - ₹{r['price']:.2f}")
    else:
        print("   ❌ None")
    
    print(f"\n🔴 SHORT READY ({len(short_ready)}):")
    if short_ready:
        for r in short_ready:
            print(f"   ✅ {r['symbol']} - ₹{r['price']:.2f}")
    else:
        print("   ❌ None")
    
    print(f"\n🔥 HIGH PRIORITY WATCHLIST ({len(high_priority)}):")
    if high_priority:
        for r in sorted(high_priority, key=lambda x: x['watchlist_score'], reverse=True):
            print(f"   ⭐ {r['symbol']} - Score: {r['watchlist_score']}/100 - Close to setup!")
    else:
        print("   💤 None close to triggering")
    
    print(f"\n{'='*80}")
    print("✅ Analysis Complete!")
    print("💡 Tip: Focus on HIGH PRIORITY stocks - they're closest to generating signals")
    print(f"{'='*80}\n")
