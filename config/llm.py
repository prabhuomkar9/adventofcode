import os

from dotenv import load_dotenv
from groq import BadRequestError, Groq
from pydantic import BaseModel, ConfigDict, Field

__all__ = ["LLM"]


class _TestInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    test_input_code_id: str | None = Field(
        description="ID of the code candidate containing the test input."
    )


# Groq strict mode expects nullable fields as a type union, not Pydantic's
# generated `anyOf` form.
_TEST_INPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "test_input_code_id": {
            "type": ["string", "null"],
            "description": "ID of the code candidate containing the test input.",
        },
    },
    "required": ["test_input_code_id"],
    "additionalProperties": False,
}


def _is_json_validation_error(error: BadRequestError) -> bool:
    body = error.body
    if not isinstance(body, dict):
        return False
    error_body = body.get("error")
    return (
        isinstance(error_body, dict)
        and error_body.get("code") == "json_validate_failed"
    )


class LLM:
    """Groq-backed extractor for the test case on a puzzle page."""

    def __init__(self, model: str | None = None) -> None:
        load_dotenv()

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError("Please set GROQ_API_KEY in .env file")

        self.model = model or os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
        self.client = Groq(api_key=api_key)

    def get_test_input(self, text: str, code_blocks: dict[str, str]) -> str:
        """Return the test input value."""
        prompt = self.__build_prompt(text, code_blocks)

        for attempt in range(2):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    response_format={
                        "type": "json_schema",
                        "json_schema": {
                            "name": "test_input",
                            "strict": True,
                            "schema": _TEST_INPUT_SCHEMA,
                        },
                    },
                    temperature=0,
                    # Groq defaults to 1024 output tokens, which reasoning can
                    # exhaust before the JSON body is emitted.
                    max_completion_tokens=8192,
                )
                break
            except BadRequestError as error:
                if attempt == 1 or not _is_json_validation_error(error):
                    raise

        result = _TestInput.model_validate_json(
            response.choices[0].message.content or ""
        )

        test_input_id = result.test_input_code_id

        if test_input_id is None:
            raise ValueError("LLM did not return a test input code ID")

        try:
            return code_blocks[test_input_id]
        except KeyError as e:
            raise ValueError(
                f"LLM returned unknown code block ID: {e.args[0]!r}"
            ) from e

    @staticmethod
    def __build_prompt(text: str, code_blocks: dict[str, str]) -> str:
        blocks = "\n\n".join(
            f"[[{block_id}]]:\n{content}" for block_id, content in code_blocks.items()
        )

        return f"""You are extracting the test input from an Advent of Code puzzle.

Advent of Code is a yearly programming challenge. Each day's page contains a
story, rules, and one or more test cases. The test input is a small code block
or inline code span used to demonstrate the example. This page does not contain
the real puzzle input. Do not try to find, reconstruct, or infer the real input;
it is not part of this extraction task.

The example's final answer is stated in the prose and can be used to identify
the correct test input. It may be several paragraphs after the input block.

The puzzle text below uses placeholders like [[CODE_1]] where code elements
appear. The exact contents of those code elements are listed afterward.

Your task:
- Identify the code ID containing the primary test input.
- Use the example's final answer as an anchor: choose the input that produced
  that final answer.
- Do not choose an example just because it is explained in the most detail. A
  detailed walkthrough may only be an intermediate explanation.
- If there are multiple examples, prefer the complete test input whose result is
  the final answer stated in the prose.
- Ignore diagrams, definitions, syntax explanations, intermediate sequences, and
  the story text.
- Return only the ID from the list below. Do not rewrite or retype code.
- Return null only if none of the candidates contain the test input.

Puzzle text:
{text}

Code candidates:
{blocks}
"""
