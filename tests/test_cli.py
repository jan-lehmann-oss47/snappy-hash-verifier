from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_17dd40():
    raw = [" vertex ", "cache\n", "  ", "bravo"]
    assert process_data(raw) == ["vertex", "cache", "bravo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
