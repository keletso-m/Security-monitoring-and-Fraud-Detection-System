import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


@pytest.fixture(scope="session", autouse=True)
def _init_db():
    Path("db").mkdir(parents=True, exist_ok=True)
    from scripts.init_db import init
    init()
