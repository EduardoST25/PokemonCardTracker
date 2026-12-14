import os
from pathlib import Path

DATA_DIR = Path(os.environ["APPDATA"]) / "PokemonCardTracker"
DATA_DIR.mkdir(parents=True, exist_ok=True)