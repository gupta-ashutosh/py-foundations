"""Rules for one loan application."""
import json

ALLOWED_TENURES = {12, 24, 36, 48, 60}
Error = tuple[str, str]  # (field, message)


class ApplicationLoadError(Exception):
    """The file could not be turned into an application dict."""


def load_application(path: str) -> dict:
    """Read one JSON file.

    Raise ApplicationLoadError if the file is missing, is not valid JSON,
    or its top level is not an object.
    """
    raise NotImplementedError


def validate_application(app: dict) -> list[Error]:
    """Return every problem found. An empty list means valid. Never mutate app."""
    raise NotImplementedError