from fastapi import APIRouter, HTTPException
from backend.services.llm_service import generate_fix
from backend.services.git_service import create_pr
from backend.utils.repo_reader import read_file

router = APIRouter()

violations = []

@router.post("/report-csp")
async def report_csp(data: dict):

    report = data.get("csp-report", data)

    violations.append(report)

    return {"status": "stored"}


@router.get("/violations")
def get_violations():
    return violations


@router.get("/file")
def get_file(path: str):

    file_data = read_file(path)

    return file_data


@router.post("/generate-fix")
async def generate_fix_endpoint(data: dict):

    violation = violations[-1]

    source_file = data.get("file")
    provider = data.get("provider", "openai")

    fix = generate_fix(violation, source_file, provider)

    return {"fix": fix}

@router.post("/create-pr")
async def create_pr_endpoint(data: dict):

    file_path = data.get("file")
    code = data.get("code")

    if not file_path or not code:
        raise HTTPException(
            status_code=400,
            detail="Missing file or code"
        )

    branch = create_pr(file_path, code)

    return {"branch": branch}