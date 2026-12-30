def test_basic_addition():
    assert 7 + 8 == 15

def test_uppercase_string():
    assert "pytest".upper() == "PYTEST"

def test_fruit_count():
    fruits = ["mango", "apple", "orange", "grape"]
    assert len(fruits) == 4

def test_printed_output(capsys):
    print("Testing result:", 21)
    assert capsys.readouterr().out.strip() == "Testing result: 21"
