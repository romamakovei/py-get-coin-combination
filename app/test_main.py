from app.main import get_coin_combination
import pytest


@pytest.mark.parametrize(
    "cents,coin_combination",
    [
        pytest.param(1, [1, 0, 0, 0]),
        pytest.param(6, [1, 1, 0, 0]),
        pytest.param(17, [2, 1, 1, 0]),
        pytest.param(50, [0, 0, 0, 2]),
    ],
    ids=[
        "1 penny should be returned",
        "1 penny + 1 nickel should be returned",
        "2 pennies + 1 nickel + 1 dime should be returned",
        "2 quarters dime should be returned",
    ],
)
def test_get_correct_coin_combination(cents: int, coin_combination: list) -> None:
    assert get_coin_combination(cents) == coin_combination
