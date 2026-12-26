from pettingzoo import register as _register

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

# Keep the implementations lazy until pettingzoo.make() loads an entry point.
for _name, _version in (
    ("adversarial_pursuit", 4),
    ("battle", 4),
    ("battlefield", 5),
    ("combined_arms", 6),
    ("gather", 5),
    ("tiger_deer", 4),
):
    _env_id = f"magent2/{_name}-v{_version}"
    _module = f"magent2.environments.{_name}.{_name}"
    _register("aec", _env_id, entry_point=f"{_module}:_make_aec")
    _register("parallel", _env_id, entry_point=f"{_module}:_make_parallel")
