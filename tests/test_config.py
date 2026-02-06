def test_load_settings_reads_env(monkeypatch):
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setenv("INPUT_PATH", "test.log")

    from log_analyzer.config import load_settings

    settings = load_settings()

    assert settings.debug is True
    assert settings.input_path == "test.log"
