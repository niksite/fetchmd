import io
import sys

from fetchmd import cli


def test_cli_reads_stdin(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO("<p>Hello</p>"))
    monkeypatch.setattr(cli, "_convert_html_to_markdown", lambda _html: "Hello")

    cli.main(["-"])
    out = capsys.readouterr().out
    assert out.strip() == "Hello"


def test_cli_url_calls_fetch(monkeypatch, capsys):
    monkeypatch.setattr(cli, "_fetchmd", lambda _url, raw=False: "OK")

    cli.main(["https://example.com"])
    out = capsys.readouterr().out
    assert out.strip() == "OK"
