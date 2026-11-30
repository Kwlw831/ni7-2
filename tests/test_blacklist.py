from src.manager import Manager
from src.models import Parameters


def test_blacklist():
    manager = Manager(Parameters())
    assert manager.check_blacklist("Jan", "Nowak")
    assert not manager.check_blacklist("Jan", "Kowalski")
    assert not manager.check_blacklist("Jan", "Kowalski")
    assert not manager.check_blacklist("Adam", "Kowalski")
    assert not manager.check_blacklist("Ewa", "Adamska")
