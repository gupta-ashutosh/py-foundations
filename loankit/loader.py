import json
import logging

logger = logging.getLogger(__name__)

def load_applications(path: str) -> list:
    """Raise ValueError for bad JSON or a non-list; let FileNotFoundError pass."""
    
    with open(path, "r") as f:
        data = json.load(f)
        if not isinstance(data, list):
            raise ValueError(f"{path}: expected a list")
        logger.info(f"Valid file loaded from {path}")
        return data
    

    # except Exception as ex:
    #     raise ApplicationLoadError(ex)

