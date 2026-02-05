"""
Integration Script - Connect Your Real Trading Engine
Follow the steps below to integrate your actual engine
"""

from trading_engine_upgraded import HumanCenteredIntelligenceEngine
import json


# ============================================================================
# STEP 1: Import your original engine here
# ============================================================================
from trading_engine_original import IndianMarketIntelligenceEngine


# ============================================================================
# STEP 2: Test with a single stock
# ============================================================================
def analyze_single_stock(symbol: str, capital: float = 10000):
    """
    Analyze a single stock with human psychology upgrade
    
    Args:
        symbol: Stock symbol (e.g., 'RELIANCE', 'TCS', 'INFY')
        capital: Your trading capital for loss calculations
    """
    print(f"\n{'='*80}")
    print(f"Analyzing {symbol} with Human Psychology Upgrade")
    print(f"{'='*80}\n")
    
    # STEP 2A: Run your original engine
    print("1️⃣  Running original engine analysis...")
    
    # Run your actual engine
    original_engine = IndianMarketIntelligenceEngine()
    original_report = original_engine.analyze_stock(symbol)
    print("   ✓ Original engine analysis complete")
    
    # STEP 2B: Upgrade with psychology
    print("2️⃣  Applying human psychology layers...")
    upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=capital)
    human_output = upgraded_engine.analyze_with_psychology(symbol, original_report)
    print("   ✓ Psychology layers applied")
    
    # STEP 2C: Display Complete Personal Adviser Output
    print("\n" + "="*80)
    print("💬 YOUR PERSONAL TRADING ADVISER - COMPLETE ANALYSIS")
    print("="*80)
    
    print(f"\n📊 Stock: {symbol.upper()}")
    print(f"💰 Current Price: ₹{original_report.get('current_price', 0):.2f}")
    print(f"🏢 Company: {original_report.get('stock_info', {}).get('name', symbol)}")
    
    # Overall recommendation
    print(f"\n{'='*80}")
    print("🎯 MY RECOMMENDATION FOR YOU")
    print(f"{'='*80}")
    print(f"\n✨ Action: {human_output['recommended_action']}")
    print(f"📊 Confidence Level: {human_output['confidence_percent']}%")
    print(f"⚠️  Risk Environment: {human_output['overall_risk_environment']}")
    print(f"🛡️  Is This Trade Safe? {'✅ Yes, you can proceed' if human_output['trade_allowed'] else '❌ No, I recommend avoiding this'}")
    
    # Safety status
    print(f"\n💡 SAFETY STATUS:")
    print(f"   {human_output['beginner_safety_status']}")
    
    # Show all timeframes
    print(f"\n{'='*80}")
    print("📅 DETAILED ANALYSIS - ALL TIMEFRAMES")
    print(f"{'='*80}")
    
    for tf_label, tf_data in human_output['timeframes'].items():
        print(f"\n{'─'*80}")
        print(f"📊 {tf_label.upper()} TIMEFRAME")
        print(f"{'─'*80}")
        
        print(f"\n🎯 MY ADVICE:")
        print(f"   Action: {tf_data['clear_action']}")
        print(f"   Setup Quality: {tf_data['setup_quality']}")
        print(f"   Risk Level: {tf_data['risk_level']}")
        print(f"   Beginner Friendly: {'✅ Yes' if tf_data['beginner_friendly'] else '❌ Not recommended for beginners'}")
        print(f"   Holding Period: {tf_data['holding_period_label']}")
        
        print(f"\n💰 FINANCIAL IMPACT:")
        print(f"   Maximum Loss If Wrong: {tf_data['worst_case_loss_estimate']}")
        print(f"   Confidence: {tf_data['confidence_percent']}%")
        
        print(f"\n📍 TRADE SETUP:")
        print(f"   Entry Zone: {tf_data['entry_zone']}")
        print(f"   Stop Loss: {tf_data['stop_loss']}")
        print(f"   Targets: {', '.join(tf_data['targets'])}")
        
        print(f"\n💡 WHY I RECOMMEND THIS:")
        print(f"   {tf_data['why_this_trade_summary']}")
        
        print(f"\n⚠️  IF THINGS GO WRONG (Your Exit Plan):")
        print(f"   {tf_data['what_if_wrong_message']}")
        
        print(f"\n⏰ PATIENCE ADVICE:")
        print(f"   {tf_data['patience_guidance']}")
        
        print(f"\n🧠 EMOTIONAL SUPPORT & GUIDANCE:")
        print(f"   {tf_data['emotional_safety_message']}")
        
        print(f"\n📊 MARKET CONTEXT:")
        print(f"   Regime: {tf_data.get('market_regime', 'N/A')}")
        print(f"   Trend: {tf_data.get('trend', 'N/A')}")
        print(f"   Momentum: {tf_data.get('momentum', 'N/A')}")
        print(f"   Volatility: {tf_data.get('volatility', 'N/A')}")
        print(f"   Market Condition: {tf_data.get('market_condition', 'N/A')}")
        print(f"   Suitability: {tf_data.get('trade_suitability', 'N/A')}")
    
    # Final summary
    print(f"\n{'='*80}")
    print("📝 FINAL SUMMARY - WHAT SHOULD YOU DO?")
    print(f"{'='*80}")
    
    if human_output['trade_allowed']:
        print(f"\n✅ GO AHEAD - This looks like a good opportunity!")
        print(f"\n   Based on my analysis, this is a {human_output['overall_risk_environment']} risk trade")
        print(f"   with {human_output['confidence_percent']}% confidence.")
        print(f"\n   My suggestion:")
        print(f"   • Action: {human_output['recommended_action']}")
        if '1d' in human_output['timeframes']:
            daily = human_output['timeframes']['1d']
            print(f"   • Enter at: {daily['entry_zone']}")
            print(f"   • Place stop loss at: {daily['stop_loss']}")
            print(f"   • Target prices: {', '.join(daily['targets'])}")
            print(f"   • Maximum you could lose: {daily['worst_case_loss_estimate']}")
    else:
        print(f"\n❌ HOLD OFF - I recommend not trading this right now.")
        print(f"\n   Reason: {human_output.get('block_trade_reason', 'Trade conditions not optimal')}")
        print(f"\n   Why I'm saying no:")
        if '1d' in human_output['timeframes']:
            daily = human_output['timeframes']['1d']
            print(f"   • {daily['patience_guidance']}")
        print(f"\n   Better opportunities will come. Patience protects your capital!")
        
        # ADD PERFECT ENTRY OPPORTUNITY
        print(f"\n{'='*80}")
        print("🎯 PERFECT ENTRY OPPORTUNITY - Wait For This!")
        print(f"{'='*80}")
        print(f"\nSince current conditions aren't ideal, here's what to watch for:")
        
        # Calculate better entry levels based on current price
        current_price = original_report.get('current_price', 0)
        
        # Get the recommended action to determine direction
        best_timeframe = human_output['timeframes'].get('1d', list(human_output['timeframes'].values())[0])
        action = best_timeframe['clear_action']
        
        if action in ['BUY', 'WAIT']:
            # For bullish bias, suggest entry on pullback
            ideal_entry_low = current_price * 0.95  # 5% pullback
            ideal_entry_high = current_price * 0.97  # 3% pullback
            ideal_stop = current_price * 0.92  # 8% from current
            ideal_t1 = current_price * 1.05  # 5% gain
            ideal_t2 = current_price * 1.08  # 8% gain
            ideal_t3 = current_price * 1.12  # 12% gain
            
            print(f"\n💡 IF YOU WANT TO BUY THIS STOCK:")
            print(f"\n   Wait for price to pull back to this zone:")
            print(f"   📉 Ideal Entry Zone: ₹{ideal_entry_low:.2f} - ₹{ideal_entry_high:.2f}")
            print(f"      (This is approximately 3-5% below current price)")
            print(f"\n   Then, when price enters this zone:")
            print(f"   • ✅ BUY between ₹{ideal_entry_low:.2f} - ₹{ideal_entry_high:.2f}")
            print(f"   • 🛑 Set Stop Loss at: ₹{ideal_stop:.2f}")
            print(f"   • 🎯 Target 1 (40%): ₹{ideal_t1:.2f}")
            print(f"   • 🎯 Target 2 (35%): ₹{ideal_t2:.2f}")
            print(f"   • 🎯 Target 3 (25%): ₹{ideal_t3:.2f}")
            print(f"   • 💰 Maximum Risk: ₹{abs(ideal_entry_high - ideal_stop):.2f} ({abs(ideal_entry_high - ideal_stop)/ideal_entry_high*100:.1f}%)")
            
            print(f"\n   📊 Why wait for this price?")
            print(f"      • Better risk/reward ratio (Approx 3:1)")
            print(f"      • Buying near support increases success probability")
            print(f"      • Reduces emotional stress from immediate drawdown")
            
            print(f"\n   ⏰ How long to wait?")
            print(f"      • Set a price alert at ₹{ideal_entry_low:.2f}")
            print(f"      • If price doesn't reach this level in 5-7 trading days,")
            print(f"        re-evaluate or consider other opportunities")
            
        elif action == 'SELL':
            # For bearish bias, suggest entry on bounce
            ideal_entry_low = current_price * 1.03  # 3% bounce
            ideal_entry_high = current_price * 1.05  # 5% bounce
            ideal_stop = current_price * 1.08  # 8% from current
            ideal_t1 = current_price * 0.95  # 5% drop
            ideal_t2 = current_price * 0.92  # 8% drop
            ideal_t3 = current_price * 0.88  # 12% drop
            
            print(f"\n💡 IF YOU WANT TO SELL/SHORT THIS STOCK:")
            print(f"\n   Wait for price to bounce up to this zone:")
            print(f"   📈 Ideal Entry Zone: ₹{ideal_entry_low:.2f} - ₹{ideal_entry_high:.2f}")
            print(f"      (This is approximately 3-5% above current price)")
            print(f"\n   Then, when price reaches this zone:")
            print(f"   • ✅ SELL/SHORT between ₹{ideal_entry_low:.2f} - ₹{ideal_entry_high:.2f}")
            print(f"   • 🛑 Set Stop Loss at: ₹{ideal_stop:.2f}")
            print(f"   • 🎯 Target 1 (40%): ₹{ideal_t1:.2f}")
            print(f"   • 🎯 Target 2 (35%): ₹{ideal_t2:.2f}")
            print(f"   • 🎯 Target 3 (25%): ₹{ideal_t3:.2f}")
            print(f"   • 💰 Maximum Risk: ₹{abs(ideal_stop - ideal_entry_low):.2f} ({abs(ideal_stop - ideal_entry_low)/ideal_entry_low*100:.1f}%)")
            
            print(f"\n   📊 Why wait for this price?")
            print(f"      • Better risk/reward ratio (Approx 3:1)")
            print(f"      • Selling near resistance increases success probability")
            print(f"      • Provides better entry for downside move")
            
            print(f"\n   ⏰ How long to wait?")
            print(f"   • Set a price alert at ₹{ideal_entry_high:.2f}")
            print(f"   • If price doesn't reach this level in 5-7 trading days,")
            print(f"     re-evaluate or wait for trend confirmation")
        
        else:
            # Neutral/unclear - suggest range trading
            support_level = current_price * 0.95
            resistance_level = current_price * 1.05
            
            print(f"\n💡 RANGE TRADING OPPORTUNITY:")
            print(f"\n   Since the stock is range-bound, consider these levels:")
            print(f"\n   📉 BUY ZONE (Support): ₹{support_level:.2f}")
            print(f"      • Stop Loss: ₹{support_level * 0.97:.2f}")
            print(f"      • Target: ₹{resistance_level:.2f}")
            print(f"\n   📈 SELL ZONE (Resistance): ₹{resistance_level:.2f}")
            print(f"      • Stop Loss: ₹{resistance_level * 1.03:.2f}")
            print(f"      • Target: ₹{support_level:.2f}")
            
            print(f"\n   📊 Range Trading Strategy:")
            print(f"      • Buy near support, sell near resistance")
            print(f"      • Wait for price to test these levels")
            print(f"      • Use small position sizes (0.5-1% of capital)")
        
        print(f"\n   🚨 IMPORTANT:")
        print(f"      • Only enter if price reaches these levels")
        print(f"      • Don't chase the stock at current price")
        print(f"      • Patience is your competitive advantage")
        print(f"      • Set alerts and wait - better entry = better profits!")
    
    
    # Disclaimer
    print(f"\n{'='*80}")
    print("⚠️  IMPORTANT DISCLAIMER")
    print(f"{'='*80}")
    print(human_output.get('disclaimer', 'This is educational analysis only.'))
    
    # STEP 2D: Save JSON
    output_file = f"{symbol.lower()}_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(human_output, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Complete analysis saved to: {output_file}")
    print(f"\n{'='*80}\n")
    
    return human_output


