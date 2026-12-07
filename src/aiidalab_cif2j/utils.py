"""Contains utility functions used throughout the python package."""

from importlib import import_module

from IPython.display import Javascript, display

#: Base path of the app's own notebooks, used to build links opened in a new tab.
APPS_DIRECTORY = "/apps/apps/"


def open_link_in_new_tab(path: str, _=None) -> None:
    """
    Open a given link in a new browser tab.

    Parameters
    ----------
    path :  str
        The link to be opened.
    """
    js_code = f"window.open('{path}', '_blank');"
    display(Javascript(js_code))
    return


def get_history_url(process_uuid: str) -> str:
    """
    Build a link to the History page with a process pre-selected.

    Parameters
    ----------
    process_uuid : str
        Uuid of the process to pre-select.

    Returns
    -------
    str
        The link, including the ``uuid`` query parameter.
    """
    return f"{APPS_DIRECTORY}cif2j/notebooks/history.ipynb?uuid={process_uuid}"


def test_aiida_cif2j_import() -> bool:
    """
    Test if the aiida-cif2j plugin is installed.

    Returns
    -------
    bool
        True if the aiida-cif2j plugin is installed, False otherwise.
    """
    try:
        import_module("aiida_cif2j")
    except ImportError:
        return False
    else:
        return True
