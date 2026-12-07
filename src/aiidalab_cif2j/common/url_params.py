"""Utilities for resolving a process identifier passed in via the page URL."""

from aiida.common.exceptions import NotExistent
from aiida.orm import load_node


def resolve_process_identifier(uuid: str | None, pk: str | None) -> str | None:
    """
    Resolve a process uuid from a URL's ``uuid``/``pk`` query parameters.

    A ``%%javascript`` cell parses the page's URL and, after the rest of the
    notebook has already run and displayed the app, calls
    ``IPython.notebook.kernel.execute(...)`` to invoke this function and
    assign its result directly onto the already-constructed app's model
    (e.g. ``app.model.process_uuid = resolve_process_identifier(...)``).
    Doing the assignment this way - reaching into an object that's
    guaranteed to already exist by the time the browser gets around to
    running the JS - avoids racing the kernel-execute call against the
    notebook's own top-to-bottom cell execution, which no longer loses the
    race even if, as AiiDAlab's appmode does, the whole notebook runs
    server-side before the browser renders (and therefore evaluates) any
    cell's JS output.

    Parameters
    ----------
    uuid : str | None
        Value of the URL's ``uuid`` query parameter, if present.
    pk : str | None
        Value of the URL's ``pk`` query parameter, if present. Ignored if
        ``uuid`` is also given.

    Returns
    -------
    str | None
        The uuid of the resolved process node, or ``None`` if neither
        identifier was supplied, or it doesn't resolve to a real node.
    """
    identifier: str | int | None = uuid
    if identifier is None:
        if pk is None:
            return None
        try:
            identifier = int(pk)
        except (TypeError, ValueError):
            return None

    try:
        return load_node(identifier).uuid
    except (NotExistent, ValueError):
        return None
