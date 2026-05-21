from difficulty import DIFFICULTIES, get_difficulty


def test_difficulty_modes_are_ordered_by_challenge():
    assert set(DIFFICULTIES) == set(["easy", "medium", "hard"])

    easy = get_difficulty("easy")
    medium = get_difficulty("medium")
    hard = get_difficulty("hard")

    assert easy.time_limit_ms > medium.time_limit_ms > hard.time_limit_ms
    assert easy.arrow_count > medium.arrow_count > hard.arrow_count
    assert easy.enemy_speed < medium.enemy_speed < hard.enemy_speed


def test_unknown_difficulty_defaults_to_medium():
    assert get_difficulty("invalid") == get_difficulty("medium")
