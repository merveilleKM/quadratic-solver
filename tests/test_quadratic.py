import pytest
from quadratic import solve


def test_environment():
    assert True
    
def test_deux_racines():
    assert solve(1, -3, 2) == pytest.approx((1.0, 2.0))
