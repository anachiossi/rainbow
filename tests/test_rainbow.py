"""Tests for rainbow.

Run from the package root::

    python3 -m unittest discover -s tests -t .
"""

import unittest

from rainbow import (NAMES, NUMBERS, RESET, UnknownColour, ink, name,
                     nearest, number, paper, rgb_of, write)
from rainbow.palette import FAMILY_ORDER, cube_families


class NamingTest(unittest.TestCase):
    """Every colour has a name, and every name one colour."""

    def test_all_256_are_named(self) -> None:
        """No number is left without a way to ask for it."""
        self.assertEqual(sorted(NUMBERS), list(range(256)))

    def test_names_are_unique(self) -> None:
        """A name means one colour and no other.

        The pigment lists are written by hand, so two of them naming
        the same thing is the mistake waiting to happen: the second
        would quietly take the name and leave a colour with none.
        """
        self.assertEqual(len(NAMES), 256)
        self.assertEqual(len(NUMBERS), 256)

    def test_every_colour_has_a_pigment_name(self) -> None:
        """No colour is left with a family and a number."""
        made_up = [label for label in NAMES if label[-1].isdigit()]
        self.assertEqual(made_up, [])

    def test_a_name_survives_the_round_trip(self) -> None:
        """The name shown for a colour asks for that same colour."""
        for value in range(256):
            with self.subTest(number=value):
                self.assertEqual(number(name(value)), value)

    def test_the_old_sixteen_keep_their_names(self) -> None:
        """The colours everyone already knows are called what they are."""
        self.assertEqual(number("black"), 0)
        self.assertEqual(number("red"), 9)
        self.assertEqual(number("white"), 15)

    def test_families_run_vivid_to_washed_out(self) -> None:
        """Purest first, and dark to light among equally pure ones.

        Purity and lightness are worked out here from ``rgb_of``
        rather than taken from the package, so this checks the rule
        rather than checking the code against itself.
        """
        for family in FAMILY_ORDER:
            members = cube_families()[family]
            steps = [_purity_of(number) for number in members]
            with self.subTest(family=family):
                self.assertEqual(steps, sorted(steps, reverse=True))
                for step in set(steps):
                    lights = [sum(rgb_of(number)) for number in members
                              if _purity_of(number) == step]
                    self.assertEqual(lights, sorted(lights))


def _purity_of(number: int) -> int:
    """Return how far a colour is from grey, in the same five steps."""
    parts = rgb_of(number)
    return round((max(parts) - min(parts)) / 255 * 5)


class SpellingTest(unittest.TestCase):
    """Asking for a colour the way it comes to mind."""

    def test_case_and_spacing_do_not_matter(self) -> None:
        """A name typed from memory still finds its colour."""
        for spelling in ("Vermilion", " vermilion ", "VERMILION"):
            with self.subTest(spelling=spelling):
                self.assertEqual(number(spelling), number("vermilion"))

    def test_grey_and_gray(self) -> None:
        """Both spellings work, whichever one comes out."""
        self.assertEqual(number("gray"), number("grey"))

    def test_separators_are_ignored(self) -> None:
        """A name of two words gets typed every way there is."""
        for spelling in ("dusty rose", "dusty_rose", "dusty-rose"):
            with self.subTest(spelling=spelling):
                self.assertEqual(number(spelling), number("dustyrose"))

    def test_a_number_is_a_colour_too(self) -> None:
        """Anywhere a name works, a number works."""
        self.assertEqual(ink(220), ink(name(220)))

    def test_an_unknown_name_says_what_is_close(self) -> None:
        """A colour is usually typed from memory, so a typo is likely."""
        with self.assertRaises(UnknownColour) as raised:
            number("vermilon")
        self.assertIn("vermilion", str(raised.exception))

    def test_a_number_outside_the_palette_is_refused(self) -> None:
        """There are 256 and no more."""
        with self.assertRaises(UnknownColour):
            number(256)


class CodeTest(unittest.TestCase):
    """The codes themselves."""

    def test_ink_and_paper(self) -> None:
        """38 writes the symbol, 48 fills behind it.

        The colour is reached through ``name`` rather than written in:
        the family names are worked out from the palette, so pinning
        one to a number here would only test that nothing was ever
        improved.
        """
        self.assertEqual(ink(name(220)), "38;5;220")
        self.assertEqual(paper(name(220)), "48;5;220")

    def test_write_wraps_the_text(self) -> None:
        """The escape, the text, and back to normal."""
        self.assertEqual(write("hi", ink="red"),
                         f"\033[38;5;9mhi{RESET}")
        self.assertEqual(write("hi", ink="red", paper="black"),
                         f"\033[38;5;9;48;5;0mhi{RESET}")

    def test_write_without_colour_changes_nothing(self) -> None:
        """It can be called on everything without checking first."""
        self.assertEqual(write("hi"), "hi")
        self.assertEqual(write("", ink="red"), "")


class MixTest(unittest.TestCase):
    """Colours known as values rather than as names."""

    def test_the_cube_is_built_from_six_levels(self) -> None:
        """Every cube colour is a mix of the same six numbers."""
        for value in range(16, 232):
            with self.subTest(number=value):
                for part in rgb_of(value):
                    self.assertIn(part, (0, 95, 135, 175, 215, 255))

    def test_the_grey_ramp_is_grey(self) -> None:
        """All three parts equal, twenty-four steps of them."""
        for value in range(232, 256):
            red, green, blue = rgb_of(value)
            self.assertEqual((red, green, blue), (red, red, red))

    def test_nearest_finds_an_exact_colour(self) -> None:
        """A colour the palette holds is its own nearest."""
        self.assertEqual(nearest(*rgb_of(220)), 220)

    def test_nearest_stays_out_of_the_first_sixteen(self) -> None:
        """Those depend on the terminal's settings, so they are skipped."""
        self.assertGreaterEqual(nearest(0, 0, 0), 16)

    def test_nearest_refuses_what_is_not_a_colour(self) -> None:
        """Red, green and blue are 0 to 255."""
        with self.assertRaises(ValueError):
            nearest(300, 0, 0)


if __name__ == "__main__":
    unittest.main()
