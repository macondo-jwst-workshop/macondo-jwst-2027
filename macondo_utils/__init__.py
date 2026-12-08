"""Shared helpers for the Macondo JWST School 2027 tutorials.

Usage inside a notebook (the template does this for you)::

    from macondo_utils import download_mast_products, set_plot_style, repo_paths
"""

from .download import download_mast_products
from .paths import repo_paths
from .plotting import set_plot_style

__all__ = ["download_mast_products", "repo_paths", "set_plot_style"]
