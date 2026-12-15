from helper.timestamp_file import timestamp_file


def test_timestamp_file(tmp_path, monkeypatch):
    timestamp_file("hello", "test_")
