
import os
import subprocess
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load Neon connection settings
load_dotenv(BASE_DIR / ".env.neon")

DATABASE_URL = os.getenv("DATABASE_URL")

# Backup file location
BACKUP_FILE = BASE_DIR / "backups" / "customer_automations.backup"

# PostgreSQL restore tool
PG_RESTORE = r"C:\Program Files\PostgreSQL\18\bin\pg_restore.exe"

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in .env.neon")

if not BACKUP_FILE.exists():
    raise FileNotFoundError("Database backup file not found")

print("Starting Neon database restoration...")

result = subprocess.run(
    [
        PG_RESTORE,
        "--no-owner",
        "--no-acl",
        "--exit-on-error",
        "--verbose",
        "--dbname",
        DATABASE_URL,
        str(BACKUP_FILE),
    ],
    text=True
)

if result.returncode == 0:
    print("\nDatabase restored successfully!")
else:
    raise RuntimeError(
        f"Database restoration failed. Exit code: {result.returncode}"
    )
