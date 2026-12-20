from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_2e8585():
    raw = [" prism ", "cobalt\n", "  ", "vertex"]
    assert process_data(raw) == ["prism", "cobalt", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
