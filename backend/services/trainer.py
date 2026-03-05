import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, f1_score
import joblib
import optuna
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import numpy as np

def train_model(filepath, model_name, optimize=False):
    df = pd.read_csv(filepath)
    
    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
    
    if model_name == "Random Forest Classifier":
        if optimize:
            def objective(trial):
                n_estimators = trial.suggest_int('n_estimators', 10, 200)
                max_depth = trial.suggest_int('max_depth', 2, 32)
                min_samples_split = trial.suggest_int('min_samples_split', 2, 20)
                min_samples_leaf = trial.suggest_int('min_samples_leaf', 1, 20)
                
                model = RandomForestClassifier(
                    n_estimators=n_estimators,
                    max_depth=max_depth,
                    min_samples_split=min_samples_split,
                    min_samples_leaf=min_samples_leaf,
                    random_state=42
                )
                model.fit(X_train, y_train)
                predictions = model.predict(X_test)
                return accuracy_score(y_test, predictions)
            
            study = optuna.create_study(direction='maximize')
            study.optimize(objective, n_trials=50)
            best_params = study.best_params
            model = RandomForestClassifier(**best_params, random_state=42)
        else:
            model = RandomForestClassifier()
    elif model_name == "Gradient Boosting Classifier":
        model = GradientBoostingClassifier()
    elif model_name == "Random Forest Regressor":
        model = RandomForestRegressor()
    elif model_name == "Similarity-based Meta Learner":
        # Implement a simple similarity-based meta learner using Prototypical Networks style
        # Assume classification task
        X_train_tensor = torch.tensor(X_train.values, dtype=torch.float32)
        y_train_tensor = torch.tensor(y_train.values, dtype=torch.long)
        X_test_tensor = torch.tensor(X_test.values, dtype=torch.float32)
        y_test_tensor = torch.tensor(y_test.values, dtype=torch.long)
        
        class EmbeddingNet(nn.Module):
            def __init__(self, input_dim, embedding_dim=64):
                super(EmbeddingNet, self).__init__()
                self.fc = nn.Sequential(
                    nn.Linear(input_dim, 128),
                    nn.ReLU(),
                    nn.Linear(128, embedding_dim)
                )
            
            def forward(self, x):
                return self.fc(x)
        
        input_dim = X_train.shape[1]
        embedding_net = EmbeddingNet(input_dim)
        
        # Simple training with cross-entropy on embeddings + classifier
        classifier = nn.Linear(64, len(torch.unique(y_train_tensor)))
        optimizer = optim.Adam(list(embedding_net.parameters()) + list(classifier.parameters()), lr=0.001)
        criterion = nn.CrossEntropyLoss()
        
        dataset = TensorDataset(X_train_tensor, y_train_tensor)
        dataloader = DataLoader(dataset, batch_size=32, shuffle=True)
        
        for epoch in range(10):
            for x_batch, y_batch in dataloader:
                embeddings = embedding_net(x_batch)
                logits = classifier(embeddings)
                loss = criterion(logits, y_batch)
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
        
        # Compute prototypes for similarity-based classification
        embedding_net.eval()
        with torch.no_grad():
            train_embeddings = embedding_net(X_train_tensor)
            classes = torch.unique(y_train_tensor)
            prototypes = {}
            for c in classes:
                mask = y_train_tensor == c
                prototypes[c.item()] = train_embeddings[mask].mean(dim=0)
            
            # Predict on test set using distance to prototypes
            test_embeddings = embedding_net(X_test_tensor)
            predictions = []
            for emb in test_embeddings:
                distances = {c: torch.dist(emb, proto) for c, proto in prototypes.items()}
                pred = min(distances, key=distances.get)
                predictions.append(pred)
            predictions = torch.tensor(predictions)
        
        accuracy = accuracy_score(y_test, predictions.numpy())
        f1 = f1_score(y_test, predictions.numpy(), average="weighted")
        
        # Save the model
        torch.save({
            'embedding_net': embedding_net.state_dict(),
            'classifier': classifier.state_dict(),
            'prototypes': {k: v.numpy() for k, v in prototypes.items()},
            'classes': classes.numpy()
        }, "backend/uploads/model.pkl")
        
        return accuracy, f1
    else:
        raise ValueError("Unsupported model name")
    
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    
    if "Classifier" in model_name:
        accuracy = accuracy_score(y_test, predictions)
        f1 = f1_score(y_test, predictions, average="weighted")
        
    else:
        accuracy = None
        f1 = None
        
    joblib.dump(model, "backend/uploads/model.pkl")
    
    return accuracy, f1