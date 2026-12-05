"""The room that characters take, and the ones that the bundled font draws."""

import pytest

from pyclishot.glyphs import columns, font_characters, pieces, width

ACUTE, SELECTOR = "\N{COMBINING ACUTE ACCENT}", "\N{VARIATION SELECTOR-16}"
ZHONG, FACE, DOTS = "\N{CJK UNIFIED IDEOGRAPH-4E2D}", "\N{GRINNING FACE}", "\N{BRAILLE PATTERN DOTS-124}"
MATH_A = "\N{MATHEMATICAL MONOSPACE CAPITAL A}"  # in the regular font only


@pytest.mark.parametrize(
    ("char", "size"),
    [
        ("a", 1),
        ("\N{LATIN SMALL LETTER E WITH ACUTE}", 1),
        ("\N{BOX DRAWINGS HEAVY HORIZONTAL}", 1),
        (DOTS, 1),
        (ACUTE, 0),
        (SELECTOR, 0),
        ("\N{ZERO WIDTH JOINER}", 0),
        (ZHONG, 2),
        ("\N{HIRAGANA LETTER A}", 2),
        ("\N{HANGUL SYLLABLE HAN}", 2),
        ("\N{HANGUL CHOSEONG HIEUH}", 2),  # the same syllable in three parts, as in the name of a file on macOS: the first one
        ("\N{HANGUL JUNGSEONG A}", 0),
        ("\N{HANGUL JONGSEONG NIEUN}", 0),
        ("\N{FULLWIDTH LATIN CAPITAL LETTER A}", 2),
        (FACE, 2),
        ("\N{WHITE HEAVY CHECK MARK}", 2),
    ],
)
def test_width_of_a_character(char, size):
    assert width(char) == size


def test_columns_of_a_text():
    assert columns("") == 0
    assert columns("plain") == 5
    assert columns(f"e{ACUTE}{ZHONG}{FACE}x") == 6
    assert columns("\N{HANGUL CHOSEONG HIEUH}\N{HANGUL JUNGSEONG A}\N{HANGUL JONGSEONG NIEUN}") == columns("\N{HANGUL SYLLABLE HAN}") == 2


def test_the_font_has_what_terminals_draw_with_and_lacks_emoji():
    regular, bold = font_characters(), font_characters(bold=True)
    for char in "aZ09~ \N{LATIN SMALL LETTER E WITH ACUTE}\N{HEAVY RIGHT-POINTING ANGLE QUOTATION MARK ORNAMENT}\N{BOX DRAWINGS HEAVY HORIZONTAL}\N{FULL BLOCK}\N{CHECK MARK}\N{HORIZONTAL ELLIPSIS}":
        assert ord(char) in regular and ord(char) in bold, char
    for char in (ZHONG, FACE, DOTS, SELECTOR):
        assert ord(char) not in regular and ord(char) not in bold, char
    assert ord(MATH_A) in regular and ord(MATH_A) not in bold
    assert (len(regular), len(bold)) == (3322, 3261)  # DejaVu Sans Mono 2.37


def test_plain_text_is_one_piece():
    assert pieces("") == []
    assert pieces("plain text") == [("plain text", 10, True)]
    arrow = "caf\N{LATIN SMALL LETTER E WITH ACUTE} \N{BOX DRAWINGS HEAVY HORIZONTAL} e" + ACUTE
    assert pieces(arrow) == [(arrow, 8, True)]


def test_a_character_that_the_font_cannot_draw_on_one_column_is_a_piece_of_its_own():
    assert pieces(f"ab{FACE}cd{ZHONG}{ZHONG} x") == [("ab", 2, True), (FACE, 2, False), ("cd", 2, True), (ZHONG, 2, False), (ZHONG, 2, False), (" x", 2, True)]
    assert pieces(f"{DOTS} Building") == [(DOTS, 1, False), (" Building", 9, True)]


def test_what_goes_with_a_character_stays_with_it():
    warning = "\N{WARNING SIGN}" + SELECTOR  # the font has the sign and not the selector
    assert pieces(f"a{warning}b") == [("a", 1, True), (warning, 1, False), ("b", 1, True)]
    assert pieces(f"{FACE}{ACUTE}") == [(FACE + ACUTE, 2, False)]
    assert pieces(f"{ACUTE}x") == [(ACUTE, 0, False), ("x", 1, True)]


def test_the_font_of_bold_text_is_the_bold_one():
    assert pieces(f"a{MATH_A}b") == [(f"a{MATH_A}b", 3, True)]
    assert pieces(f"a{MATH_A}b", bold=True) == [("a", 1, True), (MATH_A, 1, False), ("b", 1, True)]
