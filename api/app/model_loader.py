# api/app/model_loader.py

def load_model(path: str):
    """
    Dummy / placeholder model loader.
    Replace this later with real PyTorch / sklearn loading.
    """
    print(f"Loading model from {path}")
    return {"model_path": path}


def predict(model, data):
    """
    Dummy prediction function.
    """
    return {
        "input": data,
        "message": "Model pipeline working ✅"
    }
