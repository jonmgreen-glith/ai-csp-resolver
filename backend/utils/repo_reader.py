from pathlib import Path

# get project root
BASE_DIR = Path(__file__).resolve().parents[2]

REPO_PATH = BASE_DIR / "frontend" / "src"


def read_file(relative_path):

    full_path = REPO_PATH / relative_path

    if not full_path.exists():
        raise FileNotFoundError(f"{relative_path} not found")

    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()

    return {
        "path": relative_path,
        "content": content
    }