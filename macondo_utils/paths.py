"""Standard folders used by every tutorial."""

from pathlib import Path


def repo_paths(tutorial_name: str) -> tuple[Path, Path]:
    """Return ``(data_dir, fig_dir)`` for a tutorial and create them if needed.

    Call it from a notebook inside an instrument folder (e.g. ``NIRSpec/``):

    data_dir : ``./data/<tutorial_name>/``  downloaded files (ignored by Git)
    fig_dir  : ``./figures/``               final plots (committed with the notebook)
    """
    here = Path.cwd()
    data_dir = here / "data" / tutorial_name
    fig_dir = here / "figures"
    data_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)
    return data_dir, fig_dir
