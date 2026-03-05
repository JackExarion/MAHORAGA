import optuna
from optuna.trial import Trial
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
import numpy as np
from sklearn.model_selection import cross_val_score
import pandas as pd

class HyperparameterOptimizer:
    def __init__(self, X, y, model_name: str, n_trials: int = 20):
        self.X = X
        self.y = y
        self.model_name = model_name
        self.n_trials = n_trials
        self.best_params = None
        self.best_model = None
        self.best_score = 0

    def objective_rf(self, trial: Trial):
        params = {
            'n_estimators': trial.suggest_int('n_estimators', 50, 300),
            'max_depth': trial.suggest_int('max_depth', 3, 20),
            'min_samples_split': trial.suggest_int('min_samples_split', 2, 10),
            'min_samples_leaf': trial.suggest_int('min_samples_leaf', 1, 5),
        }
        model = RandomForestClassifier(**params, random_state=42, n_jobs=-1)
        scores = cross_val_score(model, self.X, self.y, cv=5, scoring='f1_weighted')
        return scores.mean()

    def objective_gb(self, trial: Trial):
        params = {
            'n_estimators': trial.suggest_int('n_estimators', 50, 300),
            'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3, log=True),
            'max_depth': trial.suggest_int('max_depth', 2, 10),
            'min_samples_split': trial.suggest_int('min_samples_split', 2, 10),
        }
        model = GradientBoostingClassifier(**params, random_state=42)
        scores = cross_val_score(model, self.X, self.y, cv=5, scoring='f1_weighted')
        return scores.mean()

    def objective_svm(self, trial: Trial):
        params = {
            'C': trial.suggest_float('C', 0.1, 100, log=True),
            'kernel': trial.suggest_categorical('kernel', ['linear', 'rbf', 'poly']),
            'gamma': trial.suggest_float('gamma', 0.0001, 1, log=True),
        }
        model = SVC(**params, random_state=42)
        scores = cross_val_score(model, self.X, self.y, cv=5, scoring='f1_weighted')
        return scores.mean()

    def objective_mlp(self, trial: Trial):
        params = {
            'hidden_layer_sizes': (trial.suggest_int('layer1', 64, 256), 
                                   trial.suggest_int('layer2', 32, 128)),
            'learning_rate': trial.suggest_categorical('learning_rate', ['constant', 'adaptive']),
            'alpha': trial.suggest_float('alpha', 0.0001, 0.01, log=True),
        }
        model = MLPClassifier(**params, random_state=42, max_iter=500)
        scores = cross_val_score(model, self.X, self.y, cv=5, scoring='f1_weighted')
        return scores.mean()

    def optimize(self):
        objectives = {
            'RandomForest': self.objective_rf,
            'GradientBoosting': self.objective_gb,
            'SVM': self.objective_svm,
            'MLP': self.objective_mlp,
        }
        
        objective = objectives.get(self.model_name, self.objective_rf)
        
        study = optuna.create_study(direction='maximize')
        study.optimize(objective, n_trials=self.n_trials, show_progress_bar=True)
        
        self.best_params = study.best_params
        self.best_score = study.best_value
        
        return self.best_params, self.best_score

    def train_with_best_params(self):
        if self.model_name == 'RandomForest':
            self.best_model = RandomForestClassifier(**self.best_params, random_state=42, n_jobs=-1)
        elif self.model_name == 'GradientBoosting':
            self.best_model = GradientBoostingClassifier(**self.best_params, random_state=42)
        elif self.model_name == 'SVM':
            self.best_model = SVC(**self.best_params, random_state=42)
        elif self.model_name == 'MLP':
            self.best_model = MLPClassifier(**self.best_params, random_state=42, max_iter=500)
        
        self.best_model.fit(self.X, self.y)
        return self.best_model
