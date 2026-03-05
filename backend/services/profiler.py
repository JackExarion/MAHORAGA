import pandas as pd   

def profile_dataset(filepath):
    df = pd.read_csv(filepath)
    
    rows, cols = df.shape
    missing_ratio = df.isnull().mean().mean() 
    
    target = df.columns[-1]
    
    if df[target].dtype == "object" or df[target].nunique() < 20:
        task_type = "classification"
    else:
        task_type = "regression"

    profile = {
        "rows": rows,
        "cols": cols,
        "missing_ratio":float (missing_ratio),
        "task_type": task_type
    }

    return profile