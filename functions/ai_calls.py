from typing import Annotated

import ollama
from openai import OpenAI
from pydantic import BaseModel, ConfigDict, StringConstraints, ValidationError

NonEmptyText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class OutputSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    summary: NonEmptyText


def parse_response(content: str | None) -> OutputSchema:
    if not content or not content.strip():
        raise ValueError("model returned an empty response")

    try:
        return OutputSchema.model_validate_json(content)
    except ValidationError as exc:
        raise ValueError("model response failed schema validation") from exc


def call_ollama(
    model_name: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float,
) -> OutputSchema:
    model_name = model_name.strip()
    if not model_name:
        raise ValueError("model name cannot be empty")

    try:
        response = ollama.chat(
            model=model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            think=False,
            format="json",
            options={"temperature": temperature},
        )
    except ollama.ResponseError as exc:
        raise RuntimeError(f"ollama error ({model_name}): {exc.error}") from exc

    return parse_response(response.message.content)


def call_openai(
    provider_url: str,
    api_key: str,
    model_name: str,
    system_prompt: str,
    user_prompt: str,
    temperature: float,
) -> OutputSchema:
    client = OpenAI(
        api_key=api_key, base_url=provider_url, timeout=300.0, max_retries=0
    )
    response = client.chat.completions.create(
        model=model_name,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    if not response.choices:
        raise ValueError("model returned no choices")

    return parse_response(response.choices[0].message.content)
