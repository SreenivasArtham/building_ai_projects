from pathlib import Path
from dotenv import load_dotenv
import os

_demo_dir = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=_demo_dir / ".env")
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")