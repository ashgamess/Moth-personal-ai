"""MOTH's self-update command, disabled until a MOTH release feed exists."""

from __future__ import annotations

import click


@click.command(
    "self-update",
    help="MOTH has no release feed configured; upstream self-update is disabled.",
)
@click.option(
    "--check",
    is_flag=True,
    help="Print the upgrade command that would run, without executing it.",
)
@click.option(
    "--yes",
    "-y",
    is_flag=True,
    help="Skip the interactive confirmation prompt.",
)
def self_update(check: bool, yes: bool) -> None:
    raise click.ClickException(
        "Self-update is disabled for this MOTH source build because no MOTH "
        "release feed is configured. "
        "The inherited OpenJarvis updater would replace this separate application."
    )
