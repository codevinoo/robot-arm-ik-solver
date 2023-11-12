from ik.forward import fk_2link
from ik.inverse import ik_2link_analytical


def test_ik_roundtrip():
    t1, t2 = ik_2link_analytical(0.4, 0.3)
    x, y = fk_2link(t1, t2)
    assert abs(x - 0.4) < 0.01
    assert abs(y - 0.3) < 0.01
