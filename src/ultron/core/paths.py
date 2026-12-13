"""Central, env-aware resolution of MOTH's home directory.

MOTH keeps all of its runtime state (config, databases, caches, logs,
credentials, skills, recipes, …) under a single root so it never clutters the
user's home directory beyond one directory. That root is resolved here, with
the following precedence (highest first):

1. $MOTH_HOME — explicit override.
2. $XDG_DATA_HOME/moth — when XDG_DATA_HOME is set, nest a single moth
   directory under it. We deliberately use ONE directory rather than splitting
   across XDG config/data/cache so the install tree stays self-contained and
   relocatable.
3. ~/.moth — the default for a standalone MOTH install. MOTH does not share
   OpenJarvis configuration.

``config.py`` re-exports :func:`get_config_dir` results through the legacy
``DEFAULT_CONFIG_DIR``/``DEFAULT_CONFIG_PATH`` names (computed dynamically) so
the ~45 modules that import those names keep working while honoring the
override. Modules that previously hardcoded ``Path.home() / ".moth"``
should call :func:`get_config_dir` (or :func:`get_data_dir` /
:func:`get_cache_dir`) instead.

Defense in depth: the resolved root must never live inside the MOTH
source tree (a misconfigured $MOTH_HOME pointing at the repo would
otherwise scatter runtime artifacts into the working tree). This mirrors the
guard in ``learning/spec_search/storage/paths.py`` and fails loudly per
REVIEW.md's no-silent-failure discipline.
"""

from __future__ import annotations

import os
from pathlib import Path

_DEFAULT_DIR_NAME = ".moth"
_XDG_SUBDIR_NAME = "moth"


class ConfigurationError(RuntimeError):
    """Raised when the resolved home directory would violate isolation guarantees."""


def _find_source_root() -> Path | None:
    """Walk upward from this module to find the MOTH source root.

    Returns the directory containing the MOTH ``pyproject.toml`` (the one
    that contains ``src/ultron``), or ``None`` when running from an installed
    wheel rather than a source checkout.
    """
    here = Path(__file__).resolve()
    for candidate in (here, *here.parents):
        py = candidate / "pyproject.toml"
        if py.exists():
            try:
                content = py.read_text(encoding="utf-8")
            except OSError:
                continue
            if (
                candidate / "src" / "ultron"
            ).is_dir() and 'name = "moth-assistant"' in content.lower():
                return candidate
    return None


def _reject_source_tree(path: Path) -> Path:
    """Raise if ``path`` resolves inside the MOTH source tree."""
    source_root = _find_source_root()
    if source_root is not None:
        try:
            path.relative_to(source_root)
        except ValueError:
            pass  # Good — not inside the source tree.
        else:
            raise ConfigurationError(
                f"MOTH home ({path}) is inside the source tree "
                f"({source_root}). MOTH refuses to write runtime state "
                "inside its own repo. Set MOTH_HOME (or XDG_DATA_HOME) "
                "to a directory outside the repo (default: ~/.moth)."
            )
    return path


def get_config_dir() -> Path:
    """Resolve MOTH's single root directory, honoring environment overrides.

    Precedence: $MOTH_HOME > $XDG_DATA_HOME/moth > ~/.moth. The result is
    always absolute and is rejected if it falls inside the MOTH source tree.
    """
    env_home = os.environ.get("MOTH_HOME")
    if env_home:
        resolved = Path(env_home).expanduser().resolve()
        return _reject_source_tree(resolved)

    xdg_data = os.environ.get("XDG_DATA_HOME")
    if xdg_data:
        resolved = (Path(xdg_data).expanduser() / _XDG_SUBDIR_NAME).resolve()
        return _reject_source_tree(resolved)

    if os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        return (Path(os.environ["LOCALAPPDATA"]) / "MOTH").resolve()
    return (Path.home() / _DEFAULT_DIR_NAME).resolve()


def get_config_path() -> Path:
    """Resolve the path to ``config.toml`` under the MOTH root."""
    return get_config_dir() / "config.toml"


def get_data_dir() -> Path:
    """Resolve the directory for persistent data (databases, blobs, …).

    Consolidated under the single root; identical to :func:`get_config_dir`.
    Provided as a distinct name so call sites read intentionally.
    """
    return get_config_dir()


def get_cache_dir() -> Path:
    """Resolve the directory for regenerable caches (eval datasets, etc.).

    Lives at ``<root>/cache`` so caches stay inside the single MOTH
    directory instead of scattering across ``~/.cache``.
    """
    return get_config_dir() / "cache"
