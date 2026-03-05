from backend.llm.factory import get_llm
from backend.utils.repo_reader import read_file


def generate_fix(violation, source_file, provider):

    llm = get_llm(provider)

    file_data = read_file(source_file)

    prompt = f"""
        You are a secure software engineer.

        A Content Security Policy (CSP) violation occurred in a React application.

        Your task:
        1. Identify the insecure pattern causing the CSP violation.
        2. Rewrite the file to remove the violation.
        3. Preserve functionality whenever possible.

        Violation details:
        {violation}

        Source file path:
        {file_data["path"]}

        Source code:
        {file_data["content"]}

        Return ONLY valid JSON in the following format:

        {{
        "file": "{file_data["path"]}",
        "explanation": "short explanation of what caused the violation and how it was fixed",
        "updated_code": "the FULL corrected source file"
        }}

        Important rules:
        - Do not include markdown
        - Do not include backticks
        - Return JSON only
        """

    response = llm.generate(prompt)

    return response