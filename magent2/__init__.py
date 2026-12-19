from magent2 import gridworld, utility
from magent2.render import Renderer


# some alias
GridWorld = gridworld.GridWorld

__version__ = "0.3.5"

try:
    import sys as _sys

    from farama_notifications import notifications as _notifications

    _notice = _notifications.get("magent2", {}).get(__version__)
    if _notice:
        print(_notice, file=_sys.stderr)
except Exception:  # nosec
    # Notifications must never prevent the package from importing.
    pass
