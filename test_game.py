"""
Unit tests for Rock-Paper-Scissors game logic.
Run with: python -m pytest test_game.py -v
"""

import pytest
from game import determine_winner, get_computer_choice, WIN_RULES


class TestDetermineWinner:
    """Tests for the determine_winner function."""

    def test_rock_beats_scissors(self):
        assert determine_winner("rock", "scissors") == "player"

    def test_scissors_beats_paper(self):
        assert determine_winner("scissors", "paper") == "player"

    def test_paper_beats_rock(self):
        assert determine_winner("paper", "rock") == "player"

    def test_scissors_loses_to_rock(self):
        assert determine_winner("scissors", "rock") == "computer"

    def test_paper_loses_to_scissors(self):
        assert determine_winner("paper", "scissors") == "computer"

    def test_rock_loses_to_paper(self):
        assert determine_winner("rock", "paper") == "computer"

    def test_rock_tie(self):
        assert determine_winner("rock", "rock") == "tie"

    def test_paper_tie(self):
        assert determine_winner("paper", "paper") == "tie"

    def test_scissors_tie(self):
        assert determine_winner("scissors", "scissors") == "tie"


class TestComputerChoice:
    """Tests for the get_computer_choice function."""

    def test_choice_is_valid(self):
        for _ in range(50):
            choice = get_computer_choice()
            assert choice in ("rock", "paper", "scissors")

    def test_all_choices_possible(self):
        """Over many samples, all three choices should appear."""
        seen = set()
        for _ in range(200):
            seen.add(get_computer_choice())
        assert seen == {"rock", "paper", "scissors"}


class TestWinRules:
    """Tests for the WIN_RULES dictionary completeness."""

    def test_all_choices_covered(self):
        assert set(WIN_RULES.keys()) == {"rock", "paper", "scissors"}

    def test_no_choice_beats_itself(self):
        for choice, beaten in WIN_RULES.items():
            assert choice != beaten

    def test_rules_are_cyclic(self):
        """A beats B, B beats C, C beats A — no dominant choice."""
        beaten_set = set(WIN_RULES.values())
        assert beaten_set == {"rock", "paper", "scissors"}