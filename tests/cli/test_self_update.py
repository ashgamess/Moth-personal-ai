"""MOTH must not run the inherited OpenJarvis self-updater."""

from unittest.mock import patch

from click.testing import CliRunner

from ultron.cli.self_update_cmd import self_update


def test_self_update_is_disabled_for_independent_moth_source_build():
    with patch("ultron.cli.self_update_cmd.subprocess.run") as mock_run:
        result = CliRunner().invoke(self_update, ["--yes"])

    assert result.exit_code != 0
    assert "Self-update is disabled" in result.output
    assert "OpenJarvis updater would replace" in result.output
    mock_run.assert_not_called()
