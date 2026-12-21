"""Rate - at least 5 seconds to first token among records with at least 500 answer
characters

Filter on at least 500 answer characters and measure at least 5 seconds to first
token. Within the group, floor the percentage matching the signal. Returns None if
the group is empty.

Rows contain repair flag, larger model flag, valid syntax flag, practice checks
passed, elapsed seconds, generation tokens, first token milliseconds and answer
characters. Only the schema is shared.

Output: int or None.

>>> solve([[1, 1, 1, 4, 8, 220, 5000, 600], [0, 0, 1, 4, 3, 90, 1000, 300]])
100
"""

LONG_ANSWER_CHARS = 500
SLOW_START_MS = 5000
PERCENT = 100


def solve(rows):
    cohort_count = 0
    signal_matches = 0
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
        if answer_characters >= LONG_ANSWER_CHARS:
            cohort_count += 1
            if first_token_ms >= SLOW_START_MS:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return PERCENT * signal_matches // cohort_count
