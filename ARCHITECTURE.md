# System Architecture - Human Psychology Upgrade

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER INPUT                                   │
│                 (Stock Symbol, Capital)                          │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│              ORIGINAL TRADING ENGINE                             │
│          (Your Existing Code - UNCHANGED)                        │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │ RegimeEngine │  │ TrendEngine  │  │MomentumEngine│          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
│  ┌──────────────┐  ┌──────────────┐                            │
│  │     MTF      │  │DataFetcher   │                            │
│  └──────────────┘  └──────────────┘                            │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ ORIGINAL REPORT │
                    │   (Technical)   │
                    └────────┬────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│           HUMAN-CENTERED INTELLIGENCE ENGINE                     │
│              (New Wrapper - Enriches Output)                     │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              PSYCHOLOGY LAYER PIPELINE                    │  │
│  │                                                            │  │
│  │  1. Human Psychology Layer                                │  │
│  │     ├─ Determine clear action (BUY/SELL/WAIT)            │  │
│  │     ├─ Calculate risk level (LOW/MEDIUM/HIGH)            │  │
│  │     ├─ Assess setup quality (WEAK → EXCELLENT)           │  │
│  │     ├─ Check beginner friendliness                       │  │
│  │     └─ Calculate worst-case loss in rupees               │  │
│  │                                                            │  │
│  │  2. Natural Language Engine                               │  │
│  │     ├─ Generate "why this trade" summary                 │  │
│  │     ├─ Create "what if wrong" message                    │  │
│  │     ├─ Provide patience guidance                         │  │
│  │     └─ Add emotional safety message                      │  │
│  │                                                            │  │
│  │  3. Timeframe Intelligence                                │  │
│  │     ├─ Classify market condition                         │  │
│  │     ├─ Assess trade suitability                          │  │
│  │     └─ Group by timeframe                                │  │
│  │                                                            │  │
│  │  4. Safety Layer                                          │  │
│  │     ├─ Check if trade should be blocked                  │  │
│  │     ├─ Generate block reason (if applicable)             │  │
│  │     ├─ Create safety status message                      │  │
│  │     └─ Add disclaimer                                    │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  HUMAN-CENTERED      │
                  │  JSON OUTPUT         │
                  │  (Risk-First)        │
                  └──────────┬───────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
      ┌─────────────┐ ┌──────────┐  ┌──────────┐
      │   FastAPI   │ │  Gradio  │  │  Direct  │
      │     API     │ │  Web App │  │   Usage  │
      └─────────────┘ └──────────┘  └──────────┘
```

---

## Data Flow Diagram

```
INPUT                  PROCESSING                    OUTPUT
─────                  ──────────                    ──────

Symbol: "RELIANCE"
Capital: ₹10,000
     │
     ├─────────────────────────────────────┐
     │                                     │
     ▼                                     ▼
┌──────────┐                      ┌──────────────┐
│ Original │                      │  Historical  │
│  Engine  │◄─────────────────────│     Data     │
│          │                      │  (yfinance)  │
└────┬─────┘                      └──────────────┘
     │
     │ Returns:
     │ • fusion_result (bias, confidence, risk_grade, quality)
     │ • strategies (conservative, balanced, aggressive)
     │ • engine_details (regime, trend, momentum, mtf)
     │ • current_price
     │
     ▼
