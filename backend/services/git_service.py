from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_SRC = BASE_DIR / "frontend" / "src"


def create_pr(file_path, code):

    full_path = FRONTEND_SRC / file_path

    if not full_path.parent.exists():
        full_path.parent.mkdir(parents=True, exist_ok=True)

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(code)

    return "mock-branch"