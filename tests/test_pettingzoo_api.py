"""Run PettingZoo's conformance tests on every MAgent2 environment."""

from contextlib import closing
from functools import partial
from types import SimpleNamespace

import pettingzoo
import pytest
from pettingzoo import test as pz_test

import magent2  # noqa: F401 - registers the environments with PettingZoo


# Use small maps where possible. Battlefield requires at least 46 and Gather is fixed.
MAP_KWARGS = {
    "magent2/adversarial_pursuit-v4": {"map_size": 20},
    "magent2/battle-v4": {"map_size": 20},
    "magent2/battlefield-v5": {"map_size": 46},
    "magent2/combined_arms-v6": {"map_size": 20},
    "magent2/gather-v5": {},
    "magent2/tiger_deer-v4": {"map_size": 20},
}
NUM_CYCLES = 20

pytestmark = pytest.mark.parametrize("env_id", list(MAP_KWARGS))


@pytest.fixture(
    params=[
        pytest.param({}, id="default"),
        pytest.param({"minimap_mode": True}, id="minimap"),
        pytest.param({"extra_features": True}, id="extra_features"),
        pytest.param(
            {"minimap_mode": True, "extra_features": True},
            id="minimap_and_extra_features",
        ),
    ]
)
def env_kwargs(env_id, request):
    return {**MAP_KWARGS[env_id], **request.param, "max_cycles": 50}


def test_api(env_id, env_kwargs):
    with closing(pettingzoo.make("aec", env_id, **env_kwargs)) as env:
        pz_test.api_test(env, num_cycles=NUM_CYCLES)


def test_parallel_api(env_id, env_kwargs):
    with closing(pettingzoo.make("parallel", env_id, **env_kwargs)) as env:
        pz_test.parallel_api_test(env, num_cycles=NUM_CYCLES)


def test_seed(env_id, env_kwargs):
    pz_test.seed_test(
        partial(pettingzoo.make, "aec", env_id, **env_kwargs), num_cycles=NUM_CYCLES
    )


def test_parallel_seed(env_id, env_kwargs):
    pz_test.parallel_seed_test(
        partial(pettingzoo.make, "parallel", env_id, **env_kwargs),
        num_cycles=NUM_CYCLES,
    )


def test_state(env_id, env_kwargs):
    # Gather rebuilds the full state after each of its roughly 500 agents acts.
    num_cycles = 2 if env_id == "magent2/gather-v5" else NUM_CYCLES
    with (
        closing(pettingzoo.make("aec", env_id, **env_kwargs)) as env,
        closing(pettingzoo.make("parallel", env_id, **env_kwargs)) as parallel_env,
    ):
        # state_test seeds reset(), but samples actions from independent spaces.
        # This sequence reproduces the empty group in Combined Arms from #127.
        for i, agent in enumerate(env.possible_agents):
            env.action_space(agent).seed(10300 + i)
        pz_test.state_test(env, parallel_env, num_cycles=num_cycles)


def test_render(env_id, monkeypatch):
    # PettingZoo also exercises human mode, which opens an SDL window.
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    pz_test.render_test(partial(pettingzoo.make, "aec", env_id, **MAP_KWARGS[env_id]))


def test_max_cycles(env_id):
    # max_cycles_test expects a module with both constructors and sets its own limit.
    constructors = SimpleNamespace(
        env=partial(pettingzoo.make, "aec", env_id),
        parallel_env=partial(pettingzoo.make, "parallel", env_id),
    )
    pz_test.max_cycles_test(constructors)