┌─────────────────────────────────────────────────┐
│        Psychology Layer Processing               │
│                                                  │
│  For each strategy (3x):                        │
│    ├─ Extract: action, confidence, volatility   │
│    ├─ Map to: clear_action enum                 │
│    ├─ Calculate: risk_level                     │
│    ├─ Assess: setup_quality                     │
│    ├─ Check: beginner_friendly                  │
│    ├─ Compute: worst_case_loss (₹ & %)          │
│    ├─ Generate: why_summary (English)           │
│    ├─ Generate: what_if_wrong (exit plan)       │
│    ├─ Generate: patience_guidance               │
│    ├─ Generate: emotional_safety                │
│    ├─ Classify: market_condition                │
│    ├─ Assess: trade_suitability                 │
│    └─ Build: complete timeframe object          │
│                                                  │
│  Apply safety checks:                           │
│    ├─ Should block? (confidence < 40%)          │
│    ├─ Generate block reason if needed           │
│    └─ Create safety status message              │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
            ┌──────────────┐
            │  Complete    │
            │  Enriched    │
            │   Output     │
            └──────┬───────┘
                   │
                   ▼
{
  symbol: "RELIANCE",
  recommended_action: "BUY",
  overall_risk_environment: "LOW",
  confidence_percent: 78.5,
  trade_allowed: true,
  beginner_safety_status: "✅ Beginner friendly...",
  timeframes: {
    "1w": { clear_action: "BUY", risk_level: "LOW", worst_case_loss_estimate: "₹600 (6.0%)", ... },
    "1d": { clear_action: "BUY", risk_level: "LOW", worst_case_loss_estimate: "₹500 (5.0%)", ... },
    "15m": { clear_action: "BUY", risk_level: "MEDIUM", worst_case_loss_estimate: "₹300 (3.0%)", ... }
  },
  disclaimer: "..."
}
```

---

## Module Dependency Graph

```
                    ┌─────────────────────────┐
                    │  trading_engine_        │
                    │     upgraded.py         │
                    │  (Main Orchestrator)    │
                    └────────┬────────────────┘
                             │
                             │ Imports & Uses
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   human_     │    │   natural_   │    │  timeframe_  │
│ psychology_  │    │  language_   │    │ intelligence │
│   layer.py   │    │  engine.py   │    │    .py       │
└──────────────┘    └──────────────┘    └──────────────┘
        │                    │                    │
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                             ▼
                    ┌──────────────┐
                    │   safety_    │
                    │   layer.py   │
                    └──────────────┘

No circular dependencies ✓
All modules standalone ✓
Clean separation of concerns ✓
```

---

## Component Responsibilities

### 1. Original Engine (Unchanged)
**Input:** Stock symbol  
**Processing:** Technical analysis (regime, trend, momentum, MTF)  
**Output:** Original report with fusion results and trade setups  
**Responsibility:** Core trading logic and signal generation

### 2. Human Psychology Layer (`human_psychology_layer.py`)
**Input:** Trade setup + market metrics  
**Processing:** 
- Maps technical action → clear action enum
- Calculates risk from confidence + volatility + quality
- Assesses setup quality from multiple factors
- Determines beginner friendliness
- Computes worst-case loss in rupees

**Output:** Enriched dict with human-centered metrics  
**Responsibility:** Translate technical → beginner-friendly

### 3. Natural Language Engine (`natural_language_engine.py`)
**Input:** Action, trend, confidence, regime, momentum  
**Processing:**
- Generates simple English "why" summaries
- Creates "what if wrong" exit strategies
- Provides "patience" guidance (when to quit)
- Adds "emotional safety" messages

**Output:** 4 natural language messages  
**Responsibility:** Generate supportive, jargon-free text

### 4. Timeframe Intelligence (`timeframe_intelligence.py`)
**Input:** Regime, volatility, trend strength  
**Processing:**
- Classifies market condition (TRENDING/RANGEBOUND/etc.)
- Assesses trade suitability (BEGINNER/INTERMEDIATE/etc.)
- Organizes by timeframe

**Output:** Market condition + suitability per timeframe  
**Responsibility:** Timeframe organization and classification

### 5. Safety Layer (`safety_layer.py`)
**Input:** Confidence, risk, volatility, market condition  
**Processing:**
- Checks if trade should be blocked (multiple criteria)
- Generates clear block reasons
- Creates overall safety status
- Adds standard disclaimer

**Output:** Safety package (allowed, reason, status, disclaimer)  
**Responsibility:** Protect users from dangerous trades

### 6. Main Integration Engine (`trading_engine_upgraded.py`)
**Input:** Original report + symbol  
**Processing:**
- Orchestrates all 4 layers in sequence
- Combines outputs into single structure
- Formats as strict JSON
- Ensures risk-first field ordering

**Output:** Complete human-centered JSON  
**Responsibility:** Coordinate all components and format output

---

## Deployment Architectures

### Architecture A: Standalone API

```
┌─────────────┐
│   Client    │
│ (Frontend)  │
└──────┬──────┘
       │ HTTP POST /analyze
       │ {symbol: "RELIANCE", capital: 10000}
       ▼
