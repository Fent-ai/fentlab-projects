"""Rate gap - at least 200 tokens among records with larger model runs

Filter on larger model runs and measure at least 200 tokens.
Subtract the signal percentage outside the group from that within the group. Floor each percentage before subtracting. Empty groups yield None.

Rows contain repair flag, larger model flag, valid syntax flag, practice checks passed, elapsed seconds, generation tokens, first token milliseconds and answer characters. Only the schema is shared.
"""


def solve(rows):
    cohort_signals = 0
    cohort_count = 0
    other_signals = 0
    other_count = 0
    for row in rows:
        repair_flag, larger_model_flag, valid_syntax_flag, passed_practice_cases, seconds_elapsed, generation_tokens, first_token_ms, answer_characters = row
        is_signal = 0
        if generation_tokens >= 200:
            is_signal = 1
        if larger_model_flag == 1:
            cohort_count += 1
            cohort_signals += is_signal
        else:
            other_count += 1
            other_signals += is_signal
    if cohort_count == 0 or other_count == 0:
        return None
    cohort_pct = cohort_signals * 100 // cohort_count
    other_pct = other_signals * 100 // other_count
    return cohort_pct - other_pct
