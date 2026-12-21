"""PettingZoo's environment tests, run on every MAgent2 environment."""

import functools
import os


# render_test also opens a "human" window, so run SDL headless (see test_render.py)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "hide")

import pytest  # noqa: E402
from pettingzoo.test import (  # noqa: E402
    api_test,
    max_cycles_test,
    parallel_api_test,
    parallel_seed_test,
    render_test,
    seed_test,
    state_test,
)

from magent2.environments import (  # noqa: E402
    adversarial_pursuit_v4,
    battle_v4,
    battlefield_v5,
    combined_arms_v6,
    gather_v5,
    tiger_deer_v4,
)


# small maps keep the tests fast; battlefield needs at least 46, gather's map is fixed
ENVIRONMENTS = {
    "adversarial_pursuit_v4": (adversarial_pursuit_v4, {"map_size": 20}),
    "battle_v4": (battle_v4, {"map_size": 20}),
    "battlefield_v5": (battlefield_v5, {"map_size": 46}),
    "combined_arms_v6": (combined_arms_v6, {"map_size": 20}),
    "gather_v5": (gather_v5, {}),
    "tiger_deer_v4": (tiger_deer_v4, {"map_size": 20}),
}
# each changes the observation and state shapes
OBSERVATION_MODES = {
    "default": {},
    "minimap": {"minimap_mode": True},
    "extra_features": {"extra_features": True},
    "minimap_and_extra_features": {"minimap_mode": True, "extra_features": True},
}
NUM_CYCLES = 20

ENV_CASES = [
    pytest.param(module, {**kwargs, **mode, "max_cycles": 50}, id=f"{name}-{mode_name}")
    for name, (module, kwargs) in ENVIRONMENTS.items()
    for mode_name, mode in OBSERVATION_MODES.items()
]


@pytest.mark.parametrize("module, kwargs", ENV_CASES)
def test_api(module, kwargs):
    api_test(module.env(**kwargs), num_cycles=NUM_CYCLES)


@pytest.mark.parametrize("module, kwargs", ENV_CASES)
def test_parallel_api(module, kwargs):
    parallel_api_test(module.parallel_env(**kwargs), num_cycles=NUM_CYCLES)


@pytest.mark.parametrize("module, kwargs", ENV_CASES)
def test_seed(module, kwargs):
    seed_test(functools.partial(module.env, **kwargs), num_cycles=NUM_CYCLES)


@pytest.mark.parametrize("module, kwargs", ENV_CASES)
def test_parallel_seed(module, kwargs):
    parallel_seed_test(
        functools.partial(module.parallel_env, **kwargs), num_cycles=NUM_CYCLES
    )


@pytest.mark.parametrize("module, kwargs", ENV_CASES)
def test_state(module, kwargs):
    # state() is rebuilt after every agent step, which is slow with gather's ~500 agents
    num_cycles = 2 if module is gather_v5 else NUM_CYCLES
    state_test(
        module.env(**kwargs), module.parallel_env(**kwargs), num_cycles=num_cycles
    )


@pytest.mark.parametrize(
    "module, kwargs",
    [
        pytest.param(module, kwargs, id=name)
        for name, (module, kwargs) in ENVIRONMENTS.items()
    ],
)
def test_render(module, kwargs):
    render_test(functools.partial(module.env, **kwargs))


@pytest.mark.parametrize(
    "module",
    [pytest.param(module, id=name) for name, (module, _) in ENVIRONMENTS.items()],
)
def test_max_cycles(module):
    max_cycles_test(module)