┌──────────────────────┐
│    FastAPI Server    │
│  ┌────────────────┐  │
│  │  Original      │  │
│  │  Engine        │  │
│  └────────┬───────┘  │
│           │          │
│           ▼          │
│  ┌────────────────┐  │
│  │  Upgraded      │  │
│  │  Engine        │  │
│  └────────┬───────┘  │
│           │          │
└───────────┼──────────┘
            │ JSON Response
            ▼
     {recommended_action: "BUY", ...}
```

### Architecture B: Gradio Web App

```
┌─────────────────────┐
│    User Browser     │
│  ┌──────────────┐   │
│  │  Gradio UI   │   │
│  │              │   │
│  │ [Symbol]     │   │
│  │ [Capital]    │   │
│  │ [Analyze]    │   │
│  └──────┬───────┘   │
└─────────┼───────────┘
          │
          ▼
┌─────────────────────┐
│  Gradio Backend     │
│  (Python Process)   │
│                     │
│  Original Engine    │
│         +           │
│  Upgraded Engine    │
│         ↓           │
│  Format Output      │
│  (Markdown/JSON)    │
└─────────┼───────────┘
          │
          ▼
      Display Results
```

### Architecture C: Hybrid (Recommended for Scale)

```
┌──────────┐
│  Gradio  │
│  Frontend│
└────┬─────┘
     │
     │ HTTP
     ▼
┌─────────────────────┐
│   FastAPI Backend   │
│                     │
│  ┌──────────────┐   │
│  │   Cache      │   │
│  │  (Redis)     │   │
│  └──────┬───────┘   │
│         │           │
│  ┌──────▼───────┐   │
│  │  Original +  │   │
│  │  Upgraded    │   │
│  │  Engines     │   │
│  └──────┬───────┘   │
│         │           │
│  ┌──────▼───────┐   │
│  │  Database    │   │
│  │  (Optional)  │   │
│  └──────────────┘   │
└─────────────────────┘
```

---

## Scalability Considerations

### Current Bottleneck: yfinance API calls
- Fetching historical data is the slowest part
- Your original engine handles this
- Solution: Cache results for same-day requests

### Optimization Strategies

1. **Caching Layer**
   ```python
   @lru_cache(maxsize=100)
   def get_analysis(symbol, date):
       # Cache by symbol + date
       return upgraded_engine.analyze(...)
   ```

2. **Async Processing**
   ```python
   @app.post("/analyze-async")
   async def analyze_async(symbol):
       task_id = submit_to_queue(symbol)
       return {"task_id": task_id, "status": "processing"}
   ```

3. **Load Balancing**
   ```
   Nginx ─┬─> Gunicorn Worker 1
          ├─> Gunicorn Worker 2
          ├─> Gunicorn Worker 3
          └─> Gunicorn Worker 4
   ```

---

## Error Handling Flow

```
User Request
     │
     ▼
┌────────────────┐
│ Input          │
│ Validation     │──> Invalid? ──> Return 400 Error
└────────┬───────┘
         │ Valid
         ▼
┌────────────────┐
│ Original       │
│ Engine         │──> Fails? ──> Return 500 Error
└────────┬───────┘        │         + Log exception
         │ Success        │
         ▼                │
┌────────────────┐        │
│ Psychology     │        │
│ Layers         │──> Fails? ──> Fallback: Return
└────────┬───────┘              original report
         │ Success              (skip psychology)
         ▼
┌────────────────┐
│ JSON           │
│ Formatting     │──> Fails? ──> Return 500 Error
└────────┬───────┘              + Log exception
         │ Success
         ▼
    Return 200 OK
    + Full JSON
```

---

## Testing Pyramid

```
        ┌───────────────┐
        │  Integration  │  ← demo_complete.py
        │     Tests     │    (End-to-end)
        └───────┬───────┘
                │
        ┌───────▼────────────┐
        │   Component Tests  │  ← test_upgrade.py
        │  (Each module)     │    (5 test suites)
        └───────┬────────────┘
                │
        ┌───────▼──────────────────┐
        │    Unit Tests            │  ← Built into modules
        │  (Individual functions)  │    (Assert statements)
        └──────────────────────────┘
```

---

**Version:** 4.0 - Human-Centered Edition  
**Architecture:** Wrapper Pattern (Non-Invasive)  
**Core Changes:** 0% (Zero modifications to trading logic)
