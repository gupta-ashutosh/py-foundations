import json
import logging

logger = logging.getLogger(__name__)
class ApplicationLoadError(Exception):
    """The file could not be turned into an application dict."""

def load_applications(path: str) -> list:
    """Raise ValueError for bad JSON or a non-list; let FileNotFoundError pass."""
    try:
        with open(path, "r") as f:
            data = json.load(f)
            if not isinstance(data, list):
                 raise ValueError("Invalid JSON")
            logger.info(f"Valid file loaded from {path}")
            return data
    except FileNotFoundError as ex:
        raise
    except OSError as err:
        raise
    except json.JSONDecodeError:
            raise
    except ValueError as err:
        raise
    raise NotImplementedError

