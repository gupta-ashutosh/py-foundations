import sys
import logging
from .cli import main

logger = logging.getLogger(__name__)

def setup_logging(level: str = "DEBUG") -> None:
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
        datefmt="%H:%M:%S",
        stream=sys.stderr,
    )

setup_logging()
sys.exit(main(sys.argv[1:]))