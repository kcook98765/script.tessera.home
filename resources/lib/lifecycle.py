"""Mode A window policy and leases shared across Kodi Python interpreters."""

from .canvasstore import write_lock
from .identity import ADDON_ID, HOME_WINDOW

STACK_TARGETS = frozenset(('movies', 'tvshows', 'music', 'settings'))


def ends_visit(current, caller):
    # Kodi can truncate history when reactivating a window already on it.
    return current <= HOME_WINDOW or current == caller


def try_lease(stack, directory, name):
    """A lifetime lease prevents duplicate launch; a UI lease excludes writers.

    Use local Kodi temp, not a profile path that can change during a visit.
    Never unlink a lock file: another invocation may already have it open.
    """
    if not directory.is_absolute():
        return False
    try:
        stack.enter_context(write_lock(directory / f'{ADDON_ID}.{name}.lock'))
    except OSError:
        return False
    return True
