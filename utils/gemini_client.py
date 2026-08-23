"""
Wrapper around the Google Gemini API (free tier) for generating structured
test cases from a plain-English requirement or user story.

Uses the same function signature as the original Claude version
(generate_test_cases) so app.py doesn't need to change its call site.
"""

import json
import os
import re

import google.generativeai as genai

# Free-tier model. If this ever gets deprecated, check https://ai.google.dev
# for the current free-tier model name and update this constant.
MODEL_NAME = "gemini-3.6-flash"


def _configure():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Add it to your .env file "
            "or your Streamlit secrets. Get a free key at "
            "https://aistudio.google.com/apikey"
        )
    genai.configure(api_key=api_key)


def _build_prompt(requirement: str, test_types: list[str], num_cases: int) -> str:
    types_str = ", ".join(test_types)
    return f"""You are a senior QA engineer writing test cases for a software requirement.

Requirement / User Story:
\"\"\"
{requirement}
\"\"\"

Generate {num_cases} test cases covering these categories: {types_str}.

Return ONLY a JSON array (no markdown fences, no commentary) where each item has
exactly these fields:
- "id": short id like "TC_001"
- "title": short descriptive title
- "type": one of {test_types}
- "preconditions": string, can be empty
- "steps": array of strings, numbered steps to execute
- "expected_result": string
- "priority": one of "High", "Medium", "Low"

Return strictly valid JSON and nothing else."""


def _extract_json(raw_text: str) -> list[dict]:
    """
    Gemini is instructed to return raw JSON, but strip markdown fences
    defensively in case they slip in.
    """
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(json)?", "", cleaned).strip()
    cleaned = re.sub(r"```$", "", cleaned).strip()
    return json.loads(cleaned)


def generate_test_cases(
    requirement: str,
    test_types: list[str],
    num_cases: int = 8,
) -> list[dict]:
    """
    Calls Gemini and returns a list of test case dicts.
    Raises ValueError if the model response can't be parsed as JSON.
    """
    _configure()
    prompt = _build_prompt(requirement, test_types, num_cases)

    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)

    raw_text = response.text

    try:
        return _extract_json(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Could not parse Gemini's response as JSON.\n\nRaw response:\n{raw_text}"
        ) from exc
