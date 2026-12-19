"""Windows-friendly first launch. The secret remains local and is never printed."""
import getpass, os, runpy
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
if not Path(".env").exists() and not os.getenv("HINDSIGHT_API_KEY"):
    print("RecallOps — first launch. Press Enter to use sample-only preview.")
    key = getpass.getpass("Hindsight API key (hidden): ").strip()
    if key:
        os.environ["HINDSIGHT_API_KEY"]=key
        bank=input("Hindsight memory bank ID: ").strip()
        os.environ["HINDSIGHT_BANK_ID"]=bank or "recallops-demo"
runpy.run_path("app.py",run_name="__main__")
