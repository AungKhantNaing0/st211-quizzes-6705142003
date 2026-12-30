import pytest

class FakeDatabase:
    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True

    def disconnect(self):
        self.connected = False

@pytest.fixture
def database():
    db = FakeDatabase()
    db.connect()
    yield db
    db.disconnect()
    assert not db.connected

@pytest.fixture
def temporary_note(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("fixture cleanup", encoding="utf-8")
    yield path
    path.unlink()
    assert not path.exists()

def test_database_connected(database):
    assert database.connected

def test_file_created(temporary_note):
    assert temporary_note.is_file()

def test_file_content(temporary_note):
    assert temporary_note.read_text(encoding="utf-8") == "fixture cleanup"
