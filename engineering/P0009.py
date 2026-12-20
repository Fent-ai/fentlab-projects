"""Rate - at least 200 tokens among records with at least 5 seconds to first token

Filter on at least 5 seconds to first token and measure at least 200 tokens.
Within the group, floor the percentage matching the signal. Returns None if the group is empty.

Rows contain repair flag, larger model flag, valid syntax flag, practice checks passed, elapsed seconds, generation tokens, first token milliseconds and answer characters. Only the schema is shared.
"""


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        repair_flag, larger_model_flag, valid_syntax_flag, passed_practice_cases, seconds_elapsed, generation_tokens, first_token_ms, answer_characters = row
        if first_token_ms >= 5000:
            cohort_count += 1
            if generation_tokens >= 200:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return 100 * signal_matches // cohort_count
