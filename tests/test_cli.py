from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_745e89():
    raw = [" prism ", "nord\n", "  ", "foxtrot"]
    assert process_data(raw) == ["prism", "nord", "foxtrot"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
