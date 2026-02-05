"""
BACKTESTING ENGINE
Historical simulation and performance validation

Features:
- Replay historical data
- Test both engines
- Calculate performance metrics
- Validate probability calibration
- Generate comprehensive reports

Author: AI Trading System
Version: 1.0
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig
from data_fetcher import IndianStockDataFetcher


@dataclass
class BacktestTrade:
    """Single backtest trade"""
    entry_date: str
    exit_date: Optional[str]
    symbol: str
    engine: str
    setup: str
    direction: str
    entry_price: float
    stop_loss: float
    target: float
    exit_price: Optional[float]
    exit_reason: Optional[str]
    probability: float
    position_size: int
    risk_pct: float
    win: Optional[bool]
    pnl_pct: Optional[float]
    r_multiple: Optional[float]


@dataclass
class BacktestMetrics:
    """Backtest performance metrics"""
    # Overview
    total_trades: int
    winning_trades: int
    losing_trades: int
    win_rate: float
    
    # Returns
    total_return_pct: float
    avg_win_pct: float
    avg_loss_pct: float
    profit_factor: float
    expectancy: float
    
    # Risk
    max_drawdown_pct: float
    sharpe_ratio: float
    sortino_ratio: float
    
    # Engine breakdown
    engine1_trades: int
    engine1_win_rate: float
    engine2_trades: int
    engine2_win_rate: float
    
    # Probability calibration
    calibration_error: float
    predicted_vs_actual: Dict[str, float] = field(default_factory=dict)
    
    # Trade list
    trades: List[BacktestTrade] = field(default_factory=list)


class BacktestEngine:
    """
    Historical backtesting engine
    
    Simulates trading system on historical data
    """
    
    def __init__(self, config: Optional[TwoEngineConfig] = None):
        """
        Initialize backtest engine
        
        Args:
            config: Trading system configuration
        """
        self.config = config or TwoEngineConfig()
        self.system = TradingSystemOrchestrator(self.config)
        self.data_fetcher = IndianStockDataFetcher()
        
        # Backtest state
        self.trades: List[BacktestTrade] = []
        self.equity_curve: List[float] = []
        self.starting_capital = self.config.capital
        self.current_capital = self.config.capital
    
    def run_backtest(self,
                    symbols: List[str],
                    sectors: Dict[str, str],
                    start_date: str,
                    end_date: str,
                    hold_days: int = 5) -> BacktestMetrics:
        """
        Run backtest on historical data
        
        Args:
            symbols: List of stock symbols
            sectors: Dict mapping symbols to sectors
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            hold_days: Max holding period in days
        
        Returns:
            BacktestMetrics with full results
        """
        print(f"\n{'='*70}")
        print(f"BACKTESTING: {start_date} to {end_date}")
        print(f"Symbols: {len(symbols)}")
        print(f"Starting Capital: ₹{self.starting_capital:,.0f}")
        print(f"{'='*70}\n")
        
        # Convert date strings to datetime
        start_dt = pd.to_datetime(start_date)
        end_dt = pd.to_datetime(end_date)
        
        # Fetch historical data for all symbols
        print("Fetching historical data...")
        historical_data = {}
        for symbol in symbols:
            data = self.data_fetcher.fetch_stock_data(
                symbol,
                period="2y",  # Get enough history for indicators
                interval="1d"
            )
            if data is not None:
                historical_data[symbol] = data
                print(f"  ✅ {symbol}: {len(data)} bars")
            else:
                print(f"  ❌ {symbol}: Failed to fetch")
        
        if not historical_data:
            print("\n❌ No data fetched. Aborting backtest.")
            return None
        
        print(f"\n✅ Loaded data for {len(historical_data)} symbols")
        
        # Simulate day-by-day
        print("\nSimulating trades...")
        current_date = start_dt
        scan_count = 0
        
        while current_date <= end_dt:
            # Scan for setups on this date
            for symbol, data in historical_data.items():
                # Get data up to current_date
                data_upto = data[data.index <= current_date]
                
                if len(data_upto) < 200:  # Need history for EMA200
                    continue
                
                # Check for trade setup
                sector = sectors.get(symbol, "UNKNOWN")
                self._check_for_setup(
                    symbol=symbol,
                    sector=sector,
                    data=data_upto,
                    data_full=data,
                    entry_date=current_date,
                    hold_days=hold_days
                )
            
            # Move to next day
            current_date += timedelta(days=1)
            scan_count += 1
            
            if scan_count % 30 == 0:
                print(f"  Scanned {scan_count} days, {len(self.trades)} trades so far...")
        
        print(f"\n✅ Backtest complete: {len(self.trades)} trades generated")
        
        # Calculate metrics
        metrics = self._calculate_metrics()
        
        # Print summary
        self._print_summary(metrics)
        
        return metrics
    
    def _check_for_setup(self,
                        symbol: str,
                        sector: str,
                        data: pd.DataFrame,
                        data_full: pd.DataFrame,
                        entry_date: datetime,
                        hold_days: int):
        """Check for trade setup on a specific date"""
        try:
            # Analyze stock (similar to live trading)
            result = self.system.analyze_stock(symbol, sector=sector)
            
            if result.get('status') != 'SUCCESS' or not result.get('signals'):
                return
            
            # Process each signal
            for signal_data in result['signals']:
                signal = signal_data['signal']
                
                # Simulate trade execution
                trade = BacktestTrade(
                    entry_date=entry_date.strftime('%Y-%m-%d'),
                    exit_date=None,
                    symbol=symbol,
                    engine=signal.engine_type,
                    setup=signal.setup_type,
                    direction=signal.trade_type,
                    entry_price=signal.entry,
                    stop_loss=signal.stoploss,
                    target=signal.target_1,
                    exit_price=None,
                    exit_reason=None,
                    probability=signal.ai_probability,
                    position_size=signal_data.get('position_size', 100),
                    risk_pct=signal_data.get('risk_pct', 0.5),
                    win=None,
                    pnl_pct=None,
                    r_multiple=None
                )
                
                # Simulate exit
                self._simulate_exit(trade, data_full, entry_date, hold_days)
                
                # Add to trades list
                self.trades.append(trade)
        
        except Exception as e:
            # Skip trades with errors
            pass
    
    def _simulate_exit(self,
                      trade: BacktestTrade,
                      data: pd.DataFrame,
                      entry_date: datetime,
                      hold_days: int):
        """Simulate trade exit based on historical price action"""
        # Get data after entry
        future_data = data[data.index > entry_date].head(hold_days)
        
        if len(future_data) == 0:
            # No data available, mark as open
            return
        
        # Check each day for exit
        for date, row in future_data.iterrows():
            # Check stop loss hit
            if trade.direction == "LONG":
                if row['Low'] <= trade.stop_loss:
                    # Stopped out
                    trade.exit_date = date.strftime('%Y-%m-%d')
                    trade.exit_price = trade.stop_loss
                    trade.exit_reason = "Stop Loss"
                    trade.win = False
                    trade.pnl_pct = ((trade.stop_loss - trade.entry_price) / trade.entry_price) * 100
                    trade.r_multiple = -1.0
                    return
                
                # Check target hit
                if row['High'] >= trade.target:
                    # Target reached
                    trade.exit_date = date.strftime('%Y-%m-%d')
                    trade.exit_price = trade.target
                    trade.exit_reason = "Target"
                    trade.win = True
                    trade.pnl_pct = ((trade.target - trade.entry_price) / trade.entry_price) * 100
                    risk = trade.entry_price - trade.stop_loss
                    reward = trade.target - trade.entry_price
                    trade.r_multiple = reward / risk if risk > 0 else 0
                    return
            
            else:  # SHORT
                if row['High'] >= trade.stop_loss:
                    trade.exit_date = date.strftime('%Y-%m-%d')
                    trade.exit_price = trade.stop_loss
                    trade.exit_reason = "Stop Loss"
                    trade.win = False
                    trade.pnl_pct = ((trade.entry_price - trade.stop_loss) / trade.entry_price) * 100
                    trade.r_multiple = -1.0
                    return
                
                if row['Low'] <= trade.target:
                    trade.exit_date = date.strftime('%Y-%m-%d')
                    trade.exit_price = trade.target
                    trade.exit_reason = "Target"
                    trade.win = True
                    trade.pnl_pct = ((trade.entry_price - trade.target) / trade.entry_price) * 100
                    risk = trade.stop_loss - trade.entry_price
                    reward = trade.entry_price - trade.target
                    trade.r_multiple = reward / risk if risk > 0 else 0
                    return
        
        # No stop or target hit, exit at last close
        last_row = future_data.iloc[-1]
        trade.exit_date = future_data.index[-1].strftime('%Y-%m-%d')
        trade.exit_price = last_row['Close']
        trade.exit_reason = f"Time Exit ({hold_days}d)"
        
        if trade.direction == "LONG":
            trade.pnl_pct = ((trade.exit_price - trade.entry_price) / trade.entry_price) * 100
        else:
            trade.pnl_pct = ((trade.entry_price - trade.exit_price) / trade.entry_price) * 100
        
        trade.win = trade.pnl_pct > 0
        
        risk = abs(trade.entry_price - trade.stop_loss)
        reward = abs(trade.exit_price - trade.entry_price)
        trade.r_multiple = (reward / risk * (1 if trade.win else -1)) if risk > 0 else 0
    
    def _calculate_metrics(self) -> BacktestMetrics:
        """Calculate comprehensive performance metrics"""
        # Filter completed trades
        completed = [t for t in self.trades if t.exit_price is not None]
        
        if not completed:
            return BacktestMetrics(
                total_trades=0,
                winning_trades=0,
                losing_trades=0,
                win_rate=0,
                total_return_pct=0,
                avg_win_pct=0,
                avg_loss_pct=0,
                profit_factor=0,
                expectancy=0,
                max_drawdown_pct=0,
                sharpe_ratio=0,
                sortino_ratio=0,
                engine1_trades=0,
                engine1_win_rate=0,
                engine2_trades=0,
                engine2_win_rate=0,
                calibration_error=0
            )
        
        # Basic stats
        total_trades = len(completed)
        winning_trades = sum(1 for t in completed if t.win)
        losing_trades = total_trades - winning_trades
        win_rate = (winning_trades / total_trades) * 100 if total_trades > 0 else 0
        
        # Returns
        wins = [t.pnl_pct for t in completed if t.win]
        losses = [t.pnl_pct for t in completed if not t.win]
        
        avg_win_pct = np.mean(wins) if wins else 0
        avg_loss_pct = np.mean(losses) if losses else 0
        
        total_return_pct = sum(t.pnl_pct for t in completed)
        
        # Profit factor
        gross_profit = sum(wins) if wins else 0
        gross_loss = abs(sum(losses)) if losses else 1
        profit_factor = gross_profit / gross_loss if gross_loss > 0 else 0
        
        # Expectancy (per trade)
        expectancy = (win_rate/100 * avg_win_pct) + ((1-win_rate/100) * avg_loss_pct)
        
        # Drawdown
        equity = [self.starting_capital]
        for trade in completed:
            equity.append(equity[-1] * (1 + trade.pnl_pct/100))
        
        peak = equity[0]
        max_dd = 0
        for value in equity:
            if value > peak:
                peak = value
            dd = ((peak - value) / peak) * 100
            if dd > max_dd:
                max_dd = dd
        
        # Sharpe ratio (simplified, assuming risk-free rate = 0)
        returns = [t.pnl_pct for t in completed]
        if returns:
            sharpe = np.mean(returns) / np.std(returns) if np.std(returns) > 0 else 0
        else:
            sharpe = 0
        
        # Sortino ratio (downside deviation only)
        downside_returns = [r for r in returns if r < 0]
        if downside_returns:
            sortino = np.mean(returns) / np.std(downside_returns) if np.std(downside_returns) > 0 else 0
        else:
            sortino = sharpe
        
        # Engine breakdown
        engine1_trades = [t for t in completed if 'MICRO' in t.engine]
        engine2_trades = [t for t in completed if 'BIG' in t.engine or 'RUNNER' in t.engine]
        
        engine1_wins = sum(1 for t in engine1_trades if t.win)
        engine2_wins = sum(1 for t in engine2_trades if t.win)
        
        engine1_win_rate = (engine1_wins / len(engine1_trades) * 100) if engine1_trades else 0
        engine2_win_rate = (engine2_wins / len(engine2_trades) * 100) if engine2_trades else 0
        
        # Calibration error
        calibration_error = self._calculate_calibration_error(completed)
        
        # Predicted vs actual by probability bins
        pred_vs_actual = self._analyze_probability_bins(completed)
        
        return BacktestMetrics(
            total_trades=total_trades,
            winning_trades=winning_trades,
            losing_trades=losing_trades,
            win_rate=win_rate,
            total_return_pct=total_return_pct,
            avg_win_pct=avg_win_pct,
            avg_loss_pct=avg_loss_pct,
            profit_factor=profit_factor,
            expectancy=expectancy,
            max_drawdown_pct=max_dd,
            sharpe_ratio=sharpe,
            sortino_ratio=sortino,
            engine1_trades=len(engine1_trades),
            engine1_win_rate=engine1_win_rate,
            engine2_trades=len(engine2_trades),
            engine2_win_rate=engine2_win_rate,
            calibration_error=calibration_error,
            predicted_vs_actual=pred_vs_actual,
            trades=completed
        )
    
    def _calculate_calibration_error(self, trades: List[BacktestTrade]) -> float:
        """Calculate calibration error (predicted probability vs actual win rate)"""
        # Bin by probability ranges
        bins = [(60, 65), (65, 70), (70, 75), (75, 80), (80, 85), (85, 90), (90, 100)]
        
        errors = []
        for low, high in bins:
            bin_trades = [t for t in trades if low <= t.probability < high]
            if bin_trades:
                predicted = np.mean([t.probability for t in bin_trades])
                actual = (sum(1 for t in bin_trades if t.win) / len(bin_trades)) * 100
                error = abs(predicted - actual)
                errors.append(error)
        
        return np.mean(errors) if errors else 0
    
    def _analyze_probability_bins(self, trades: List[BacktestTrade]) -> Dict[str, float]:
        """Analyze predicted vs actual win rate by probability bins"""
        bins = {
            '60-70%': (60, 70),
            '70-80%': (70, 80),
            '80-90%': (80, 90),
            '90-100%': (90, 100)
        }
        
        result = {}
        for label, (low, high) in bins.items():
            bin_trades = [t for t in trades if low <= t.probability < high]
            if bin_trades:
                predicted = np.mean([t.probability for t in bin_trades])
                actual = (sum(1 for t in bin_trades if t.win) / len(bin_trades)) * 100
                result[label] = {
                    'predicted': predicted,
                    'actual': actual,
                    'error': abs(predicted - actual),
                    'count': len(bin_trades)
                }
        
        return result
    
    def _print_summary(self, metrics: BacktestMetrics):
        """Print backtest summary"""
        print(f"\n{'='*70}")
        print(f"BACKTEST RESULTS")
        print(f"{'='*70}\n")
        
        print(f"Total Trades: {metrics.total_trades}")
        print(f"Winning: {metrics.winning_trades} | Losing: {metrics.losing_trades}")
        print(f"Win Rate: {metrics.win_rate:.1f}%")
        print(f"")
        print(f"Total Return: {metrics.total_return_pct:.2f}%")
        print(f"Avg Win: {metrics.avg_win_pct:.2f}% | Avg Loss: {metrics.avg_loss_pct:.2f}%")
        print(f"Profit Factor: {metrics.profit_factor:.2f}")
        print(f"Expectancy: {metrics.expectancy:.2f}% per trade")
        print(f"")
        print(f"Max Drawdown: {metrics.max_drawdown_pct:.2f}%")
        print(f"Sharpe Ratio: {metrics.sharpe_ratio:.2f}")
        print(f"Sortino Ratio: {metrics.sortino_ratio:.2f}")
        print(f"")
        print(f"Engine 1: {metrics.engine1_trades} trades @ {metrics.engine1_win_rate:.1f}% WR")
        print(f"Engine 2: {metrics.engine2_trades} trades @ {metrics.engine2_win_rate:.1f}% WR")
        print(f"")
        print(f"Calibration Error: {metrics.calibration_error:.2f}%")
        
        if metrics.predicted_vs_actual:
            print(f"\nProbability Calibration:")
            for bin_label, data in metrics.predicted_vs_actual.items():
                print(f"  {bin_label}: Pred {data['predicted']:.1f}% → Actual {data['actual']:.1f}% "
                      f"(Error: {data['error']:.1f}%, N={data['count']})")
        
        print(f"\n{'='*70}")


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    print("Backtest Engine - v1.0")
    print("=" * 70)
    
    print("\nUsage:")
    print("  config = TwoEngineConfig(capital=10_00_000)")
    print("  backtest = BacktestEngine(config)")
    print("  ")
    print("  symbols = ['RELIANCE', 'TCS', 'INFY']")
    print("  sectors = {'RELIANCE': 'ENERGY', 'TCS': 'IT', 'INFY': 'IT'}")
    print("  ")
    print("  metrics = backtest.run_backtest(")
    print("      symbols, sectors,")
    print("      start_date='2024-01-01',")
    print("      end_date='2024-12-31',")
    print("      hold_days=10")
    print("  )")
