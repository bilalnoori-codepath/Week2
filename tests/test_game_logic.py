from logic_utils import check_guess

def test_winning_guess():
    # If the secret is 50 and guess is 50, it should be a win
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"

def test_guess_too_high():
    # If secret is 50 and guess is 60, hint should be "Too High"
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"

def test_guess_too_low():
    # If secret is 50 and guess is 40, hint should be "Too Low"
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"

# Tests targeting the inverted hint message bug
def test_too_high_message_says_lower():
    # Bug fix: when guess is too high, the hint must tell the player to go LOWER
    outcome, message = check_guess(80, 50)
    assert "LOWER" in message, f"Expected hint to say LOWER, got: {message}"

def test_too_low_message_says_higher():
    # Bug fix: when guess is too low, the hint must tell the player to go HIGHER
    outcome, message = check_guess(20, 50)
    assert "HIGHER" in message, f"Expected hint to say HIGHER, got: {message}"

# Test targeting the int-vs-string comparison bug
def test_check_guess_uses_integer_comparison():
    # Bug fix: secret must always be compared as an int, not a string.
    # "9" > "50" is True in string comparison (lexicographic), but 9 < 50 as ints.
    outcome, message = check_guess(9, 50)
    assert outcome == "Too Low", (
        f"Expected 'Too Low' but got '{outcome}' — likely caused by string comparison"
    )
