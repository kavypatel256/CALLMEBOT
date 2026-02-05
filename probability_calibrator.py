"""
PROBABILITY CALIBRATOR
Ensures predicted probabilities match actual win rates

Methods:
- Platt Scaling (logistic calibration)
- Isotonic Regression (non-parametric calibration)

Example:
- If AI predicts 70% → Actual should win ~70% of the time
- If AI predicts 80% → Actual should win ~80% of the time

Author: AI Trading System
Version: 1.0
"""

import pandas as pd
import numpy as np
from typing import Optional, Tuple, List
from dataclasses import dataclass
import pickle
import os

try:
    from sklearn.calibration import CalibratedClassifierCV, calibration_curve
    from sklearn.isotonic import IsotonicRegression
    from sklearn.linear_model import LogisticRegression
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not installed. Probability calibration disabled.")

from trade_database import TradeDatabase


@dataclass
class CalibrationMetrics:
    """Calibration performance metrics"""
    method: str  # 'platt' or 'isotonic'
    brier_score: float  # Lower is better
    log_loss: float  # Lower is better
    calibration_error: float  # Mean absolute error
    samples_used: int
    calibrated: bool


class ProbabilityCalibrator:
    """
    Probability calibration system
    
    Ensures that:
    - Predicted 70% probability → ~70% actual win rate
    - Predicted 80% probability → ~80% actual win rate
    
    Uses both Platt scaling and Isotonic regression
    """
    
    def __init__(self, trade_database: TradeDatabase):
        """
        Initialize calibrator
        
        Args:
            trade_database: TradeDatabase instance
        """
        if not SKLEARN_AVAILABLE:
            raise ImportError("scikit-learn required for calibration. Install: pip install scikit-learn")
        
        self.db = trade_database
        
        # Calibration models
        self.platt_model = None  # Logistic regression
        self.isotonic_model = None  # Isotonic regression
        
        # Calibration method ('platt', 'isotonic', or 'ensemble')
        self.method = 'isotonic'  # Default
        
        self.is_calibrated = False
    
    def fit(self, min_samples: int = 50) -> Optional[CalibrationMetrics]:
        """
        Fit calibration models on historical trades
        
        Args:
            min_samples: Minimum trades required
        
        Returns:
            CalibrationMetrics or None
        """
        # Get historical trades
        trades_df = self.db.get_trades_dataframe(count=500)
        completed = trades_df[trades_df['win'].notna()].copy()
        
        if len(completed) < min_samples:
            print(f"Insufficient data: {len(completed)} trades (need {min_samples})")
            return None
        
        print(f"\n{'='*70}")
        print(f"PROBABILITY CALIBRATION - Fitting on {len(completed)} trades")
        print(f"{'='*70}\n")
        
        # Extract predicted probabilities and actual outcomes
        y_pred = completed['final_probability'].values / 100.0  # Convert to 0-1
        y_true = completed['win'].astype(int).values
        
        # Fit Platt scaling (logistic regression)
        print("Fitting Platt Scaling...")
        self.platt_model = LogisticRegression()
        self.platt_model.fit(y_pred.reshape(-1, 1), y_true)
        
        platt_calibrated = self.platt_model.predict_proba(y_pred.reshape(-1, 1))[:, 1]
        platt_brier = self._brier_score(y_true, platt_calibrated)
        platt_log_loss = self._log_loss(y_true, platt_calibrated)
        print(f"  Brier Score: {platt_brier:.4f}")
        print(f"  Log Loss: {platt_log_loss:.4f}")
        
        # Fit Isotonic regression
        print("\nFitting Isotonic Regression...")
        self.isotonic_model = IsotonicRegression(out_of_bounds='clip')
        self.isotonic_model.fit(y_pred, y_true)
        
        isotonic_calibrated = self.isotonic_model.predict(y_pred)
        isotonic_brier = self._brier_score(y_true, isotonic_calibrated)
        isotonic_log_loss = self._log_loss(y_true, isotonic_calibrated)
        print(f"  Brier Score: {isotonic_brier:.4f}")
        print(f"  Log Loss: {isotonic_log_loss:.4f}")
        
        # Choose best method
        if platt_brier < isotonic_brier:
            self.method = 'platt'
            best_brier = platt_brier
            best_log_loss = platt_log_loss
            print(f"\n✅ Selected: Platt Scaling (better Brier score)")
        else:
            self.method = 'isotonic'
            best_brier = isotonic_brier
            best_log_loss = isotonic_log_loss
            print(f"\n✅ Selected: Isotonic Regression (better Brier score)")
        
        # Calculate calibration error
        if self.method == 'platt':
            calibrated_probs = platt_calibrated
        else:
            calibrated_probs = isotonic_calibrated
        
        cal_error = self._calibration_error(y_true, calibrated_probs)
        print(f"\nCalibration Error: {cal_error:.4f}")
        
        # Analyze calibration curve
        self._plot_calibration_curve(y_true, y_pred, calibrated_probs)
        
        self.is_calibrated = True
        
        # Save models
        self._save_models()
        
        return CalibrationMetrics(
            method=self.method,
            brier_score=best_brier,
            log_loss=best_log_loss,
            calibration_error=cal_error,
            samples_used=len(completed),
            calibrated=True
        )
    
    def calibrate(self, raw_probability: float) -> float:
        """
        Calibrate a raw AI probability
        
        Args:
            raw_probability: Uncalibrated probability (0-100)
        
        Returns:
            Calibrated probability (0-100)
        """
        if not self.is_calibrated:
            # Not calibrated yet, return raw
            return raw_probability
        
        # Convert to 0-1 scale
        prob_01 = raw_probability / 100.0
        
        # Clip to valid range
        prob_01 = np.clip(prob_01, 0.01, 0.99)
        
        # Apply calibration
        if self.method == 'platt' and self.platt_model:
            calibrated_01 = self.platt_model.predict_proba([[prob_01]])[0, 1]
        elif self.method == 'isotonic' and self.isotonic_model:
            calibrated_01 = self.isotonic_model.predict([prob_01])[0]
        else:
            calibrated_01 = prob_01  # Fallback
        
        # Convert back to 0-100 scale
        calibrated_100 = calibrated_01 * 100.0
        
        # Ensure reasonable bounds
        calibrated_100 = np.clip(calibrated_100, 50.0, 95.0)
        
        return float(calibrated_100)
    
    def calibrate_batch(self, raw_probabilities: List[float]) -> List[float]:
        """
        Calibrate multiple probabilities at once
        
        Args:
            raw_probabilities: List of uncalibrated probabilities (0-100)
        
        Returns:
            List of calibrated probabilities (0-100)
        """
        return [self.calibrate(p) for p in raw_probabilities]
    
    def _brier_score(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate Brier score (mean squared error for probabilities)
        
        Lower is better. Perfect score = 0.
        """
        return np.mean((y_true - y_pred) ** 2)
    
    def _log_loss(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate log loss (cross-entropy)
        
        Lower is better.
        """
        # Clip to avoid log(0)
        y_pred = np.clip(y_pred, 1e-15, 1 - 1e-15)
        
        return -np.mean(
            y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred)
        )
    
    def _calibration_error(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate expected calibration error (ECE)
        
        Bins predictions and compares average predictions to actual outcomes
        """
        # Create 10 bins
        n_bins = 10
        bins = np.linspace(0, 1, n_bins + 1)
        
        bin_errors = []
        
        for i in range(n_bins):
            bin_lower = bins[i]
            bin_upper = bins[i + 1]
            
            # Find predictions in this bin
            in_bin = (y_pred >= bin_lower) & (y_pred < bin_upper)
            
            if np.sum(in_bin) > 0:
                avg_predicted = np.mean(y_pred[in_bin])
                avg_actual = np.mean(y_true[in_bin])
                bin_error = abs(avg_predicted - avg_actual)
                bin_errors.append(bin_error)
        
        return np.mean(bin_errors) if bin_errors else 0.0
    
    def _plot_calibration_curve(self,
                                y_true: np.ndarray,
                                y_pred_raw: np.ndarray,
                                y_pred_calibrated: np.ndarray):
        """Display calibration curve statistics"""
        print("\n" + "="*70)
        print("CALIBRATION CURVE ANALYSIS")
        print("="*70)
        
        # Calculate calibration curves
        try:
            raw_prob_true, raw_prob_pred = calibration_curve(
                y_true, y_pred_raw, n_bins=10, strategy='uniform'
            )
            cal_prob_true, cal_prob_pred = calibration_curve(
                y_true, y_pred_calibrated, n_bins=10, strategy='uniform'
            )
            
            print("\nRAW Probabilities:")
            print("  Predicted | Actual")
            print("  ----------|--------")
            for pred, true in zip(raw_prob_pred, raw_prob_true):
                print(f"    {pred:.2f}    |  {true:.2f}")
            
            print("\nCALIBRATED Probabilities:")
            print("  Predicted | Actual")
            print("  ----------|--------")
            for pred, true in zip(cal_prob_pred, cal_prob_true):
                print(f"    {pred:.2f}    |  {true:.2f}")
            
            # Calculate improvement
            raw_error = np.mean(np.abs(raw_prob_pred - raw_prob_true))
            cal_error = np.mean(np.abs(cal_prob_pred - cal_prob_true))
            improvement = ((raw_error - cal_error) / raw_error) * 100 if raw_error > 0 else 0
            
            print(f"\nCalibration Error Reduction: {improvement:.1f}%")
            
        except Exception as e:
            print(f"Could not generate calibration curve: {e}")
    
    def get_calibration_report(self) -> str:
        """Generate calibration report"""
        if not self.is_calibrated:
            return "❌ Not calibrated yet. Call fit() first."
        
        report = f"\n{'='*70}\n"
        report += f"PROBABILITY CALIBRATION REPORT\n"
        report += f"{'='*70}\n\n"
        report += f"Method: {self.method.upper()}\n"
        report += f"Status: {'✅ Calibrated' if self.is_calibrated else '❌ Not Calibrated'}\n"
        
        # Example calibrations
        report += f"\nExample Calibrations:\n"
        for raw in [60, 65, 70, 75, 80, 85, 90]:
            calibrated = self.calibrate(raw)
            change = calibrated - raw
            report += f"  {raw}% → {calibrated:.1f}% ({change:+.1f}%)\n"
        
        return report
    
    def _save_models(self):
        """Save calibration models to disk"""
        model_dir = "calibration_models"
        os.makedirs(model_dir, exist_ok=True)
        
        with open(f"{model_dir}/platt_model.pkl", 'wb') as f:
            pickle.dump(self.platt_model, f)
        
        with open(f"{model_dir}/isotonic_model.pkl", 'wb') as f:
            pickle.dump(self.isotonic_model, f)
        
        with open(f"{model_dir}/method.txt", 'w') as f:
            f.write(self.method)
        
        print(f"\n✅ Calibration models saved to {model_dir}/")
    
    def load_models(self) -> bool:
        """Load calibration models from disk"""
        model_dir = "calibration_models"
        
        try:
            with open(f"{model_dir}/platt_model.pkl", 'rb') as f:
                self.platt_model = pickle.load(f)
            
            with open(f"{model_dir}/isotonic_model.pkl", 'rb') as f:
                self.isotonic_model = pickle.load(f)
            
            with open(f"{model_dir}/method.txt", 'r') as f:
                self.method = f.read().strip()
            
            self.is_calibrated = True
            print(f"✅ Calibration models loaded from {model_dir}/")
            return True
        
        except FileNotFoundError:
            print(f"No saved calibration models found in {model_dir}/")
            return False


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    print("Probability Calibrator - v1.0")
    print("=" * 70)
    
    if not SKLEARN_AVAILABLE:
        print("\n❌ scikit-learn not installed")
        print("Install with: pip install scikit-learn")
    else:
        print("\n✅ scikit-learn available")
        print("\nUsage:")
        print("  db = TradeDatabase('trades.db')")
        print("  calibrator = ProbabilityCalibrator(db)")
        print("  ")
        print("  # Fit on historical trades")
        print("  metrics = calibrator.fit(min_samples=50)")
        print("  ")
        print("  # Calibrate new probability")
        print("  calibrated = calibrator.calibrate(72.5)")
