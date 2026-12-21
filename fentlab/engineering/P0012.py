"""Rate gap - repairs among records with at least 5 seconds to first token

Filter on at least 5 seconds to first token and measure repairs. Subtract the
signal percentage outside the group from that within the group. Floor each
percentage before subtracting. Empty groups yield None.

Rows contain repair flag, larger model flag, valid syntax flag, practice checks
passed, elapsed seconds, generation tokens, first token milliseconds and answer
characters. Only the schema is shared.

Output: int or None.

>>> solve([[1, 1, 1, 4, 8, 220, 5000, 600], [0, 0, 1, 4, 3, 90, 1000, 300]])
100
"""

REPAIRED = 1
SLOW_START_MS = 5000
PERCENT = 100


def solve(rows):
    cohort_signals = 0
    cohort_count = 0
    other_signals = 0
    other_count = 0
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
        is_signal = 0
        if repair_flag == REPAIRED:
            is_signal = 1
        if first_token_ms >= SLOW_START_MS:
            cohort_count += 1
            cohort_signals += is_signal
        else:
            other_count += 1
            other_signals += is_signal
    if cohort_count == 0 or other_count == 0:
        return None
    cohort_pct = cohort_signals * PERCENT // cohort_count
    other_pct = other_signals * PERCENT // other_count
    return cohort_pct - other_pct
