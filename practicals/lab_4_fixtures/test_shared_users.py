def test_number_of_users(sample_users):
    assert len(sample_users) == 3

def test_admin_and_regular_roles(sample_users):
    assert [u["role"] for u in sample_users].count("admin") == 1

def test_shared_config_mode(loaded_config):
    assert loaded_config["environment"] == "testing"

def test_shared_config_timeout(loaded_config):
    assert loaded_config["timeout"] == 15
