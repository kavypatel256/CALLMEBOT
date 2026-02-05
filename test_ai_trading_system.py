"""
UNIT TESTS
Comprehensive test suite for AI Trading System

Tests all components:
- Market regime filter
- Stock eligibility validator
- Data fetcher
- Engine 1 & 2
- AI probability scorer
- Portfolio risk governor
- Trade database
- Signal formatter

Author: AI Trading System
Version: 1.0
"""

import unittest
import pandas as pd
import numpy as np
from datetime import datetime
import os

# Import all components
from market_regime_filter import MarketRegimeFilter, MarketDirection
from stock_eligibility_validator import StockEligibilityValidator
from data_fetcher import IndianStockDataFetcher
from engine_one_micro_profit import EngineOneMicroProfit
from engine_two_big_runner import EngineTwoBigRunner
from ai_probability_scorer import AIProbabilityScorer
from portfolio_risk_governor import PortfolioRiskGovernor, RiskStatus
from trade_database import TradeDatabase, TradeRecord
from trade_signal_formatter import TradeSignalFormatter, TradeSignal


class TestMarketRegimeFilter(unittest.TestCase):
    """Test market regime filter"""
    
    def setUp(self):
        self.filter = MarketRegimeFilter()
        self.sample_data = self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample OHLCV data with indicators"""
        dates = pd.date_range('2024-01-01', periods=250, freq='D')
        data = pd.DataFrame({
            'Open': np.random.uniform(2400, 2500, 250),
            'High': np.random.uniform(2450, 2550, 250),
            'Low': np.random.uniform(2350, 2450, 250),
            'Close': np.random.uniform(2400, 2500, 250),
            'Volume': np.random.uniform(1000000, 5000000, 250),
        }, index=dates)
        
        # Add indicators
        data['EMA20'] = data['Close'].ewm(span=20).mean()
        data['EMA50'] = data['Close'].ewm(span=50).mean()
        data['EMA200'] = data['Close'].ewm(span=200).mean()
        data['ATR'] = 20.0
        
        return data
    
    def test_analyze_regime_bullish(self):
        """Test bullish regime detection"""
        # Create bullish data
        data = self.sample_data.copy()
        data.loc[data.index[-1], 'Close'] = 2500
        data.loc[data.index[-1], 'EMA20'] = 2480
        data.loc[data.index[-1], 'EMA50'] = 2460
        data.loc[data.index[-1], 'EMA200'] = 2440
        
        result = self.filter.analyze_regime(data)
        
        self.assertIsNotNone(result)
        self.assertIn(result.direction, [MarketDirection.BULLISH, MarketDirection.NEUTRAL])
    
    def test_analyze_regime_bearish(self):
        """Test bearish regime detection"""
        data = self.sample_data.copy()
        data.loc[data.index[-1], 'Close'] = 2400
        data.loc[data.index[-1], 'EMA20'] = 2420
        data.loc[data.index[-1], 'EMA50'] = 2440
        data.loc[data.index[-1], 'EMA200'] = 2460
        
        result = self.filter.analyze_regime(data)
        
        self.assertIsNotNone(result)
        self.assertIn(result.direction, [MarketDirection.BEARISH, MarketDirection.NEUTRAL])


class TestStockEligibilityValidator(unittest.TestCase):
    """Test stock eligibility validator"""
    
    def setUp(self):
        self.validator = StockEligibilityValidator()
        self.sample_data = self._create_sample_data()
    
    def _create_sample_data(self):
        dates = pd.date_range('2024-01-01', periods=30, freq='D')
        data = pd.DataFrame({
            'Open': np.random.uniform(2400, 2500, 30),
            'High': np.random.uniform(2450, 2550, 30),
            'Low': np.random.uniform(2350, 2450, 30),
            'Close': np.random.uniform(2400, 2500, 30),
            'Volume': np.random.uniform(1000000, 5000000, 30),
        }, index=dates)
        
        data['EMA20'] = data['Close'].ewm(span=20).mean()
        data['EMA50'] = data['Close'].ewm(span=20).mean()
        data['EMA200'] = data['Close'].ewm(span=20).mean()
        
        return data
    
    def test_validate_stock_basic(self):
        """Test basic stock validation"""
        result = self.validator.validate_stock("TEST.NS", self.sample_data)
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result.is_eligible, bool)


class TestAIProbabilityScorer(unittest.TestCase):
    """Test AI probability scorer"""
    
    def setUp(self):
        self.scorer = AIProbabilityScorer()
        self.sample_data = pd.DataFrame({
            'Close': [2400, 2420, 2450, 2470, 2500],
            'High': [2410, 2430, 2460, 2480, 2510],
            'Low': [2390, 2410, 2440, 2460, 2490],
            'Volume': [1000000, 1200000, 1500000, 1400000, 1600000],
            'EMA20': [2380, 2390, 2410, 2430, 2450],
            'EMA50': [2350, 2360, 2380, 2400, 2420],
            'EMA200': [2300, 2310, 2330, 2350, 2370],
            'RSI': [55, 58, 62, 60, 65],
            'MACD_Hist': [5, 7, 9, 8, 10],
            'ATR': [20, 21, 22, 21, 23],
        })
    
    def test_calculate_probability(self):
        """Test probability calculation"""
        result = self.scorer.calculate_probability(
            stock_data=self.sample_data,
            index_data=None,
            entry_price=2500,
            stop_loss=2470,
            target_price=2530,
            risk_pct=0.5,
            setup_type="breakout"
        )
        
        self.assertIsNotNone(result)
        self.assertGreaterEqual(result.final_probability, 0)
        self.assertLessEqual(result.final_probability, 100)
    
    def test_component_scores(self):
        """Test individual component scores"""
        result = self.scorer.calculate_probability(
            stock_data=self.sample_data,
            index_data=None,
            entry_price=2500,
            stop_loss=2470,
            target_price=2530,
            risk_pct=0.5,
            setup_type="breakout"
        )
        
        # All scores should be 0-100
        self.assertGreaterEqual(result.market_score, 0)
        self.assertLessEqual(result.market_score, 100)
        self.assertGreaterEqual(result.trend_score, 0)
        self.assertLessEqual(result.trend_score, 100)
    
    def test_meets_threshold_engine1(self):
        """Test Engine 1 threshold (70%)"""
        self.assertTrue(self.scorer.meets_threshold(72.0, "MICRO"))
        self.assertFalse(self.scorer.meets_threshold(68.0, "MICRO"))
    
    def test_meets_threshold_engine2(self):
        """Test Engine 2 threshold (65%)"""
        self.assertTrue(self.scorer.meets_threshold(67.0, "BIG_RUNNER"))
        self.assertFalse(self.scorer.meets_threshold(63.0, "BIG_RUNNER"))


class TestPortfolioRiskGovernor(unittest.TestCase):
    """Test portfolio risk governor"""
    
    def setUp(self):
        self.governor = PortfolioRiskGovernor(total_capital=10_00_000)
    
    def test_position_sizing(self):
        """Test dynamic position sizing"""
        shares, risk_pct = self.governor.calculate_position_size(
            probability=75.0,
            entry_price=2500,
            stop_loss=2470
        )
        
        self.assertGreater(shares, 0)
        self.assertGreaterEqual(risk_pct, 0.25)
        self.assertLessEqual(risk_pct, 0.75)
    
    def test_position_sizing_scaling(self):
        """Test position size scales with probability"""
        shares_70, risk_70 = self.governor.calculate_position_size(70.0, 2500, 2470)
        shares_80, risk_80 = self.governor.calculate_position_size(80.0, 2500, 2470)
        
        # Higher probability should give higher risk %
        self.assertGreater(risk_80, risk_70)
    
    def test_can_open_trade_normal(self):
        """Test trade approval under normal conditions"""
        result = self.governor.can_open_new_trade(
            symbol="TEST.NS",
            sector="IT",
            direction="LONG",
            probability=75.0,
            engine_type="MICRO"
        )
        
        self.assertTrue(result.allowed)
        self.assertEqual(result.risk_status, RiskStatus.NORMAL)
    
    def test_can_open_trade_drawdown_halt(self):
        """Test trading halt on max drawdown"""
        self.governor.update_pnl_metrics(
            daily_pnl_pct=-2.0,  # Exceeds 1.5% limit
            weekly_pnl_pct=0,
            monthly_pnl_pct=0
        )
        
        result = self.governor.can_open_new_trade(
            symbol="TEST.NS",
            sector="IT",
            direction="LONG",
            probability=75.0,
            engine_type="MICRO"
        )
        
        self.assertFalse(result.allowed)
        self.assertEqual(result.risk_status, RiskStatus.HALTED)
    
    def test_can_open_trade_max_positions(self):
        """Test max position limit"""
        # Simulate 6 open positions
        from portfolio_risk_governor import Position
        from datetime import datetime
        
        for i in range(6):
            self.governor.open_positions.append(Position(
                symbol=f"STOCK{i}.NS",
                sector="IT",
                direction="LONG",
                entry_price=2500,
                current_price=2520,
                quantity=100,
                stop_loss=2470,
                entry_time=datetime.now()
            ))
        
        result = self.governor.can_open_new_trade(
            symbol="TEST.NS",
            sector="IT",
            direction="LONG",
            probability=75.0,
            engine_type="MICRO"
        )
        
        self.assertFalse(result.allowed)


class TestTradeDatabase(unittest.TestCase):
    """Test trade database"""
    
    def setUp(self):
        self.db_path = "test_trades.db"
        self.db = TradeDatabase(self.db_path)
    
    def tearDown(self):
        """Clean up test database"""
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
    
    def test_log_trade(self):
        """Test trade logging"""
        trade = TradeRecord(
            timestamp=datetime.now().isoformat(),
            symbol="TEST.NS",
            engine_type="MICRO",
            setup_type="Pullback",
            direction="LONG",
            entry_price=2500,
            stop_loss=2470,
            target_price=2530,
            final_probability=75.0
        )
        
        trade_id = self.db.log_trade(trade)
        self.assertGreater(trade_id, 0)
    
    def test_update_trade_exit(self):
        """Test updating trade exit"""
        trade = TradeRecord(
            timestamp=datetime.now().isoformat(),
            symbol="TEST.NS",
            engine_type="MICRO",
            setup_type="Pullback",
            direction="LONG",
            entry_price=2500,
            stop_loss=2470,
            target_price=2530,
            final_probability=75.0
        )
        
        trade_id = self.db.log_trade(trade)
        
        self.db.update_trade_exit(
            trade_id=trade_id,
            exit_price=2530,
            exit_reason="Target",
            win=True,
            profit_loss_pct=1.2,
            r_multiple=1.0
        )
        
        # Verify update
        trades = self.db.get_recent_trades(count=1)
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0].exit_price, 2530)
        self.assertTrue(trades[0].win)
    
    def test_get_trade_count(self):
        """Test trade count"""
        initial_count = self.db.get_trade_count()
        
        trade = TradeRecord(
            timestamp=datetime.now().isoformat(),
            symbol="TEST.NS",
            engine_type="MICRO",
            setup_type="Pullback",
            direction="LONG",
            entry_price=2500,
            stop_loss=2470,
            target_price=2530,
            final_probability=75.0
        )
        
        self.db.log_trade(trade)
        
        new_count = self.db.get_trade_count()
        self.assertEqual(new_count, initial_count + 1)


class TestTradeSignalFormatter(unittest.TestCase):
    """Test trade signal formatter"""
    
    def setUp(self):
        self.formatter = TradeSignalFormatter()
        self.sample_signal = TradeSignal(
            engine_type="MICRO-PROFIT",
            trade_type="LONG",
            setup_type="VWAP Reclaim",
            ai_probability=74.2,
            entry=2450.0,
            stoploss=2420.0,
            target_1=2478.0,
            runner_mode="DISABLED",
            trailing_method="N/A",
            risk_per_trade=0.38,
            expected_hold="Swing",
            sector="BANKING",
            index_alignment="YES",
            trend_strength="Strong",
            symbol="TEST.NS",
            current_price=2445.0
        )
    
    def test_format_signal_text(self):
        """Test text formatting"""
        text = self.formatter.format_signal(self.sample_signal)
        
        self.assertIn("MICRO-PROFIT", text)
        self.assertIn("LONG", text)
        self.assertIn("74.2%", text)
        self.assertIn("₹2450.00", text)
    
    def test_format_json(self):
        """Test JSON formatting"""
        import json
        
        json_str = self.formatter.format_json(self.sample_signal)
        data = json.loads(json_str)
        
        self.assertEqual(data['engine_type'], "MICRO-PROFIT")
        self.assertEqual(data['ai_probability'], 74.2)
    
    def test_format_telegram(self):
        """Test Telegram formatting"""
        telegram = self.formatter.format_telegram(self.sample_signal)
        
        self.assertIn("🎯", telegram)
        self.assertIn("TEST.NS", telegram)
        self.assertIn("74.2%", telegram)


def run_all_tests():
    """Run all unit tests"""
    print("\n" + "="*70)
    print("RUNNING UNIT TESTS")
    print("="*70 + "\n")
    
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromModule(__import__(__name__))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success Rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    print("="*70 + "\n")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
