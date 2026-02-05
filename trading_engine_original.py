"""
INSTITUTIONAL-GRADE MARKET INTELLIGENCE ENGINE - INDIAN STOCK VERSION
Optimized for NSE and BSE stocks with live data integration

Author: Advanced Trading Systems
Version: 3.1 - Indian Stock Market Edition
"""

import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional
from enum import Enum
import warnings
import yfinance as yf
from datetime import datetime, timedelta
warnings.filterwarnings('ignore')


# ============================================================================
# ENUMERATIONS
# ============================================================================

class TrendDirection(Enum):
    STRONG_BULLISH = "Strong Bullish"
    BULLISH = "Bullish"
    NEUTRAL = "Neutral"
    BEARISH = "Bearish"
    STRONG_BEARISH = "Strong Bearish"


class RiskGrade(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TradeQuality(Enum):
    EXCELLENT = "Excellent"
    GOOD = "Good"
    FAIR = "Fair"
    POOR = "Poor"


# ============================================================================
# DATA CLASSES
# ============================================================================

@dataclass
class EngineResult:
    """Base class for engine outputs"""
    score: float  # 0-100
    confidence: float  # 0-100
    signals: Dict
    explanation: str


@dataclass
class TrendResult(EngineResult):
    direction: TrendDirection
    strength: float  # 0-100
    phase: str  # Early/Mid/Late
    exhaustion_risk: str  # Low/Medium/High


@dataclass
class MomentumResult(EngineResult):
    rsi_value: float
    macd_signal: str
    momentum_phase: str
    divergence: Optional[str]


@dataclass
class TradeSetup:
    """Complete trade setup for one strategy mode"""
    action: str  # BUY/SELL/HOLD
    entry_zone: Tuple[float, float]
    stop_loss: float
    targets: Dict[str, float]  # T1, T2, T3
    expected_holding_time: str
    risk_reward: float
    confidence: float
    explanation: str
    position_size_pct: float


# ============================================================================
# LIVE DATA FETCHER - INDIAN STOCK OPTIMIZED
# ============================================================================

class IndianStockDataFetcher:
    """Fetch live market data from Yahoo Finance - Optimized for Indian stocks"""
    
    @staticmethod
    def format_indian_ticker(symbol: str) -> str:
        """
        Format ticker for Indian stocks
        Automatically adds .NS (NSE) or .BO (BSE) suffix if not present
        """
        symbol = symbol.upper().strip()
        
        # If already has suffix, return as is
        if symbol.endswith('.NS') or symbol.endswith('.BO'):
            return symbol
        
        # Try NSE first (more liquid)
        return f"{symbol}.NS"
    
    @staticmethod
    def fetch_stock_data(symbol: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
        """
        Fetch live stock data from Yahoo Finance for Indian stocks
        
        Parameters:
        - symbol: Stock ticker (e.g., 'RELIANCE', 'TCS', 'INFY' or 'RELIANCE.NS')
        - period: Data period ('1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', 'max')
        - interval: Data interval ('1d', '1wk', '1mo' for Indian stocks)
        
        Returns:
        - DataFrame with OHLCV data
        """
        try:
            # Format ticker for Indian stock
            formatted_symbol = IndianStockDataFetcher.format_indian_ticker(symbol)
            print(f"📡 Fetching live data for {formatted_symbol}...")
            
            ticker = yf.Ticker(formatted_symbol)
            df = ticker.history(period=period, interval=interval)
            
            if df.empty:
                # Try BSE if NSE fails
                if formatted_symbol.endswith('.NS'):
                    formatted_symbol = formatted_symbol.replace('.NS', '.BO')
                    print(f"   Trying BSE: {formatted_symbol}...")
                    ticker = yf.Ticker(formatted_symbol)
                    df = ticker.history(period=period, interval=interval)
                
                if df.empty:
                    raise ValueError(f"No data found for {symbol}")
            
            # Reset index to make Date a column
            df = df.reset_index()
            
            # Standardize column names - handle different yfinance versions
            column_mapping = {
                'Date': 'Date',
                'Datetime': 'Date',
                'Open': 'Open',
                'High': 'High',
                'Low': 'Low',
                'Close': 'Close',
                'Volume': 'Volume',
                'Dividends': 'Dividends',
                'Stock Splits': 'Stock Splits'
            }
            
            # Rename columns that exist
            df = df.rename(columns=column_mapping)
            
            # Keep only OHLCV columns
            required_cols = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume']
            df = df[[col for col in required_cols if col in df.columns]]
            
            # Ensure we have all required columns
            if len(df.columns) < 6:
                raise ValueError(f"Incomplete data for {symbol}")
            
            print(f"✅ Successfully fetched {len(df)} data points for {formatted_symbol}")
            print(f"   Date range: {df['Date'].min()} to {df['Date'].max()}")
            print(f"   Current price: ₹{df['Close'].iloc[-1]:.2f}")
            
            return df
            
        except Exception as e:
            print(f"❌ Error fetching data for {symbol}: {str(e)}")
            print(f"   Make sure the ticker is correct. Examples: RELIANCE, TCS, INFY, HDFCBANK")
            raise
    
    @staticmethod
    def get_stock_info(symbol: str) -> Dict:
        """Get additional stock information for Indian stocks"""
        try:
            formatted_symbol = IndianStockDataFetcher.format_indian_ticker(symbol)
            ticker = yf.Ticker(formatted_symbol)
            info = ticker.info
            
            return {
                'name': info.get('longName', info.get('shortName', symbol)),
                'symbol': formatted_symbol,
                'sector': info.get('sector', 'N/A'),
                'industry': info.get('industry', 'N/A'),
                'market_cap': info.get('marketCap', 'N/A'),
                'pe_ratio': info.get('forwardPE', info.get('trailingPE', 'N/A')),
                'dividend_yield': info.get('dividendYield', 'N/A'),
                '52w_high': info.get('fiftyTwoWeekHigh', 'N/A'),
                '52w_low': info.get('fiftyTwoWeekLow', 'N/A'),
                'exchange': 'NSE' if '.NS' in formatted_symbol else 'BSE'
            }
        except Exception as e:
            print(f"⚠️  Could not fetch detailed info: {e}")
            return {
                'name': symbol, 
                'symbol': IndianStockDataFetcher.format_indian_ticker(symbol),
                'sector': 'N/A', 
                'industry': 'N/A',
                'exchange': 'NSE' if '.NS' in IndianStockDataFetcher.format_indian_ticker(symbol) else 'BSE'
            }


# ============================================================================
# ENGINE 1: MARKET REGIME CLASSIFIER
# ============================================================================

class RegimeEngine:
    """Identifies dominant market behavior pattern"""
    
    def __init__(self, lookback: int = 50):
        self.lookback = lookback
    
    def analyze(self, df: pd.DataFrame) -> EngineResult:
        """Classify market regime based on trend, momentum, volume, volatility"""
        scores = {}
        
        # Calculate indicators
        df = self._add_indicators(df)
        
        # Score each regime
        scores['STRONG_UPTREND'] = self._score_strong_uptrend(df)
        scores['WEAK_UPTREND'] = self._score_weak_uptrend(df)
        scores['STRONG_DOWNTREND'] = self._score_strong_downtrend(df)
        scores['WEAK_DOWNTREND'] = self._score_weak_downtrend(df)
        scores['RANGE_BOUND'] = self._score_range_bound(df)
        scores['COMPRESSION'] = self._score_compression(df)
        scores['ACCUMULATION'] = self._score_accumulation(df)
        scores['DISTRIBUTION'] = self._score_distribution(df)
        scores['HIGH_VOLATILITY'] = self._score_high_volatility(df)
        scores['LOW_VOLATILITY'] = self._score_low_volatility(df)
        
        # Select primary regime
        primary_regime = max(scores, key=scores.get)
        primary_score = scores[primary_regime]
        
        # Find secondary regimes
        secondary_regimes = [r for r, s in scores.items() if s > 50 and r != primary_regime]
        
        explanation = self._build_explanation(primary_regime, primary_score, scores)
        
        return EngineResult(
            score=primary_score,
            confidence=min(primary_score, 100),
            signals={
                'primary_regime': primary_regime,
                'secondary_regimes': secondary_regimes,
                'regime_scores': scores
            },
            explanation=explanation
        )
    
    def _add_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add necessary indicators for regime detection"""
        df = df.copy()
        
        # EMAs
        df['EMA_21'] = df['Close'].ewm(span=21, adjust=False).mean()
        df['EMA_50'] = df['Close'].ewm(span=50, adjust=False).mean()
        df['EMA_200'] = df['Close'].ewm(span=200, adjust=False).mean()
        
        # ATR
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = np.max(ranges, axis=1)
        df['ATR'] = true_range.rolling(14).mean()
        
        # Volume
        df['Volume_MA'] = df['Volume'].rolling(20).mean()
        
        # Swings
        df['Swing_High'] = df['High'].rolling(5, center=True).max() == df['High']
        df['Swing_Low'] = df['Low'].rolling(5, center=True).min() == df['Low']
        
        return df
    
    def _score_strong_uptrend(self, df: pd.DataFrame) -> float:
        """Score for strong uptrend regime"""
        score = 0
        recent = df.tail(20)
        
        # EMA alignment
        if (recent['Close'].iloc[-1] > recent['EMA_21'].iloc[-1] > 
            recent['EMA_50'].iloc[-1] > recent['EMA_200'].iloc[-1]):
            score += 30
        
        # Higher highs, higher lows
        highs = recent[recent['Swing_High']]['High']
        lows = recent[recent['Swing_Low']]['Low']
        if len(highs) >= 2 and len(lows) >= 2:
            if highs.is_monotonic_increasing and lows.is_monotonic_increasing:
                score += 35
        
        # Volume on up moves
        up_days = recent[recent['Close'] > recent['Close'].shift()]
        if len(up_days) > 0 and up_days['Volume'].mean() > recent['Volume_MA'].mean():
            score += 20
        
        # Strong EMA slope
        ema_slope = (recent['EMA_21'].iloc[-1] - recent['EMA_21'].iloc[-10]) / recent['EMA_21'].iloc[-10]
        if ema_slope > 0.05:
            score += 15
        
        return min(score, 100)
    
    def _score_weak_uptrend(self, df: pd.DataFrame) -> float:
        """Score for weak uptrend regime"""
        score = 0
        recent = df.tail(20)
        
        if recent['Close'].iloc[-1] > recent['EMA_50'].iloc[-1]:
            score += 20
        
        if recent['Close'].iloc[-1] > recent['Close'].iloc[-10]:
            score += 15
        
        rsi = self._calculate_rsi(recent['Close'])
        if 45 < rsi < 60:
            score += 25
        
        return min(score, 100)
    
    def _score_strong_downtrend(self, df: pd.DataFrame) -> float:
        """Score for strong downtrend regime"""
        score = 0
        recent = df.tail(20)
        
        if (recent['Close'].iloc[-1] < recent['EMA_21'].iloc[-1] < 
            recent['EMA_50'].iloc[-1] < recent['EMA_200'].iloc[-1]):
            score += 30
        
        highs = recent[recent['Swing_High']]['High']
        lows = recent[recent['Swing_Low']]['Low']
        if len(highs) >= 2 and len(lows) >= 2:
            if highs.is_monotonic_decreasing and lows.is_monotonic_decreasing:
                score += 35
        
        down_days = recent[recent['Close'] < recent['Close'].shift()]
        if len(down_days) > 0 and down_days['Volume'].mean() > recent['Volume_MA'].mean():
            score += 20
        
        return min(score, 100)
    
    def _score_weak_downtrend(self, df: pd.DataFrame) -> float:
        """Score for weak downtrend regime"""
        score = 0
        recent = df.tail(20)
        
        if recent['Close'].iloc[-1] < recent['EMA_50'].iloc[-1]:
            score += 20
        
        if recent['Close'].iloc[-1] < recent['Close'].iloc[-10]:
            score += 15
        
        return min(score, 100)
    
    def _score_range_bound(self, df: pd.DataFrame) -> float:
        """Score for range-bound regime"""
        score = 0
        recent = df.tail(30)
        
        high_range = recent['High'].max()
        low_range = recent['Low'].min()
        range_pct = (high_range - low_range) / low_range
        
        if range_pct < 0.10:
            score += 40
        
        upper_touches = (recent['High'] > high_range * 0.98).sum()
        lower_touches = (recent['Low'] < low_range * 1.02).sum()
        if upper_touches >= 2 and lower_touches >= 2:
            score += 30
        
        ema_range = (recent['EMA_21'].max() - recent['EMA_21'].min()) / recent['EMA_21'].mean()
        if ema_range < 0.03:
            score += 30
        
        return min(score, 100)
    
    def _score_compression(self, df: pd.DataFrame) -> float:
        """Score for compression regime"""
        score = 0
        recent = df.tail(20)
        
        atr_slope = (recent['ATR'].iloc[-1] - recent['ATR'].iloc[-10]) / recent['ATR'].iloc[-10]
        if atr_slope < -0.20:
            score += 50
        
        first_half_range = recent.iloc[:10]['High'].max() - recent.iloc[:10]['Low'].min()
        second_half_range = recent.iloc[10:]['High'].max() - recent.iloc[10:]['Low'].min()
        if second_half_range < first_half_range * 0.7:
            score += 50
        
        return min(score, 100)
    
    def _score_accumulation(self, df: pd.DataFrame) -> float:
        """Score for accumulation regime"""
        score = 0
        recent = df.tail(20)
        
        if abs(recent['Close'].iloc[-1] - recent['Close'].iloc[-20]) / recent['Close'].iloc[-20] < 0.05:
            score += 30
        
        if recent['Volume'].mean() > df.tail(50)['Volume'].mean():
            score += 40
        
        lows = recent[recent['Swing_Low']]
        if len(lows) >= 2 and lows['Low'].is_monotonic_increasing:
            score += 30
        
        return min(score, 100)
    
    def _score_distribution(self, df: pd.DataFrame) -> float:
        """Score for distribution regime"""
        score = 0
        recent = df.tail(20)
        
        if abs(recent['Close'].iloc[-1] - recent['Close'].iloc[-20]) / recent['Close'].iloc[-20] < 0.05:
            score += 30
        
        if recent['Volume'].mean() > df.tail(50)['Volume'].mean():
            score += 40
        
        highs = recent[recent['Swing_High']]
        if len(highs) >= 2 and highs['High'].is_monotonic_decreasing:
            score += 30
        
        return min(score, 100)
    
    def _score_high_volatility(self, df: pd.DataFrame) -> float:
        """Score for high volatility regime"""
        score = 0
        recent = df.tail(20)
        
        atr_percentile = (recent['ATR'].iloc[-1] - df.tail(100)['ATR'].min()) / (
            df.tail(100)['ATR'].max() - df.tail(100)['ATR'].min())
        
        if atr_percentile > 0.80:
            score += 60
        elif atr_percentile > 0.60:
            score += 30
        
        avg_range = ((recent['High'] - recent['Low']) / recent['Close']).mean()
        if avg_range > 0.03:
            score += 40
        
        return min(score, 100)
    
    def _score_low_volatility(self, df: pd.DataFrame) -> float:
        """Score for low volatility regime"""
        score = 0
        recent = df.tail(20)
        
        atr_percentile = (recent['ATR'].iloc[-1] - df.tail(100)['ATR'].min()) / (
            df.tail(100)['ATR'].max() - df.tail(100)['ATR'].min())
        
        if atr_percentile < 0.20:
            score += 100
        elif atr_percentile < 0.40:
            score += 50
        
        return min(score, 100)
    
    def _calculate_rsi(self, prices: pd.Series, period: int = 14) -> float:
        """Calculate RSI"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi.iloc[-1]
    
    def _build_explanation(self, primary: str, score: float, all_scores: Dict) -> str:
        """Build human-readable explanation"""
        explanations = {
            'STRONG_UPTREND': "Price making consistent higher highs and higher lows with strong momentum and volume confirmation.",
            'WEAK_UPTREND': "Price trending up but with inconsistent structure and fading momentum.",
            'STRONG_DOWNTREND': "Price making consistent lower highs and lower lows with selling pressure.",
            'RANGE_BOUND': "Price oscillating between clear support and resistance with no directional bias.",
            'COMPRESSION': "Volatility contracting sharply - breakout likely imminent.",
            'ACCUMULATION': "Sideways action with elevated volume suggesting smart money accumulating.",
            'DISTRIBUTION': "Sideways action with elevated volume suggesting smart money distributing.",
            'HIGH_VOLATILITY': "Wide price swings and elevated ATR - requires wider stops.",
            'LOW_VOLATILITY': "Tight price ranges - potential energy building for next move."
        }
        
        base = f"{explanations.get(primary, 'Regime detected')} (Confidence: {score:.0f}%)"
        
        secondary = [r for r, s in all_scores.items() if s > 50 and r != primary]
        if secondary:
            base += f" Secondary characteristics: {', '.join(secondary)}."
        
        return base


# ============================================================================
# ENGINE 2: MULTI-TIMEFRAME ALIGNMENT
# ============================================================================

class MultiTimeframeEngine:
    """Analyzes alignment across multiple timeframes"""
    
    def analyze(self, df_htf: pd.DataFrame, df_mtf: pd.DataFrame, 
                df_ltf: pd.DataFrame) -> EngineResult:
        """Analyze timeframe alignment"""
        
        htf_bias = self._get_timeframe_bias(df_htf)
        mtf_bias = self._get_timeframe_bias(df_mtf)
        ltf_bias = self._get_timeframe_bias(df_ltf)
        
        alignment_score = self._calculate_alignment(htf_bias, mtf_bias, ltf_bias)
        confidence = self._determine_confidence(alignment_score)
        
        explanation = self._build_mtf_explanation(htf_bias, mtf_bias, ltf_bias, alignment_score)
        
        return EngineResult(
            score=alignment_score,
            confidence=confidence,
            signals={
                'htf_bias': htf_bias,
                'mtf_bias': mtf_bias,
                'ltf_bias': ltf_bias,
                'alignment_type': self._get_alignment_type(alignment_score)
            },
            explanation=explanation
        )
    
    def _get_timeframe_bias(self, df: pd.DataFrame) -> Dict:
        """Extract bias from single timeframe"""
        df = df.copy()
        
        df['EMA_21'] = df['Close'].ewm(span=21, adjust=False).mean()
        df['EMA_50'] = df['Close'].ewm(span=50, adjust=False).mean()
        
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        recent = df.tail(20)
        current_price = recent['Close'].iloc[-1]
        
        if current_price > recent['EMA_21'].iloc[-1] > recent['EMA_50'].iloc[-1]:
            trend = "Bullish"
            strength = 80
        elif current_price > recent['EMA_50'].iloc[-1]:
            trend = "Bullish"
            strength = 60
        elif current_price < recent['EMA_21'].iloc[-1] < recent['EMA_50'].iloc[-1]:
            trend = "Bearish"
            strength = 80
        elif current_price < recent['EMA_50'].iloc[-1]:
            trend = "Bearish"
            strength = 60
        else:
            trend = "Neutral"
            strength = 40
        
        rsi = recent['RSI'].iloc[-1]
        if rsi > 70:
            momentum = "Overbought"
        elif rsi > 50:
            momentum = "Bullish"
        elif rsi > 30:
            momentum = "Neutral"
        else:
            momentum = "Oversold"
        
        return {
            'trend': trend,
            'strength': strength,
            'momentum': momentum,
            'rsi': rsi
        }
    
    def _calculate_alignment(self, htf: Dict, mtf: Dict, ltf: Dict) -> float:
        """Calculate alignment score 0-100"""
        score = 0
        
        if htf['trend'] == mtf['trend'] == ltf['trend'] != "Neutral":
            score += 70
        elif (htf['trend'] == mtf['trend'] != "Neutral") or (mtf['trend'] == ltf['trend'] != "Neutral"):
            score += 40
        else:
            score += 10
        
        momentum_bullish = sum([1 for tf in [htf, mtf, ltf] if tf['momentum'] in ['Bullish', 'Overbought']])
        momentum_bearish = sum([1 for tf in [htf, mtf, ltf] if tf['momentum'] in ['Bearish', 'Oversold']])
        
        if momentum_bullish == 3 or momentum_bearish == 3:
            score += 30
        elif momentum_bullish >= 2 or momentum_bearish >= 2:
            score += 15
        
        return min(score, 100)
    
    def _determine_confidence(self, alignment_score: float) -> float:
        """Map alignment score to confidence"""
        if alignment_score >= 90:
            return 100
        elif alignment_score >= 70:
            return 85
        elif alignment_score >= 50:
            return 65
        else:
            return 40
    
    def _get_alignment_type(self, score: float) -> str:
        """Classify alignment quality"""
        if score >= 90:
            return "Perfect Alignment"
        elif score >= 70:
            return "Strong Alignment"
        elif score >= 50:
            return "Partial Alignment"
        else:
            return "Conflicting Timeframes"
    
    def _build_mtf_explanation(self, htf: Dict, mtf: Dict, ltf: Dict, score: float) -> str:
        """Build explanation of timeframe alignment"""
        htf_desc = f"HTF: {htf['trend']} trend"
        mtf_desc = f"MTF: {mtf['trend']} structure"
        ltf_desc = f"LTF: {ltf['trend']} momentum"
        
        quality = self._get_alignment_type(score)
        
        return f"{quality} ({score:.0f}%). {htf_desc}, {mtf_desc}, {ltf_desc}. " + \
               ("All timeframes aligned for high-confidence directional trade." if score >= 70 else
                "Some timeframe conflicts - proceed with caution.")


# ============================================================================
# ENGINE 3: TREND ANALYSIS SYSTEM
# ============================================================================

class TrendEngine:
    """Comprehensive trend analysis"""
    
    def analyze(self, df: pd.DataFrame) -> TrendResult:
        """Analyze trend direction, strength, phase, and exhaustion"""
        df = self._add_indicators(df)
        
        direction = self._determine_direction(df)
        strength = self._calculate_strength(df, direction)
        phase, phase_pct = self._identify_phase(df)
        exhaustion_risk = self._assess_exhaustion(df)
        
        score = strength
        confidence = min(strength, 100)
        
        signals = {
            'ema_21': df['EMA_21'].iloc[-1],
            'ema_50': df['EMA_50'].iloc[-1],
            'ema_200': df['EMA_200'].iloc[-1],
            'slope': self._calculate_slope(df),
            'structure': self._analyze_structure(df)
        }
        
        explanation = f"{direction.value} trend with {strength:.0f}% strength. " + \
                     f"Currently in {phase} phase ({phase_pct:.0f}%). " + \
                     f"Exhaustion risk: {exhaustion_risk}."
        
        return TrendResult(
            score=score,
            confidence=confidence,
            signals=signals,
            explanation=explanation,
            direction=direction,
            strength=strength,
            phase=f"{phase} ({phase_pct:.0f}%)",
            exhaustion_risk=exhaustion_risk
        )
    
    def _add_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add trend indicators"""
        df = df.copy()
        df['EMA_21'] = df['Close'].ewm(span=21, adjust=False).mean()
        df['EMA_50'] = df['Close'].ewm(span=50, adjust=False).mean()
        df['EMA_200'] = df['Close'].ewm(span=200, adjust=False).mean()
        
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        return df
    
    def _determine_direction(self, df: pd.DataFrame) -> TrendDirection:
        """Determine trend direction"""
        recent = df.tail(20)
        price = recent['Close'].iloc[-1]
        ema_21 = recent['EMA_21'].iloc[-1]
        ema_50 = recent['EMA_50'].iloc[-1]
        ema_200 = recent['EMA_200'].iloc[-1]
        
        if price > ema_21 > ema_50 > ema_200:
            return TrendDirection.STRONG_BULLISH
        elif price > ema_50 > ema_200:
            return TrendDirection.BULLISH
        elif price < ema_21 < ema_50 < ema_200:
            return TrendDirection.STRONG_BEARISH
        elif price < ema_50 < ema_200:
            return TrendDirection.BEARISH
        else:
            return TrendDirection.NEUTRAL
    
    def _calculate_strength(self, df: pd.DataFrame, direction: TrendDirection) -> float:
        """Calculate trend strength 0-100"""
        score = 0
        recent = df.tail(20)
        
        ema_spread = abs(recent['EMA_21'].iloc[-1] - recent['EMA_200'].iloc[-1]) / recent['EMA_200'].iloc[-1]
        score += min(ema_spread * 500, 25)
        
        structure = self._analyze_structure(df)
        if structure == "HH/HL" or structure == "LH/LL":
            score += 25
        elif structure == "Mixed":
            score += 10
        
        rsi = recent['RSI'].iloc[-1]
        if direction in [TrendDirection.STRONG_BULLISH, TrendDirection.BULLISH]:
            if rsi > 50:
                score += 25
            elif rsi > 40:
                score += 15
        elif direction in [TrendDirection.STRONG_BEARISH, TrendDirection.BEARISH]:
            if rsi < 50:
                score += 25
            elif rsi < 60:
                score += 15
        
        up_days = recent[recent['Close'] > recent['Close'].shift()]
        down_days = recent[recent['Close'] < recent['Close'].shift()]
        
        if direction in [TrendDirection.STRONG_BULLISH, TrendDirection.BULLISH]:
            if len(up_days) > 0:
                avg_up_vol = up_days['Volume'].mean()
                avg_total_vol = recent['Volume'].mean()
                if avg_up_vol > avg_total_vol:
                    score += 25
        
        return min(score, 100)
    
    def _identify_phase(self, df: pd.DataFrame) -> Tuple[str, float]:
        """Identify trend phase and % completion"""
        recent = df.tail(50)
        rsi = recent['RSI'].iloc[-1]
        
        if rsi < 50:
            return "Early", 25
        elif rsi < 70:
            return "Mid", 50
        else:
            return "Late", 80
    
    def _assess_exhaustion(self, df: pd.DataFrame) -> str:
        """Assess trend exhaustion risk"""
        exhaustion_score = 0
        recent = df.tail(20)
        
        rsi = recent['RSI'].iloc[-1]
        if rsi > 80 or rsi < 20:
            exhaustion_score += 40
        elif rsi > 75 or rsi < 25:
            exhaustion_score += 20
        
        slope = self._calculate_slope(df)
        if abs(slope) > 45:
            exhaustion_score += 30
        
        up_days = recent[recent['Close'] > recent['Close'].shift()]
        if len(up_days) > 5:
            first_half_vol = up_days.iloc[:len(up_days)//2]['Volume'].mean()
            second_half_vol = up_days.iloc[len(up_days)//2:]['Volume'].mean()
            if second_half_vol < first_half_vol * 0.8:
                exhaustion_score += 30
        
        if exhaustion_score > 60:
            return "High"
        elif exhaustion_score > 30:
            return "Medium"
        else:
            return "Low"
    
    def _calculate_slope(self, df: pd.DataFrame) -> float:
        """Calculate trend slope in degrees"""
        recent = df.tail(20)
        y_change = recent['Close'].iloc[-1] - recent['Close'].iloc[0]
        x_change = len(recent)
        slope_rad = np.arctan(y_change / x_change)
        slope_deg = np.degrees(slope_rad)
        return slope_deg
    
    def _analyze_structure(self, df: pd.DataFrame) -> str:
        """Analyze market structure"""
        recent = df.tail(30)
        
        recent['Swing_High'] = recent['High'].rolling(5, center=True).max() == recent['High']
        recent['Swing_Low'] = recent['Low'].rolling(5, center=True).min() == recent['Low']
        
        highs = recent[recent['Swing_High']]['High'].values
        lows = recent[recent['Swing_Low']]['Low'].values
        
        if len(highs) >= 2 and len(lows) >= 2:
            hh = all(highs[i] < highs[i+1] for i in range(len(highs)-1))
            hl = all(lows[i] < lows[i+1] for i in range(len(lows)-1))
            
            lh = all(highs[i] > highs[i+1] for i in range(len(highs)-1))
            ll = all(lows[i] > lows[i+1] for i in range(len(lows)-1))
            
            if hh and hl:
                return "HH/HL (Bullish)"
            elif lh and ll:
                return "LH/LL (Bearish)"
        
        return "Mixed"


# ============================================================================
# ENGINE 4: MOMENTUM DYNAMICS
# ============================================================================

class MomentumEngine:
    """Analyze momentum using RSI, MACD, ROC"""
    
    def analyze(self, df: pd.DataFrame) -> MomentumResult:
        """Complete momentum analysis"""
        df = self._add_indicators(df)
        
        recent = df.tail(20)
        
        rsi_value = recent['RSI'].iloc[-1]
        rsi_state = self._analyze_rsi(recent)
        macd_signal = self._analyze_macd(recent)
        momentum_phase = self._determine_phase(recent)
        divergence = self._detect_divergence(df)
        
        score = self._calculate_momentum_score(recent, rsi_state, macd_signal, divergence)
        
        signals = {
            'rsi': rsi_value,
            'macd': recent['MACD'].iloc[-1],
            'macd_signal': recent['MACD_Signal'].iloc[-1],
            'histogram': recent['MACD_Hist'].iloc[-1],
            'roc': recent['ROC'].iloc[-1]
        }
        
        explanation = f"RSI at {rsi_value:.1f} ({rsi_state}). MACD {macd_signal}. " + \
                     f"Momentum phase: {momentum_phase}."
        if divergence:
            explanation += f" {divergence} divergence detected."
        
        return MomentumResult(
            score=score,
            confidence=min(score, 100),
            signals=signals,
            explanation=explanation,
            rsi_value=rsi_value,
            macd_signal=macd_signal,
            momentum_phase=momentum_phase,
            divergence=divergence
        )
    
    def _add_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add momentum indicators"""
        df = df.copy()
        
        delta = df['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        ema_12 = df['Close'].ewm(span=12, adjust=False).mean()
        ema_26 = df['Close'].ewm(span=26, adjust=False).mean()
        df['MACD'] = ema_12 - ema_26
        df['MACD_Signal'] = df['MACD'].ewm(span=9, adjust=False).mean()
        df['MACD_Hist'] = df['MACD'] - df['MACD_Signal']
        
        df['ROC'] = df['Close'].pct_change(periods=10) * 100
        
        return df
    
    def _analyze_rsi(self, df: pd.DataFrame) -> str:
        """Analyze RSI state"""
        rsi = df['RSI'].iloc[-1]
        
        if rsi > 80:
            return "Extreme Overbought"
        elif rsi > 70:
            return "Overbought"
        elif rsi > 50:
            return "Bullish Range"
        elif rsi > 30:
            return "Neutral to Weak"
        elif rsi > 20:
            return "Oversold"
        else:
            return "Extreme Oversold"
    
    def _analyze_macd(self, df: pd.DataFrame) -> str:
        """Analyze MACD state"""
        macd = df['MACD'].iloc[-1]
        signal = df['MACD_Signal'].iloc[-1]
        hist = df['MACD_Hist'].iloc[-1]
        prev_hist = df['MACD_Hist'].iloc[-2]
        
        if macd > signal:
            if hist > prev_hist:
                return "Bullish and Strengthening"
            else:
                return "Bullish but Weakening"
        else:
            if hist < prev_hist:
                return "Bearish and Strengthening"
            else:
                return "Bearish but Weakening"
    
    def _determine_phase(self, df: pd.DataFrame) -> str:
        """Determine momentum phase"""
        roc = df['ROC'].iloc[-1]
        prev_roc = df['ROC'].iloc[-5:].mean()
        hist = df['MACD_Hist'].iloc[-1]
        prev_hist = df['MACD_Hist'].iloc[-2]
        
        if roc > prev_roc and hist > prev_hist:
            return "Expansion (Accelerating)"
        elif roc < prev_roc and hist < prev_hist:
            return "Contraction (Decelerating)"
        else:
            return "Reset (Recharging)"
    
    def _detect_divergence(self, df: pd.DataFrame) -> Optional[str]:
        """Detect bullish/bearish divergence"""
        recent = df.tail(30)
        
        recent['Price_High'] = recent['High'].rolling(5, center=True).max() == recent['High']
        recent['Price_Low'] = recent['Low'].rolling(5, center=True).min() == recent['Low']
        
        price_highs = recent[recent['Price_High']]['High'].tail(2)
        price_lows = recent[recent['Price_Low']]['Low'].tail(2)
        
        rsi_at_highs = recent[recent['Price_High']]['RSI'].tail(2)
        rsi_at_lows = recent[recent['Price_Low']]['RSI'].tail(2)
        
        if len(price_highs) == 2 and len(rsi_at_highs) == 2:
            if price_highs.iloc[1] > price_highs.iloc[0] and rsi_at_highs.iloc[1] < rsi_at_highs.iloc[0]:
                return "Regular Bearish"
        
        if len(price_lows) == 2 and len(rsi_at_lows) == 2:
            if price_lows.iloc[1] < price_lows.iloc[0] and rsi_at_lows.iloc[1] > rsi_at_lows.iloc[0]:
                return "Regular Bullish"
        
        return None
    
    def _calculate_momentum_score(self, df: pd.DataFrame, rsi_state: str, 
                                   macd_signal: str, divergence: Optional[str]) -> float:
        """Calculate overall momentum score"""
        score = 0
        
        rsi = df['RSI'].iloc[-1]
        if 40 <= rsi <= 70:
            score += 30
        elif 30 <= rsi <= 80:
            score += 15
        
        if "Strengthening" in macd_signal:
            score += 30
        elif "Weakening" in macd_signal:
            score += 15
        
        hist_change = df['MACD_Hist'].iloc[-1] - df['MACD_Hist'].iloc[-5:].mean()
        if abs(hist_change) > 0:
            score += 20
        
        if divergence is None:
            score += 20
        elif "Hidden" in str(divergence):
            score += 15
        else:
            score -= 10
        
        return min(max(score, 0), 100)


# ============================================================================
# MAIN MARKET INTELLIGENCE ENGINE - INDIAN STOCKS
# ============================================================================

class IndianMarketIntelligenceEngine:
    """Main orchestrator for Indian stock analysis"""
    
    def __init__(self):
        self.regime_engine = RegimeEngine()
        self.mtf_engine = MultiTimeframeEngine()
        self.trend_engine = TrendEngine()
        self.momentum_engine = MomentumEngine()
        self.data_fetcher = IndianStockDataFetcher()
        
    def analyze_stock(self, symbol: str, period: str = "1y") -> Dict:
        """
        Complete analysis pipeline for Indian stocks
        
        Parameters:
        - symbol: Stock ticker (e.g., 'RELIANCE', 'TCS', 'INFY')
        - period: Data period for analysis
        
        Returns:
        - Complete analysis with all 3 strategy modes
        """
        print(f"\n{'='*80}")
        print(f"ANALYZING INDIAN STOCK: {symbol.upper()}")
        print(f"{'='*80}\n")
        
        # Fetch live data
        try:
            stock_info = self.data_fetcher.get_stock_info(symbol)
            print(f"📊 Company: {stock_info.get('name', symbol)}")
            print(f"   Exchange: {stock_info.get('exchange', 'N/A')}")
            print(f"   Sector: {stock_info.get('sector', 'N/A')}")
            print(f"   Industry: {stock_info.get('industry', 'N/A')}\n")
        except:
            stock_info = {}
        
        # Fetch different timeframes
        df_daily = self.data_fetcher.fetch_stock_data(symbol, period=period, interval="1d")
        
        # For Indian stocks, use weekly for HTF
        try:
            df_weekly = self.data_fetcher.fetch_stock_data(symbol, period="2y", interval="1wk")
        except:
            print("⚠️  Using daily data for all timeframes")
            df_weekly = df_daily.copy()
        
        df_htf = df_weekly
        df_mtf = df_daily
        df_ltf = df_daily
        
        # Run all engines
        print("\n" + "="*80)
        print("Running Engine 1: Market Regime Classification...")
        regime_result = self.regime_engine.analyze(df_mtf)
        
        print("Running Engine 2: Multi-Timeframe Alignment...")
        mtf_result = self.mtf_engine.analyze(df_htf, df_mtf, df_ltf)
        
        print("Running Engine 3: Trend Analysis...")
        trend_result = self.trend_engine.analyze(df_mtf)
        
        print("Running Engine 4: Momentum Dynamics...")
        momentum_result = self.momentum_engine.analyze(df_mtf)
        
        print("\nRunning Signal Fusion Brain...")
        fusion_result = self._fuse_signals(
            regime_result, mtf_result, trend_result, momentum_result
        )
        
        print("Generating Trade Structures...")
        conservative_setup = self._generate_conservative_strategy(
            df_mtf, fusion_result, trend_result
        )
        balanced_setup = self._generate_balanced_strategy(
            df_mtf, fusion_result, trend_result
        )
        aggressive_setup = self._generate_aggressive_strategy(
            df_mtf, fusion_result, trend_result
        )
        
        # Compile final report
        report = self._compile_report(
            symbol=symbol,
            stock_info=stock_info,
            regime_result=regime_result,
            mtf_result=mtf_result,
            trend_result=trend_result,
            momentum_result=momentum_result,
            fusion_result=fusion_result,
            conservative=conservative_setup,
            balanced=balanced_setup,
            aggressive=aggressive_setup,
            current_price=df_mtf['Close'].iloc[-1]
        )
        
        return report
    
    def _fuse_signals(self, regime: EngineResult, mtf: EngineResult,
                     trend: TrendResult, momentum: MomentumResult) -> Dict:
        """Central fusion brain that combines all engine outputs"""
        primary_regime = regime.signals['primary_regime']
        
        if 'TREND' in primary_regime:
            weights = {
                'trend': 0.30,
                'momentum': 0.25,
                'mtf': 0.20,
                'regime': 0.25
            }
        elif 'RANGE' in primary_regime:
            weights = {
                'trend': 0.10,
                'momentum': 0.20,
                'mtf': 0.30,
                'regime': 0.40
            }
        else:
            weights = {
                'trend': 0.25,
                'momentum': 0.25,
                'mtf': 0.25,
                'regime': 0.25
            }
        
        total_score = (
            trend.score * weights['trend'] +
            momentum.score * weights['momentum'] +
            mtf.score * weights['mtf'] +
            regime.score * weights['regime']
        )
        
        if total_score > 65:
            if trend.direction in [TrendDirection.STRONG_BULLISH, TrendDirection.BULLISH]:
                bias = "BULLISH"
            elif trend.direction in [TrendDirection.STRONG_BEARISH, TrendDirection.BEARISH]:
                bias = "BEARISH"
            else:
                bias = "NEUTRAL"
        elif total_score > 35:
            bias = "NEUTRAL"
        else:
            bias = "UNCLEAR"
        
        base_confidence = total_score
        
        if mtf.score > 80:
            base_confidence += 15
        
        if trend.direction == TrendDirection.NEUTRAL:
            base_confidence -= 10
        
        confidence = min(max(base_confidence, 0), 100)
        
        if confidence > 70 and mtf.score > 70:
            risk_grade = RiskGrade.LOW
        elif confidence > 50:
            risk_grade = RiskGrade.MEDIUM
        else:
            risk_grade = RiskGrade.HIGH
        
        quality_score = confidence * (1 - (0 if risk_grade == RiskGrade.LOW else 
                                          0.3 if risk_grade == RiskGrade.MEDIUM else 0.5))
        
        if quality_score > 80:
            quality = TradeQuality.EXCELLENT
        elif quality_score > 60:
            quality = TradeQuality.GOOD
        elif quality_score > 40:
            quality = TradeQuality.FAIR
        else:
            quality = TradeQuality.POOR
        
        return {
            'bias': bias,
            'confidence': confidence,
            'risk_grade': risk_grade,
            'quality': quality,
            'total_score': total_score,
            'weights': weights
        }
    
    def _generate_conservative_strategy(self, df: pd.DataFrame, 
                                       fusion: Dict, trend: TrendResult) -> TradeSetup:
        """Generate conservative trade setup"""
        current_price = df['Close'].iloc[-1]
        atr = self._calculate_atr(df)
        
        if fusion['bias'] == "BULLISH":
            action = "BUY"
            entry_low = current_price * 0.97
            entry_high = current_price * 0.99
            stop_loss = current_price * 0.94
            targets = {
                'T1 (50%)': current_price * 1.03,
                'T2 (30%)': current_price * 1.06,
                'T3 (20%)': current_price * 1.09
            }
            
        elif fusion['bias'] == "BEARISH":
            action = "SELL"
            entry_low = current_price * 1.01
            entry_high = current_price * 1.03
            stop_loss = current_price * 1.06
            targets = {
                'T1 (50%)': current_price * 0.97,
                'T2 (30%)': current_price * 0.94,
                'T3 (20%)': current_price * 0.91
            }
        else:
            action = "HOLD"
            entry_low = entry_high = current_price
            stop_loss = current_price - (2.0 * atr)
            targets = {'T1': current_price + (2.0 * atr)}
        
        risk = abs(current_price - stop_loss)
        reward = abs(targets['T1 (50%)'] - current_price) if 'T1 (50%)' in targets else 0
        risk_reward = reward / risk if risk > 0 else 0
        
        return TradeSetup(
            action=action,
            entry_zone=(entry_low, entry_high),
            stop_loss=stop_loss,
            targets=targets,
            expected_holding_time="10-20 days",
            risk_reward=risk_reward,
            confidence=fusion['confidence'] * 0.9,
            explanation=f"Conservative approach waiting for confirmed {fusion['bias'].lower()} structure with deep pullback entry. Wide stop protects capital.",
            position_size_pct=1.0
        )
    
    def _generate_balanced_strategy(self, df: pd.DataFrame, 
                                   fusion: Dict, trend: TrendResult) -> TradeSetup:
        """Generate balanced trade setup"""
        current_price = df['Close'].iloc[-1]
        atr = self._calculate_atr(df)
        
        if fusion['bias'] == "BULLISH":
            action = "BUY"
            entry_low = current_price * 0.985
            entry_high = current_price * 1.00
            stop_loss = current_price * 0.95
            targets = {
                'T1 (40%)': current_price * 1.04,
                'T2 (40%)': current_price * 1.08,
                'T3 (20%)': current_price * 1.12
            }
        elif fusion['bias'] == "BEARISH":
            action = "SELL"
            entry_low = current_price * 1.00
            entry_high = current_price * 1.015
            stop_loss = current_price * 1.05
            targets = {
                'T1 (40%)': current_price * 0.96,
                'T2 (40%)': current_price * 0.92,
                'T3 (20%)': current_price * 0.88
            }
        else:
            action = "HOLD"
            entry_low = entry_high = current_price
            stop_loss = current_price - (1.5 * atr)
            targets = {'T1': current_price + (1.5 * atr)}
        
        risk = abs(current_price - stop_loss)
        reward = abs(targets['T1 (40%)'] - current_price) if 'T1 (40%)' in targets else 0
        risk_reward = reward / risk if risk > 0 else 0
        
        return TradeSetup(
            action=action,
            entry_zone=(entry_low, entry_high),
            stop_loss=stop_loss,
            targets=targets,
            expected_holding_time="7-14 days",
            risk_reward=risk_reward,
            confidence=fusion['confidence'],
            explanation=f"Balanced risk/reward approach with moderate pullback entry on {fusion['bias'].lower()} setup. Standard stops with measured targets.",
            position_size_pct=1.5
        )
    
    def _generate_aggressive_strategy(self, df: pd.DataFrame, 
                                     fusion: Dict, trend: TrendResult) -> TradeSetup:
        """Generate aggressive trade setup"""
        current_price = df['Close'].iloc[-1]
        atr = self._calculate_atr(df)
        
        if fusion['bias'] == "BULLISH":
            action = "BUY"
            entry_low = current_price * 0.995
            entry_high = current_price * 1.005
            stop_loss = current_price * 0.97
            targets = {
                'T1 (25%)': current_price * 1.05,
                'T2 (35%)': current_price * 1.10,
                'T3 (40%)': current_price * 1.18
            }
        elif fusion['bias'] == "BEARISH":
            action = "SELL"
            entry_low = current_price * 0.995
            entry_high = current_price * 1.005
            stop_loss = current_price * 1.03
            targets = {
                'T1 (25%)': current_price * 0.95,
                'T2 (35%)': current_price * 0.90,
                'T3 (40%)': current_price * 0.82
            }
        else:
            action = "HOLD"
            entry_low = entry_high = current_price
            stop_loss = current_price - (1.0 * atr)
            targets = {'T1': current_price + (1.0 * atr)}
        
        risk = abs(current_price - stop_loss)
        reward = abs(targets['T3 (40%)'] - current_price) if 'T3 (40%)' in targets else 0
        risk_reward = reward / risk if risk > 0 else 0
        
        return TradeSetup(
            action=action,
            entry_zone=(entry_low, entry_high),
            stop_loss=stop_loss,
            targets=targets,
            expected_holding_time="3-7 days",
            risk_reward=risk_reward,
            confidence=fusion['confidence'] * 0.8,
            explanation=f"Aggressive early entry on {fusion['bias'].lower()} momentum with tight stops and extended targets. Higher risk, higher reward potential.",
            position_size_pct=2.5
        )
    
    def _calculate_atr(self, df: pd.DataFrame, period: int = 14) -> float:
        """Calculate Average True Range"""
        high_low = df['High'] - df['Low']
        high_close = np.abs(df['High'] - df['Close'].shift())
        low_close = np.abs(df['Low'] - df['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = np.max(ranges, axis=1)
        atr = true_range.rolling(period).mean()
        return atr.iloc[-1]
    
    def _compile_report(self, **kwargs) -> Dict:
        """Compile final analysis report"""
        return {
            'symbol': kwargs['symbol'],
            'stock_info': kwargs.get('stock_info', {}),
            'current_price': kwargs.get('current_price', 0),
            'market_summary': {
                'regime': kwargs['regime_result'].signals['primary_regime'],
                'trend': kwargs['trend_result'].direction.value,
                'momentum': kwargs['momentum_result'].momentum_phase,
                'mtf_alignment': kwargs['mtf_result'].signals['alignment_type'],
                'quality': kwargs['fusion_result']['quality'].value
            },
            'fusion_result': kwargs['fusion_result'],
            'strategies': {
                'conservative': kwargs['conservative'],
                'balanced': kwargs['balanced'],
                'aggressive': kwargs['aggressive']
            },
            'engine_details': {
                'regime': kwargs['regime_result'],
                'trend': kwargs['trend_result'],
                'momentum': kwargs['momentum_result'],
                'mtf': kwargs['mtf_result']
            }
        }
    
    def print_report(self, report: Dict):
        """Pretty print the analysis report for Indian stocks"""
        print(f"\n{'='*80}")
        print(f"📈 INDIAN STOCK ANALYSIS REPORT - {report['symbol'].upper()}")
        print(f"{'='*80}")
        
        # Stock info
        info = report.get('stock_info', {})
        if info:
            print(f"\n📊 Company Information:")
            print(f"   Name: {info.get('name', 'N/A')}")
            print(f"   Symbol: {info.get('symbol', 'N/A')}")
            print(f"   Exchange: {info.get('exchange', 'N/A')}")
            print(f"   Sector: {info.get('sector', 'N/A')}")
            print(f"   Industry: {info.get('industry', 'N/A')}")
            if info.get('market_cap') != 'N/A':
                market_cap = info.get('market_cap', 0)
                if market_cap >= 10000000000:  # 1000 Crore
                    print(f"   Market Cap: ₹{market_cap/10000000:.2f} Crore")
                else:
                    print(f"   Market Cap: ₹{market_cap:,.0f}")
            if info.get('pe_ratio') != 'N/A':
                print(f"   P/E Ratio: {info.get('pe_ratio', 'N/A'):.2f}")
        
        print(f"\n💰 Current Price: ₹{report.get('current_price', 0):.2f}")
        
        print(f"\n{'='*80}")
        print(f"📌 MARKET SUMMARY")
        print(f"{'='*80}")
        
        summary = report['market_summary']
        print(f"Market Regime: {summary['regime']}")
        print(f"Trend Bias: {summary['trend']}")
        print(f"Momentum State: {summary['momentum']}")
        print(f"MTF Alignment: {summary['mtf_alignment']}")
        print(f"Overall Quality: {summary['quality']}")
        
        print(f"\n{'='*80}")
        print(f"🧠 SIGNAL FUSION RESULT")
        print(f"{'='*80}")
        
        fusion = report['fusion_result']
        print(f"Final Bias: {fusion['bias']}")
        print(f"Confidence: {fusion['confidence']:.1f}%")
        print(f"Risk Grade: {fusion['risk_grade'].value}")
        print(f"Trade Quality: {fusion['quality'].value}")
        
        # Print all 3 strategies
        for mode_name, mode_data in report['strategies'].items():
            print(f"\n{'='*80}")
            print(f"{'🛡️' if mode_name == 'conservative' else '⚖️' if mode_name == 'balanced' else '🚀'} {mode_name.upper()} STRATEGY")
            print(f"{'='*80}")
            
            setup = mode_data
            print(f"Action: {setup.action}")
            print(f"Entry Zone: ₹{setup.entry_zone[0]:.2f} - ₹{setup.entry_zone[1]:.2f}")
            print(f"Stop Loss: ₹{setup.stop_loss:.2f}")
            print(f"Targets:")
            for target, price in setup.targets.items():
                print(f"  {target}: ₹{price:.2f}")
            print(f"Expected Holding: {setup.expected_holding_time}")
            print(f"Risk/Reward: {setup.risk_reward:.2f}:1")
            print(f"Confidence: {setup.confidence:.1f}%")
            print(f"Position Size: {setup.position_size_pct}% of account")
            print(f"\nExplanation:")
            print(f"  {setup.explanation}")
        
        print(f"\n{'='*80}")
        print(f"⚠️  DISCLAIMER")
        print(f"{'='*80}")
        print("This analysis is for educational purposes only.")
        print("Not financial advice. Always do your own research.")
        print("Past performance does not guarantee future results.")
        print("Consult SEBI registered financial advisors before investing.")
        print(f"{'='*80}\n")


# ============================================================================
# INTERACTIVE USAGE FUNCTION FOR INDIAN STOCKS
# ============================================================================

def analyze_indian_stocks_interactive():
    """Interactive function to analyze Indian stocks"""
    engine = IndianMarketIntelligenceEngine()
    
    print("\n" + "="*80)
    print("🇮🇳 INDIAN STOCK MARKET INTELLIGENCE ENGINE")
    print("="*80)
    print("\nWelcome! This system provides comprehensive technical analysis")
    print("for NSE and BSE listed stocks.")
    print("\nEnter stock ticker symbols to analyze (comma-separated)")
    print("\nPopular stocks:")
    print("  • RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK")
    print("  • WIPRO, TATAMOTORS, BAJFINANCE, SBIN, ITC")
    print("  • BHARTIARTL, KOTAKBANK, LT, ASIANPAINT, HINDUNILVR")
    print("\nNote: .NS suffix will be added automatically for NSE stocks")
    print("="*80 + "\n")
    
    # Get user input
    user_input = input("Enter stock ticker(s): ").strip().upper()
    
    if not user_input:
        print("No input provided. Using default: RELIANCE")
        symbols = ['RELIANCE']
    else:
        symbols = [s.strip() for s in user_input.split(',')]
    
    # Analyze each stock
    for symbol in symbols:
        try:
            report = engine.analyze_stock(symbol)
            engine.print_report(report)
        except Exception as e:
            print(f"\n❌ Error analyzing {symbol}: {str(e)}")
            print(f"   Please check if the ticker is correct.\n")
    
    print("\n✅ Analysis complete!")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Interactive mode for Indian stocks
    analyze_indian_stocks_interactive()
    
    # Or analyze specific Indian stocks directly:
    # engine = IndianMarketIntelligenceEngine()
    # report = engine.analyze_stock("RELIANCE")
    # engine.print_report(report)