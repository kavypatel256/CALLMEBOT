"""
DEMO SCRIPT - AI Trading System
Quick demonstration of the dual-engine trading system

This script shows:
1. How to initialize the system
2. How to analyze a single stock
3. How to scan multiple stocks
4. How to interpret signals

Author: AI Trading System
Version: 1.0
"""

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig

def demo_single_stock():
    """Demo: Analyze a single stock"""
    print("\n" + "="*70)
    print("DEMO 1: SINGLE STOCK ANALYSIS")
    print("="*70)
    
    # Configure system
    config = TwoEngineConfig(
        capital=10_00_000,  # 10 lakh rupees
        enable_engine1=True,
        enable_engine2=True,
        db_path="demo_trades.db"
    )
    
    # Initialize system
    system = TradingSystemOrchestrator(config)
    
    # Analyze RELIANCE
    result = system.analyze_stock(
        symbol="RELIANCE",
        sector="ENERGY",
        index="NIFTY"
    )
    
    # Print results
    print("\n" + "="*70)
    print("RESULTS")
    print("="*70)
    print(f"Symbol: {result['symbol']}")
    print(f"Status: {result['status']}")
    print(f"Market Regime: {result.get('regime', 'N/A')}")
    print(f"Signals Generated: {len(result.get('signals', []))}")
    
    # Print signals
    if result.get('signals'):
        for i, signal_data in enumerate(result['signals'], 1):
            print(f"\n{'-'*70}")
            print(f"SIGNAL {i}:")
            print(signal_data['text'])
            print(f"\nProbability Breakdown:")
            prob = signal_data['probability_details']
            print(f"  Market:   {prob.market_score}/100")
            print(f"  Trend:    {prob.trend_score}/100")
            print(f"  Momentum: {prob.momentum_score}/100")
            print(f"  Volume:   {prob.volume_score}/100")
            print(f"  Risk:     {prob.risk_score}/100")


def demo_multiple_stocks():
    """Demo: Scan multiple stocks"""
    print("\n" + "="*70)
    print("DEMO 2: MULTI-STOCK SCAN")
    print("="*70)
    
    # Configure system
    config = TwoEngineConfig(capital=10_00_000)
    system = TradingSystemOrchestrator(config)
    
    # Define stocks to scan
    stocks = ["RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK"]
    sectors = {
        "RELIANCE": "ENERGY",
        "TCS": "IT",
        "INFY": "IT",
        "HDFCBANK": "BANKING",
        "ICICIBANK": "BANKING"
    }
    
    # Scan all stocks
    results = system.scan_multiple_stocks(stocks, sectors)
    
    # Print summary
    print("\n" + "="*70)
    print("SCAN SUMMARY")
    print("="*70)
    print(f"Stocks Scanned: {results['total_stocks_scanned']}")
    print(f"Total Signals: {results['total_signals']}")
    
    # Print each signal
    if results['signals']:
        for i, signal_data in enumerate(results['signals'], 1):
            print(f"\n{'-'*70}")
            print(f"SIGNAL {i}:")
            print(signal_data['text'])


def demo_risk_limits():
    """Demo: Risk governance in action"""
    print("\n" + "="*70)
    print("DEMO 3: RISK GOVERNANCE")
    print("="*70)
    
    config = TwoEngineConfig(capital=5_00_000)  # 5 lakh
    system = TradingSystemOrchestrator(config)
    
    # Simulate drawdown
    system.risk_governor.update_pnl_metrics(
        daily_pnl_pct=-1.0,
        weekly_pnl_pct=-3.0,
        monthly_pnl_pct=-5.0
    )
    
    # Simulate high VIX
    system.risk_governor.update_vix(30.0)
    
    # Check if can open trade
    risk_check = system.risk_governor.can_open_new_trade(
        symbol="RELIANCE.NS",
        sector="ENERGY",
        direction="LONG",
        probability=75.0,
        engine_type="BIG_RUNNER"
    )
    
    print("\nRisk Check Results:")
    print(f"  Allowed: {'✅' if risk_check.allowed else '❌'}")
    print(f"  Reason: {risk_check.reason}")
    print(f"  Max Risk: {risk_check.max_risk_pct:.2f}%")
    print(f"  Status: {risk_check.risk_status.value}")
    
    # Get portfolio summary
    summary = system.risk_governor.get_portfolio_summary()
    print("\nPortfolio Status:")
    print(f"  Open Positions: {summary['total_positions']}/{summary['max_positions']}")
    print(f"  Daily P&L: {summary['daily_pnl_pct']:.2f}%")
    print(f"  Weekly P&L: {summary['weekly_pnl_pct']:.2f}%")
    print(f"  Monthly P&L: {summary['monthly_pnl_pct']:.2f}%")
    print(f"  VIX Level: {summary['current_vix']:.1f}")
    print(f"  Risk Status: {summary['risk_status']}")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("AI TRADING SYSTEM - DEMONSTRATION")
    print("="*70)
    print("\nThis script demonstrates the institutional-grade")
    print("two-engine AI trading system.")
    print("\nChoose a demo to run:")
    print("  1. Single stock analysis")
    print("  2. Multi-stock scan")
    print("  3. Risk governance")
    print("  4. Run all demos")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    if choice == "1":
        demo_single_stock()
    elif choice == "2":
        demo_multiple_stocks()
    elif choice == "3":
        demo_risk_limits()
    elif choice == "4":
        demo_single_stock()
        demo_multiple_stocks()
        demo_risk_limits()
    else:
        print("\nRunning all demos by default...\n")
        demo_single_stock()
        demo_multiple_stocks()
        demo_risk_limits()
    
    print("\n" + "="*70)
    print("DEMO COMPLETE")
    print("="*70)
