"""Count - repairs among records with at least 200 tokens

Filter on at least 200 tokens and measure repairs. Count rows matching both the
group and the signal.

Rows contain repair flag, larger model flag, valid syntax flag, practice checks
passed, elapsed seconds, generation tokens, first token milliseconds and answer
characters. Only the schema is shared.

Output: int.

>>> solve([[1, 1, 1, 4, 8, 220, 5000, 600], [0, 0, 1, 4, 3, 90, 1000, 300]])
1
"""

REPAIRED = 1
LONG_GENERATION_TOKENS = 200


def solve(rows):
    count = 0
    for row in rows:
        (
            repair_flag,
            larger_model_flag,
            valid_syntax_flag,
            passed_practice_cases,
            seconds_elapsed,
            generation_tokens,
            first_token_ms,
            answer_characters,
        ) = row
        if repair_flag == REPAIRED and generation_tokens >= LONG_GENERATION_TOKENS:
            count += 1
    return count
