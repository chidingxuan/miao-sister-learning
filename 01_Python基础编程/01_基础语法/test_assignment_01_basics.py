from assignment_01_basics import format_profile


def test_format_profile_keeps_name_and_age():
    assert format_profile("小🐱姐", 18, 92) == "小🐱姐今年18岁，成绩为92.0分。"


def test_format_profile_formats_decimal_score():
    assert format_profile("小明", 18, 87.36) == "小明今年18岁，成绩为87.4分。"
