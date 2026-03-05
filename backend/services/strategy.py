def select_model(profile):
    rows = profile["rows"]
    task = profile["task_type"]
    
    if task == "classification":
        if rows < 50000:
            return "Random Forest Classifier"
        else:
            return "Gradient Boosting Classifier"
    elif task == "regression":
        # for regression always use random forest for now
        return "Random Forest Regressor"
    else:
        # fallback in case profile is unexpected
        raise ValueError(f"Unknown task type: {task}")