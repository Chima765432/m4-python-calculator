"""Tests for the calculator REPL."""

from app.calculator import Calculator


def run_with_inputs(monkeypatch, inputs):
    """Run the calculator feeding it the given inputs in order."""
    queue = iter(inputs)
    monkeypatch.setattr("builtins.input", lambda _: next(queue))
    Calculator().run()


def test_exit(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["exit"])
    out = capsys.readouterr().out
    assert "Goodbye" in out


def test_help(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["help", "exit"])
    out = capsys.readouterr().out
    assert "Commands: help, history, exit." in out


def test_history_empty(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["history", "exit"])
    out = capsys.readouterr().out
    assert "No calculations yet." in out


def test_valid_calculation(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["add", "2", "3", "exit"])
    out = capsys.readouterr().out
    assert "Result: 5.0" in out


def test_history_after_calculation(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["add", "2", "3", "history", "exit"])
    out = capsys.readouterr().out
    assert "add 2.0 3.0 = 5.0" in out


def test_invalid_operation(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["foo", "exit"])
    out = capsys.readouterr().out
    assert "Invalid operation" in out


def test_invalid_first_number(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["add", "abc", "exit"])
    out = capsys.readouterr().out
    assert "Invalid number" in out


def test_invalid_second_number(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["add", "2", "abc", "exit"])
    out = capsys.readouterr().out
    assert "Invalid number" in out


def test_divide_by_zero(monkeypatch, capsys):
    run_with_inputs(monkeypatch, ["divide", "5", "0", "exit"])
    out = capsys.readouterr().out
    assert "Cannot divide by zero" in out
