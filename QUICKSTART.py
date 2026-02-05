"""
QUICK START GUIDE
=================

Use this file to quickly test the upgraded trading engine.

STEP 1: Save your original engine code
---------------------------------------
Copy the original code you provided and save it as 'trading_engine_original.py'
in this directory (c:/python/human_psychology/)

STEP 2: Test the upgrade
-------------------------
"""

# Example 1: Using upgrade_existing_report (simplest approach)
def example_1_simple_upgrade():
    """
    Simplest way to upgrade: pass original report to upgrade function
    """
    from trading_engine_original import IndianMarketIntelligenceEngine
    from trading_engine_upgraded import upgrade_existing_report
    
    # Run original engine
    original_engine = IndianMarketIntelligenceEngine()
    original_report = original_engine.analyze_stock('RELIANCE')
    
    # Upgrade with psychology
    human_analysis = upgrade_existing_report('RELIANCE', original_report, default_capital=10000)
    
    # Access the enhanced data
    print("Recommended Action:", human_analysis['recommended_action'])
    print("Risk Level:", human_analysis['overall_risk_environment'])
    print("Confidence:", human_analysis['confidence_percent'], "%")
    print("Trade Allowed:", human_analysis['trade_allowed'])
    
    # Get specific timeframe data
    for timeframe, data in human_analysis['timeframes'].items():
        print(f"\n{timeframe} Timeframe:")
        print("  Clear Action:", data['clear_action'])
        print("  Risk:", data['risk_level'])
        print("  Worst Case Loss:", data['worst_case_loss_estimate'])
        print("  Why:", data['why_this_trade_summary'])
    
    return human_analysis


# Example 2: Using the full engine class
def example_2_full_engine():
    """
    Using the full HumanCenteredIntelligenceEngine for more control
    """
    from trading_engine_original import IndianMarketIntelligenceEngine
    from trading_engine_upgraded import HumanCenteredIntelligenceEngine
    
    # Run original
    original_engine = IndianMarketIntelligenceEngine()
    original_report = original_engine.analyze_stock('TCS')
    
    # Create upgraded engine
    upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=10000)
    
    # Analyze with psychology
    human_analysis = upgraded_engine.analyze_with_psychology('TCS', original_report)
    
    # Print human-friendly report
    upgraded_engine.print_human_friendly_report(human_analysis)
    
    return human_analysis


# Example 3: Get JSON output for API
def example_3_json_api():
    """
    Get strict JSON output for FastAPI/Gradio backend
    """
    from trading_engine_original import IndianMarketIntelligenceEngine
    from trading_engine_upgraded import HumanCenteredIntelligenceEngine
    import json
    
    # Run original
    original_engine = IndianMarketIntelligenceEngine()
    original_report = original_engine.analyze_stock('INFY')
    
    # Get JSON
    upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=10000)
    json_output = upgraded_engine.get_json_output('INFY', original_report)
    
    # Save to file or return via API
    with open('output.json', 'w', encoding='utf-8') as f:
        f.write(json_output)
    
    print("JSON output saved to output.json")
    
    # Or parse and use
    data = json.loads(json_output)
    return data


# Example 4: FastAPI integration
def example_4_fastapi_integration():
    """
    Example FastAPI endpoint using the upgraded engine
    """
    code_example = """
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from trading_engine_original import IndianMarketIntelligenceEngine
from trading_engine_upgraded import HumanCenteredIntelligenceEngine

app = FastAPI(title="Human-Centered Trading Intelligence API")

# Initialize engines
original_engine = IndianMarketIntelligenceEngine()
upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=10000)

class AnalysisRequest(BaseModel):
    symbol: str
    capital: float = 10000.0

@app.post("/analyze")
async def analyze_stock(request: AnalysisRequest):
    try:
        # Run original analysis
        original_report = original_engine.analyze_stock(request.symbol)
        
        # Upgrade with psychology
        upgraded_engine.default_capital = request.capital
        human_analysis = upgraded_engine.analyze_with_psychology(
            request.symbol, 
            original_report
        )
        
        return human_analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "ok", "engine": "v4.0-human-centered"}

# Run with: uvicorn filename:app --reload
"""
    print("FastAPI Integration Example:")
    print(code_example)
    return code_example


# Run all examples
if __name__ == "__main__":
    print("\n" + "="*80)
    print("QUICK START - Human-Centered Trading Engine")
    print("="*80 + "\n")
    
    print("Before running these examples, make sure you have:")
    print("1. Saved your original engine code as 'trading_engine_original.py'")
    print("2. Installed all dependencies (pandas, numpy, yfinance)")
    print("\n" + "="*80 + "\n")
    
    try:
        print("Example 1: Simple Upgrade")
        print("-" * 40)
        # Uncomment when trading_engine_original.py is ready
        # result1 = example_1_simple_upgrade()
        print("[OK] Would run simple upgrade\n")
        
        print("Example 2: Full Engine")
        print("-" * 40)
        # result2 = example_2_full_engine()
        print("[OK] Would run full engine with human-friendly report\n")
        
        print("Example 3: JSON API Output")
        print("-" * 40)
        # result3 = example_3_json_api()
        print("[OK] Would generate JSON output\n")
        
        print("Example 4: FastAPI Integration")
        print("-" * 40)
        example_4_fastapi_integration()
        print("[OK] FastAPI integration example shown\n")
        
    except ImportError as e:
        print(f"\n[WARNING] Import Error: {e}")
        print("\nMake sure 'trading_engine_original.py' exists with your original code.")
        print("Then uncomment the example function calls above.\n")
    
    print("="*80)
    print("All examples ready! Uncomment when trading_engine_original.py is available.")
    print("="*80 + "\n")
