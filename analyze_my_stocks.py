from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig

system = TradingSystemOrchestrator(TwoEngineConfig(capital=10_00_000))

# ADD YOUR STOCKS HERE
watchlist = {
    "RELIANCE": "ENERGY",
    "TCS": "IT",
    "HDFCBANK": "BANKING"
}

for symbol, sector in watchlist.items():
    result = system.analyze_stock(symbol, sector=sector)
    if result.get('signals'):
        for signal_data in result['signals']:
            print(signal_data['text'])