import sysconfig
from importlib.util import find_spec
from pathlib import Path

import pettingzoo
import pytest

import magent2
from magent2.c_lib import _LIB


ENVIRONMENT_IDS = (
    "adversarial_pursuit-v5",
    "battle-v5",
    "battlefield-v6",
    "combined_arms-v7",
    "gather-v6",
    "tiger_deer-v5",
)


def test_version():
    assert hasattr(magent2, "__version__"), "Version should not be None"
    assert isinstance(magent2.__version__, str), "Version should be a string"


def test_packaged_library():
    """The loaded library must come from this installation, regardless of venv layout."""
    package = Path(magent2.__file__).parent
    extension = package / ("libmagent" + sysconfig.get_config_var("EXT_SUFFIX"))
    assert extension.samefile(_LIB._name)
    for name in (
        "libmagent.so",
        "libmagent.dylib",
        "magent.dll",
        "testlib",
        "testlib.exe",
    ):
        assert not (package / name).exists()


@pytest.mark.parametrize("environment_id", ENVIRONMENT_IDS)
def test_no_versioned_environment_modules(environment_id):
    module = environment_id.replace("-v", "_v")
    assert find_spec(f"magent2.environments.{module}") is None


@pytest.mark.parametrize("environment_id", ENVIRONMENT_IDS)
@pytest.mark.parametrize(
    "api, env_type", [("aec", pettingzoo.AECEnv), ("parallel", pettingzoo.ParallelEnv)]
)
def test_make_environments(environment_id, api, env_type):
    env = pettingzoo.make(api, f"magent2/{environment_id}", max_cycles=1)
    try:
        assert isinstance(env, env_type)
        assert env.metadata["name"] == environment_id.replace("-v", "_v")
        if api == "aec":
            env.reset(seed=42)
            agent = env.agent_selection
            env.step(env.action_space(agent).sample())
        else:
            observations, infos = env.reset(seed=42)
            assert observations.keys() == infos.keys() == set(env.agents)
            actions = {agent: env.action_space(agent).sample() for agent in env.agents}
            _, _, _, truncations, _ = env.step(actions)
            assert all(truncations.values())
    finally:
        env.close()


def test_first_step_actions_after_reset():
    """Each team should receive its own actions immediately after each reset."""
    env = pettingzoo.make(
        "parallel", "magent2/battle-v5", map_size=20, extra_features=True
    )
    try:
        for seed in (1, 2):
            env.reset(seed=seed)
            actions = {
                agent: 1 if agent.startswith("red_") else 2 for agent in env.agents
            }
            observations, *_ = env.step(actions)
            for agent, action in actions.items():
                # Battle appends the one-hot action followed by the last reward.
                n = env.action_space(agent).n
                recorded = observations[agent][0, 0, -n - 1 : -1]
                assert recorded[action] == 1
    finally:
        env.close()
