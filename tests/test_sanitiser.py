from utils.sanitiser import sanitise_input


def test_sanitise_strips_whitespace():
    assert sanitise_input("   Acme Corp   ") == "Acme Corp"


def test_sanitise_collapses_multiple_spaces():
    assert sanitise_input("Acme     Coffee     Ltd") == "Acme Coffee Ltd"


def test_sanitise_removes_risky_angle_brackets():
    assert sanitise_input("<script>Acme</script>") == "scriptAcme/script"


def test_sanitise_handles_none():
    assert sanitise_input(None) == ""