# ============================================================================
# STEP 3: Batch analyze multiple stocks
# ============================================================================
def analyze_multiple_stocks(symbols: list, capital: float = 10000):
    """
    Analyze multiple stocks in batch
    
    Args:
        symbols: List of stock symbols
        capital: Trading capital for loss calculations
    """
    results = {}
    
    for symbol in symbols:
        try:
            result = analyze_single_stock(symbol, capital)
            if result:
                results[symbol] = result
        except Exception as e:
            print(f"❌ Error analyzing {symbol}: {e}\n")
    
    # Save combined results
    if results:
        with open('batch_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n✅ Batch analysis complete! {len(results)} stocks analyzed.")
        print("📄 Combined results saved to: batch_analysis.json\n")
    
    return results


# ============================================================================
# STEP 4: Create API endpoint (optional)
# ============================================================================
def create_api():
    """
    Creates a FastAPI endpoint for your upgraded engine
    Run this to deploy as an API service
    """
    try:
        from fastapi import FastAPI, HTTPException
        from pydantic import BaseModel
        import uvicorn
    except ImportError:
        print("❌ FastAPI not installed. Run: pip install fastapi uvicorn")
        return
    
    app = FastAPI(title="Human-Centered Trading Intelligence API")
    
    class AnalysisRequest(BaseModel):
        symbol: str
        capital: float = 10000
    
    @app.post("/analyze")
    def analyze_endpoint(request: AnalysisRequest):
        try:
            # TODO: Replace with your actual engine
            # original_engine = IndianMarketIntelligenceEngine()
            # original_report = original_engine.analyze_stock(request.symbol)
            
            # upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=request.capital)
            # return upgraded_engine.analyze_with_psychology(request.symbol, original_report)
            
            raise HTTPException(status_code=501, detail="Engine not configured yet")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    @app.get("/health")
    def health():
        return {"status": "healthy", "version": "4.0-human-centered"}
    
    print("\n🚀 Starting API server...")
    print("📖 Docs will be at: http://localhost:8000/docs")
    print("❤️  Health check at: http://localhost:8000/health\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)


# ============================================================================
# MAIN - Choose what to run
# ============================================================================
if __name__ == "__main__":
    print("\n" + "="*80)
    print("TRADING ENGINE INTEGRATION")
    print("="*80)
    
    print("\n⚠️  IMPORTANT: Before running, you must:")
    print("   1. Save your original engine code as 'trading_engine_original.py'")
    print("   2. Uncomment line 11 to import your engine")
    print("   3. Uncomment lines 34-35 to call your engine.analyze_stock()")
    print("\n" + "="*80)
    
    # Choose what to run:
    mode = input("\nWhat do you want to do?\n1) Test single stock\n2) Batch analyze\n3) Start API server\n\nEnter 1, 2, or 3: ").strip()
    
    if mode == "1":
        # Single stock analysis
        symbol = input("Enter stock symbol (e.g., RELIANCE): ").strip().upper()
        capital = float(input("Enter trading capital (default 10000): ") or "10000")
        analyze_single_stock(symbol, capital)
    
    elif mode == "2":
        # Batch analysis
        symbols_input = input("Enter stock symbols separated by commas (e.g., RELIANCE,TCS,INFY): ")
        symbols = [s.strip().upper() for s in symbols_input.split(",")]
        capital = float(input("Enter trading capital (default 10000): ") or "10000")
        analyze_multiple_stocks(symbols, capital)
    
    elif mode == "3":
        # API server
        create_api()
    
    else:
        print("❌ Invalid choice. Please run again and enter 1, 2, or 3.")
