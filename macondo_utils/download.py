"""Download data products from MAST with a size check and a local cache."""

from pathlib import Path

import numpy as np
from astroquery.mast import Observations


def download_mast_products(
    data_dir,
    max_size_mb: float = 500.0,
    product_subgroup=None,
    calib_level=None,
    n_files: int | None = None,
    smallest_first: bool = True,
    **criteria,
):
    """Query MAST, filter the products and download them into ``data_dir``.

    Parameters
    ----------
    data_dir : str or Path
        Folder where files are stored. Already-downloaded files are not fetched again.
    max_size_mb : float
        Refuse to download if the selected files add up to more than this (in MB).
    product_subgroup : str or list of str, optional
        e.g. ``"X1D"``, ``"CAL"``, ``"I2D"``, ``"X1DINTS"`` (JWST product types).
    calib_level : int or list of int, optional
        MAST calibration level (JWST: 1 = uncal, 2 = cal/x1d, 3 = combined i2d/x1d).
    n_files : int, optional
        Keep only this many files (the smallest ones if ``smallest_first``).
    **criteria
        Passed to ``Observations.query_criteria``, e.g.
        ``obs_collection="JWST", target_name="WASP-39", instrument_name="NIRSPEC/SLIT"``.

    Returns
    -------
    list of Path
        Local paths of the downloaded files.
    """
    data_dir = Path(data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)

    obs = Observations.query_criteria(**criteria)
    if len(obs) == 0:
        raise ValueError(f"No observations found for {criteria}")
    print(f"Found {len(obs)} observations.")

    products = Observations.get_product_list(obs)
    filters = {"productType": "SCIENCE"}
    if product_subgroup is not None:
        filters["productSubGroupDescription"] = product_subgroup
    if calib_level is not None:
        filters["calib_level"] = calib_level
    products = Observations.filter_products(products, **filters)
    if len(products) == 0:
        raise ValueError("No products left after filtering; relax the filters.")

    # Remove duplicated file names (the same file can belong to several observations).
    _, keep = np.unique(products["productFilename"], return_index=True)
    products = products[np.sort(keep)]

    if smallest_first:
        products.sort("size")
    if n_files is not None:
        products = products[:n_files]

    total_mb = float(np.sum(products["size"])) / 1e6
    print(f"Selected {len(products)} file(s), total {total_mb:.1f} MB.")
    if total_mb > max_size_mb:
        raise RuntimeError(
            f"Download would be {total_mb:.0f} MB > max_size_mb={max_size_mb}. "
            "Use n_files, stricter filters, or raise max_size_mb."
        )

    manifest = Observations.download_products(
        products, download_dir=str(data_dir), flat=True, cache=True
    )
    paths = [Path(p) for p in manifest["Local Path"]]
    for p in paths:
        print("  ", p.name)
    return paths
