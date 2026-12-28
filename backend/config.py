from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "promptshield.db"
SCHEMA_PATH = ROOT / "database" / "schema.sql"
FRONTEND = ROOT / "frontend"
MAX_CHARS = 5000
