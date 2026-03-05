import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Tuple
import pandas as pd

class SimilarityBasedMetaLearning:
    """
    Implements task-agnostic meta-learning using similarity-based approach.
    Leverages similar past tasks to improve model selection and hyperparameter initialization.
    """
    
    def __init__(self, task_repository: List[Dict] = None):
        self.task_repository = task_repository or []
        self.task_embeddings = None
        self.task_metadata = []
    
    def extract_dataset_features(self, X: pd.DataFrame, y: pd.Series) -> np.ndarray:
        """Extract statistical features from dataset"""
        features = []
        
        # Statistical features
        features.append(X.shape[0])  # number of samples
        features.append(X.shape[1])  # number of features
        features.append(X.dtypes.value_counts().get('object', 0) / X.shape[1])  # categorical ratio
        features.append(y.nunique())  # number of classes
        features.append(y.value_counts().std())  # class imbalance
        
        # Correlation-based features
        numeric_cols = X.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            correlations = X[numeric_cols].corr().values.flatten()
            features.append(np.mean(np.abs(correlations)))  # mean abs correlation
            features.append(np.std(correlations))  # std of correlations
        else:
            features.extend([0, 0])
        
        # Missing data ratio
        features.append(X.isnull().sum().sum() / (X.shape[0] * X.shape[1]))
        
        return np.array(features)
    
    def register_task(self, task_id: str, X: pd.DataFrame, y: pd.Series, 
                      model_name: str, performance_metrics: Dict):
        """Register a completed task in the repository"""
        features = self.extract_dataset_features(X, y)
        
        self.task_repository.append({
            'task_id': task_id,
            'features': features,
            'model_name': model_name,
            'metrics': performance_metrics,
            'dataset_size': X.shape[0],
            'num_features': X.shape[1],
        })
    
    def build_embeddings(self):
        """Build similarity embeddings from task repository"""
        if not self.task_repository:
            return
        
        self.task_embeddings = np.array([t['features'] for t in self.task_repository])
        self.task_metadata = self.task_repository
    
    def find_similar_tasks(self, X: pd.DataFrame, y: pd.Series, k: int = 5) -> List[Dict]:
        """Find k most similar tasks from repository"""
        if self.task_embeddings is None or len(self.task_repository) == 0:
            return []
        
        query_features = self.extract_dataset_features(X, y).reshape(1, -1)
        
        # Normalize features for similarity computation
        embeddings_normalized = self.task_embeddings / (np.linalg.norm(self.task_embeddings, axis=1, keepdims=True) + 1e-8)
        query_normalized = query_features / (np.linalg.norm(query_features) + 1e-8)
        
        similarities = cosine_similarity(query_normalized, embeddings_normalized).flatten()
        
        # Get top k similar tasks
        top_indices = np.argsort(similarities)[::-1][:min(k, len(self.task_repository))]
        
        similar_tasks = []
        for idx in top_indices:
            task = self.task_repository[idx].copy()
            task['similarity_score'] = float(similarities[idx])
            similar_tasks.append(task)
        
        return similar_tasks
    
    def suggest_model_and_params(self, X: pd.DataFrame, y: pd.Series) -> Tuple[str, Dict]:
        """Suggest best model and hyperparameters based on similar tasks"""
        similar_tasks = self.find_similar_tasks(X, y, k=5)
        
        if not similar_tasks:
            return 'RandomForest', {}
        
        # Aggregate recommendations from similar tasks (weighted by similarity)
        model_scores = {}
        for task in similar_tasks:
            model = task['model_name']
            score = task['metrics'].get('f1_score', 0)
            similarity = task['similarity_score']
            
            if model not in model_scores:
                model_scores[model] = []
            model_scores[model].append(score * similarity)
        
        # Get best model
        best_model = max(model_scores, key=lambda m: np.mean(model_scores[m]))
        
        # Average hyperparameters from similar tasks using best model
        best_tasks = [t for t in similar_tasks if t['model_name'] == best_model]
        
        return best_model, {}
    
    def transfer_hyperparameters(self, source_model_name: str, target_dataset: pd.DataFrame) -> Dict:
        """Transfer and adapt hyperparameters from similar tasks"""
        # Find best performing model of that type
        matching_tasks = [t for t in self.task_repository if t['model_name'] == source_model_name]
        
        if not matching_tasks:
            return {}
        
        # Weight by performance
        best_task = max(matching_tasks, key=lambda t: t['metrics'].get('f1_score', 0))
        
        # Scale hyperparameters based on dataset size
        dataset_ratio = target_dataset.shape[0] / max(best_task['dataset_size'], 1)
        
        adapted_params = {}
        # Can implement specific adaptation logic here
        
        return adapted_params
