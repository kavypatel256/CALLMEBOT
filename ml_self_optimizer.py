"""
ML SELF-OPTIMIZER
Online learning system for continuous improvement

After every 50 trades:
- Train logistic regression + gradient boosting models
- Extract feature importance
- Dynamically update probability component weights
- Identify losing patterns
- Adjust position sizing for high-probability clusters

Author: AI Trading System
Version: 1.0
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import pickle
import os

try:
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import GradientBoostingClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import cross_val_score
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not installed. ML optimization disabled.")

from trade_database import TradeDatabase


@dataclass
class MLOptimizationResult:
    """Result of ML optimization"""
    models_trained: bool
    feature_importance: Dict[str, float]
    updated_weights: Dict[str, float]
    losing_patterns: List[Dict]
    recommended_adjustments: List[str]
    model_accuracy: float
    cross_val_score: float


class MLSelfOptimizer:
    """
    Machine learning self-optimization system
    
    Features:
    - Online learning after every 50 trades
    - Logistic regression for interpretability
    - Gradient boosting for accuracy
    - Ensemble voting between both
    - Dynamic weight adjustment
    - Pattern identification
    """
    
    def __init__(self, trade_database: TradeDatabase, retrain_every: int = 50):
        """
        Initialize ML optimizer
        
        Args:
            trade_database: TradeDatabase instance
            retrain_every: Retrain after N new trades
        """
        if not SKLEARN_AVAILABLE:
            raise ImportError("scikit-learn required for ML optimization. Install: pip install scikit-learn")
        
        self.db = trade_database
        self.retrain_every = retrain_every
        
        # Models
        self.logistic_model = None
        self.gb_model = None
        self.scaler = StandardScaler()
        
        # Feature names
        self.feature_names = [
            'market_score',
            'trend_score', 
            'momentum_score',
            'volume_score',
            'risk_score',
            'final_probability',
            'atr_multiple',
            'index_strength'
        ]
        
        # Current weights (default)
        self.current_weights = {
            'market': 0.25,
            'trend': 0.25,
            'momentum': 0.20,
            'volume': 0.20,
            'risk': 0.10
        }
        
        self.last_train_count = 0
    
    def should_retrain(self) -> bool:
        """
        Check if retraining is needed
        
        Returns:
            True if ≥50 new trades since last training
        """
        current_count = self.db.get_trade_count()
        new_trades = current_count - self.last_train_count
        
        return new_trades >= self.retrain_every
    
    def train_models(self, min_samples: int = 50) -> Optional[MLOptimizationResult]:
        """
        Train ML models on historical trades
        
        Args:
            min_samples: Minimum trades required for training
        
        Returns:
            MLOptimizationResult or None if insufficient data
        """
        # Get recent trades
        trades_df = self.db.get_trades_dataframe(count=200)
        
        # Filter only completed trades with outcomes
        completed = trades_df[trades_df['win'].notna()].copy()
        
        if len(completed) < min_samples:
            print(f"Insufficient data: {len(completed)} trades (need {min_samples})")
            return None
        
        print(f"\n{'='*70}")
        print(f"ML SELF-OPTIMIZATION - Training on {len(completed)} trades")
        print(f"{'='*70}\n")
        
        # Prepare features and target
        X, y = self._prepare_data(completed)
        
        if X is None or len(X) < min_samples:
            return None
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train Logistic Regression
        print("Training Logistic Regression...")
        self.logistic_model = LogisticRegression(
            max_iter=1000,
            random_state=42,
            class_weight='balanced'
        )
        self.logistic_model.fit(X_scaled, y)
        lr_score = self.logistic_model.score(X_scaled, y)
        print(f"  Logistic Regression Accuracy: {lr_score:.2%}")
        
        # Train Gradient Boosting
        print("\nTraining Gradient Boosting...")
        self.gb_model = GradientBoostingClassifier(
            n_estimators=100,
            max_depth=3,
            random_state=42,
            learning_rate=0.1
        )
        self.gb_model.fit(X_scaled, y)
        gb_score = self.gb_model.score(X_scaled, y)
        print(f"  Gradient Boosting Accuracy: {gb_score:.2%}")
        
        # Cross-validation score
        print("\nCross-Validation (5-fold)...")
        cv_scores = cross_val_score(self.gb_model, X_scaled, y, cv=min(5, len(X)//10))
        cv_mean = cv_scores.mean()
        print(f"  Mean CV Score: {cv_mean:.2%} (+/- {cv_scores.std():.2%})")
        
        # Extract feature importance
        feature_importance = self._extract_feature_importance()
        print("\nFeature Importance:")
        for feature, importance in sorted(feature_importance.items(), key=lambda x: x[1], reverse=True):
            print(f"  {feature}: {importance:.3f}")
        
        # Update weights based on importance
        updated_weights = self._update_probability_weights(feature_importance)
        print("\nUpdated Component Weights:")
        for component, weight in updated_weights.items():
            old_weight = self.current_weights.get(component, 0)
            change = weight - old_weight
            print(f"  {component}: {old_weight:.3f} → {weight:.3f} ({change:+.3f})")
        
        # Identify losing patterns
        losing_patterns = self._identify_losing_patterns(completed)
        print(f"\nIdentified {len(losing_patterns)} losing pattern(s)")
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            feature_importance, losing_patterns
        )
        
        # Update internal state
        self.current_weights = updated_weights
        self.last_train_count = self.db.get_trade_count()
        
        # Save models
        self._save_models()
        
        return MLOptimizationResult(
            models_trained=True,
            feature_importance=feature_importance,
            updated_weights=updated_weights,
            losing_patterns=losing_patterns,
            recommended_adjustments=recommendations,
            model_accuracy=gb_score,
            cross_val_score=cv_mean
        )
    
    def _prepare_data(self, trades_df: pd.DataFrame) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
        """Prepare feature matrix X and target y"""
        # Select features
        feature_cols = [col for col in self.feature_names if col in trades_df.columns]
        
        if not feature_cols:
            return None, None
        
        X = trades_df[feature_cols].fillna(0).values
        y = trades_df['win'].astype(int).values
        
        # Add categorical features (one-hot encoded)
        if 'engine_type' in trades_df.columns:
            engine_micro = (trades_df['engine_type'] == 'MICRO').astype(int).values.reshape(-1, 1)
            X = np.hstack([X, engine_micro])
        
        return X, y
    
    def _extract_feature_importance(self) -> Dict[str, float]:
        """Extract feature importance from both models"""
        importance = {}
        
        # From Gradient Boosting
        if self.gb_model:
            gb_importance = self.gb_model.feature_importances_
            for i, name in enumerate(self.feature_names):
                if i < len(gb_importance):
                    importance[name] = float(gb_importance[i])
        
        # Normalize to sum to 1.0
        total = sum(importance.values())
        if total > 0:
            importance = {k: v/total for k, v in importance.items()}
        
        return importance
    
    def _update_probability_weights(self, feature_importance: Dict[str, float]) -> Dict[str, float]:
        """
        Update probability component weights based on feature importance
        
        Uses exponential moving average: new = 0.7 * old + 0.3 * learned
        """
        # Map features to components
        component_importance = {
            'market': feature_importance.get('market_score', 0) + feature_importance.get('index_strength', 0),
            'trend': feature_importance.get('trend_score', 0),
            'momentum': feature_importance.get('momentum_score', 0),
            'volume': feature_importance.get('volume_score', 0),
            'risk': feature_importance.get('risk_score', 0)
        }
        
        # Normalize
        total = sum(component_importance.values())
        if total > 0:
            component_importance = {k: v/total for k, v in component_importance.items()}
        
        # Exponential moving average with current weights
        alpha = 0.3  # Learning rate
        new_weights = {}
        for component in self.current_weights.keys():
            old = self.current_weights[component]
            learned = component_importance.get(component, old)
            new_weights[component] = (1 - alpha) * old + alpha * learned
        
        # Ensure sum to 1.0
        total = sum(new_weights.values())
        new_weights = {k: v/total for k, v in new_weights.items()}
        
        return new_weights
    
    def _identify_losing_patterns(self, trades_df: pd.DataFrame) -> List[Dict]:
        """Identify patterns that lead to losses"""
        losing_trades = trades_df[trades_df['win'] == 0]
        
        if len(losing_trades) < 5:
            return []
        
        patterns = []
        
        # Pattern 1: Low volume + weak trend
        low_vol_weak_trend = losing_trades[
            (losing_trades['volume_score'] < 40) & 
            (losing_trades['trend_score'] < 50)
        ]
        if len(low_vol_weak_trend) >= 3:
            win_rate = 0  # All losses
            patterns.append({
                'pattern': 'Low Volume + Weak Trend',
                'count': len(low_vol_weak_trend),
                'win_rate': win_rate,
                'recommendation': 'Increase volume_score threshold or trend_score threshold'
            })
        
        # Pattern 2: Low momentum despite good trend
        low_mom_good_trend = losing_trades[
            (losing_trades['momentum_score'] < 40) & 
            (losing_trades['trend_score'] > 60)
        ]
        if len(low_mom_good_trend) >= 3:
            patterns.append({
                'pattern': 'Low Momentum despite Good Trend',
                'count': len(low_mom_good_trend),
                'win_rate': 0,
                'recommendation': 'Require minimum momentum score even with strong trend'
            })
        
        # Pattern 3: Engine 1 with low probability
        if 'engine_type' in losing_trades.columns:
            engine1_low_prob = losing_trades[
                (losing_trades['engine_type'] == 'MICRO') &
                (losing_trades['final_probability'] < 75)
            ]
            if len(engine1_low_prob) >= 3:
                patterns.append({
                    'pattern': 'Engine 1 with Probability < 75%',
                    'count': len(engine1_low_prob),
                    'win_rate': 0,
                    'recommendation': 'Consider raising Engine 1 threshold to 75%'
                })
        
        return patterns
    
    def _generate_recommendations(self,
                                 feature_importance: Dict[str, float],
                                 losing_patterns: List[Dict]) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        # Based on feature importance
        most_important = max(feature_importance.items(), key=lambda x: x[1])
        recommendations.append(
            f"Focus on {most_important[0]}: highest importance ({most_important[1]:.2%})"
        )
        
        # Based on losing patterns
        for pattern in losing_patterns:
            recommendations.append(pattern['recommendation'])
        
        # Based on overall performance
        stats = self.db.get_performance_stats()
        if stats['win_rate'] < 60:
            recommendations.append("Overall win rate < 60%: Consider tightening probability thresholds")
        
        return recommendations
    
    def suggest_position_sizing(self, features: Dict[str, float]) -> float:
        """
        Suggest position size based on ML model prediction
        
        Args:
            features: Dict with feature values
        
        Returns:
            Suggested risk % (0.25% - 0.75%)
        """
        if not self.gb_model:
            return 0.5  # Default
        
        # Prepare feature vector
        X = np.array([[
            features.get('market_score', 50),
            features.get('trend_score', 50),
            features.get('momentum_score', 50),
            features.get('volume_score', 50),
            features.get('risk_score', 50),
            features.get('final_probability', 50),
            features.get('atr_multiple', 1.0),
            features.get('index_strength', 50),
            1 if features.get('engine_type') == 'MICRO' else 0
        ]])
        
        # Scale
        X_scaled = self.scaler.transform(X)
        
        # Predict probability of win
        win_prob = self.gb_model.predict_proba(X_scaled)[0][1]
        
        # Scale position size based on predicted win probability
        # 50% win prob → 0.25% risk
        # 75% win prob → 0.5% risk
        # 90% win prob → 0.75% risk
        
        base_risk = 0.25
        max_risk = 0.75
        
        if win_prob < 0.5:
            return base_risk
        
        risk_pct = base_risk + (win_prob - 0.5) * (max_risk - base_risk) / 0.4
        
        return min(max_risk, max(base_risk, risk_pct))
    
    def _save_models(self):
        """Save trained models to disk"""
        model_dir = "ml_models"
        os.makedirs(model_dir, exist_ok=True)
        
        with open(f"{model_dir}/logistic_model.pkl", 'wb') as f:
            pickle.dump(self.logistic_model, f)
        
        with open(f"{model_dir}/gb_model.pkl", 'wb') as f:
            pickle.dump(self.gb_model, f)
        
        with open(f"{model_dir}/scaler.pkl", 'wb') as f:
            pickle.dump(self.scaler, f)
        
        with open(f"{model_dir}/weights.pkl", 'wb') as f:
            pickle.dump(self.current_weights, f)
        
        print(f"\n✅ Models saved to {model_dir}/")
    
    def load_models(self) -> bool:
        """Load trained models from disk"""
        model_dir = "ml_models"
        
        try:
            with open(f"{model_dir}/logistic_model.pkl", 'rb') as f:
                self.logistic_model = pickle.load(f)
            
            with open(f"{model_dir}/gb_model.pkl", 'rb') as f:
                self.gb_model = pickle.load(f)
            
            with open(f"{model_dir}/scaler.pkl", 'rb') as f:
                self.scaler = pickle.load(f)
            
            with open(f"{model_dir}/weights.pkl", 'rb') as f:
                self.current_weights = pickle.load(f)
            
            print(f"✅ Models loaded from {model_dir}/")
            return True
        
        except FileNotFoundError:
            print(f"No saved models found in {model_dir}/")
            return False


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    print("ML Self-Optimizer - v1.0")
    print("=" * 70)
    
    if not SKLEARN_AVAILABLE:
        print("\n❌ scikit-learn not installed")
        print("Install with: pip install scikit-learn")
    else:
        print("\n✅ scikit-learn available")
        print("\nUsage:")
        print("  db = TradeDatabase('trades.db')")
        print("  optimizer = MLSelfOptimizer(db)")
        print("  ")
        print("  if optimizer.should_retrain():")
        print("      result = optimizer.train_models()")
        print("      # Use result.updated_weights in probability scorer")
