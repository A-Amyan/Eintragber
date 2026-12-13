"""Start the wheel-only local worksheet."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'eintragbar-db/wheel-catalog-site'))
from sample_workshop import main
if __name__=='__main__':main()
