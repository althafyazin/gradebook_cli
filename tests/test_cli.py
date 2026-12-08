
import sys
import runpy

import cli

from gradebook.models import TraineeRecord
from gradebook.storage import save, load


def set_cli_args(monkeypatch, *args):
    monkeypatch.setattr(
        sys,
        "argv",
        ["cli.py", *args],
    )


def test_add_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    set_cli_args(monkeypatch, "add", "Althaf", "90")

    result = cli.main()

    records = load(str(state_file))

    assert result == 0
    assert len(records) == 1
    assert records[0].name == "Althaf"
    assert records[0].score == 90
    assert "Added Althaf" in capsys.readouterr().out


def test_list_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    save(
        [
            TraineeRecord("Althaf", 90),
            TraineeRecord("Rahul", 75),
        ],
        str(state_file),
    )

    set_cli_args(monkeypatch, "list")

    result = cli.main()

    output = capsys.readouterr().out

    assert result == 0
    assert "Althaf: 90 (A)" in output
    assert "Rahul: 75 (B)" in output


def test_list_passing_only(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    save(
        [
            TraineeRecord("Althaf", 90),
            TraineeRecord("David", 30),
        ],
        str(state_file),
    )

    set_cli_args(monkeypatch, "list", "--passing")

    result = cli.main()

    output = capsys.readouterr().out

    assert result == 0
    assert "Althaf" in output
    assert "David" not in output


def test_load_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    input_file = tmp_path / "trainees.txt"

    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    input_file.write_text(
        "Althaf,90\nRahul,75\n",
        encoding="utf-8",
    )

    set_cli_args(monkeypatch, "load", str(input_file))

    result = cli.main()

    records = load(str(state_file))

    assert result == 0
    assert len(records) == 2
    assert "Loaded 2 records" in capsys.readouterr().out


def test_report_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    save(
        [
            TraineeRecord("Althaf", 90),
            TraineeRecord("Rahul", 75),
        ],
        str(state_file),
    )

    set_cli_args(monkeypatch, "report")

    result = cli.main()

    output = capsys.readouterr().out

    assert result == 0
    assert "Total trainees: 2" in output
    assert "Average score: 82.50" in output


def test_save_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    backup_file = tmp_path / "backup.json"

    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    save(
        [TraineeRecord("Althaf", 90)],
        str(state_file),
    )

    set_cli_args(monkeypatch, "save", str(backup_file))

    result = cli.main()

    records = load(str(backup_file))

    assert result == 0
    assert len(records) == 1
    assert records[0].name == "Althaf"
    assert "Records saved" in capsys.readouterr().out


def test_load_state_command(monkeypatch, tmp_path, capsys):
    state_file = tmp_path / "gradebook.json"
    backup_file = tmp_path / "backup.json"

    monkeypatch.setattr(cli, "STATE_FILE", str(state_file))

    save(
        [
            TraineeRecord("Althaf", 90),
            TraineeRecord("Rahul", 75),
        ],
        str(backup_file),
    )

    set_cli_args(monkeypatch, "load-state", str(backup_file))

    result = cli.main()

    records = load(str(state_file))

    assert result == 0
    assert len(records) == 2
    assert "Loaded 2 records" in capsys.readouterr().out


def test_fetch_command(monkeypatch, capsys):
    monkeypatch.setattr(
        cli,
        "fetch",
        lambda trainee_id: {"id": trainee_id, "name": "Althaf"},
    )

    set_cli_args(monkeypatch, "fetch", "3")

    result = cli.main()

    output = capsys.readouterr().out

    assert result == 0
    assert "Althaf" in output


def test_add_invalid_score(monkeypatch, capsys):
    set_cli_args(monkeypatch, "add", "Althaf", "150")

    result = cli.main()

    error_output = capsys.readouterr().err

    assert result == 1
    assert "score must be 0-100" in error_output


def test_fetch_command_failure(monkeypatch, capsys):
    monkeypatch.setattr(
        cli,
        "fetch",
        lambda trainee_id: None,
    )

    set_cli_args(monkeypatch, "fetch", "999")

    result = cli.main()

    output = capsys.readouterr().out

    assert result == 0
    assert "Unable to fetch trainee information." in output


def test_cli_entry_point(monkeypatch):
    monkeypatch.setattr(
        sys,
        "argv",
        ["cli.py", "--help"],
    )

    try:
        runpy.run_path("cli.py", run_name="__main__")
    except SystemExit as error:
        assert error.code == 0
