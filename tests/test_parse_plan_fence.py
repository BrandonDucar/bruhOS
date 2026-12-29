"""Regression tests for parse_plan() stripping uppercase ```JSON and whitespace-padded markdown fences."""

from bruhos.brain.base import parse_plan


def test_parse_plan_strips_uppercase_json_and_whitespace_padded_fences():
    samples = [
        '```JSON\n{"plan": [{"skill": "wave", "args": {}}]}\n```',
        '  ```json\n{"plan": [{"skill": "wave", "args": {}}]}\n```',
        '\n  ```JSON\n{"plan": [{"skill": "wave", "args": {}}]}\n```  \n',
    ]
    for s in samples:
        plan = parse_plan(s)
        assert len(plan) == 1 and plan[0].skill == "wave", f"failed on {s!r}: {plan!r}"


def test_parse_plan_handles_tagged_fences_preamble_and_unclosed_fence():
    plan_json = '{"plan": [{"skill": "wave", "args": {}}]}'
    samples = [
        # Language tags beyond plain "json": the old strip had no boundary
        # after the tag, so ```jsonl kept its trailing "l" and broke.
        f'```jsonl\n{plan_json}\n```',
        f'```jsonc\n{plan_json}\n```',
        # A preamble before the fence used to fail the parse outright.
        f'Here is the plan:\n```json\n{plan_json}\n```',
        # An unclosed fence (truncated stream) still parses.
        f'```json\n{plan_json}',
    ]
    for s in samples:
        plan = parse_plan(s)
        assert len(plan) == 1 and plan[0].skill == "wave", f"failed on {s!r}: {plan!r}"


def test_parse_plan_keeps_fence_like_lines_inside_string_values():
    import json as _json
    text = "a\n```\nb"
    plan_json = _json.dumps({"plan": [{"skill": "say", "args": {"text": text}}]})
    plan = parse_plan(f"```json\n{plan_json}\n```")
    assert len(plan) == 1 and plan[0].skill == "say"
    assert plan[0].args["text"] == text


if __name__ == "__main__":
    test_parse_plan_strips_uppercase_json_and_whitespace_padded_fences()
    print("B5_TEST_PASS")
