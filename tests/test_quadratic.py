import pytest
from quadratic import solve


def test_deux_racines():
    assert solve(1, -3, 2) == pytest.approx((1.0, 2.0))


def test_racine_double():
    assert solve(1, -4, 4) == pytest.approx((2.0,))


def test_pas_de_racine():
    assert solve(1, 1, 1) == ()


def test_premier_degre():
    assert solve(0, 2, -6) == pytest.approx((3.0,))


def test_impossible():
    assert solve(0, 0, 5) == ()


def test_indetermine():
    with pytest.raises(ValueError):
        solve(0, 0, 0)


@pytest.mark.parametrize("a", ["1", None, [1], True])
def test_type_invalide(a):
    with pytest.raises(TypeError):
        solve(a, 2, 3)


def test_flottants():
    assert solve(1.0, -0.3, 0.02) == pytest.approx((0.1, 0.2))


def test_petits_coefficients():
    assert solve(1e-8, -3e-8, 2e-8) == pytest.approx((1.0, 2.0))