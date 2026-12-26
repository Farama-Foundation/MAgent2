import importlib
import sysconfig
from pathlib import Path

import pytest
from pettingzoo import make
from pettingzoo.utils.env import AECEnv, ParallelEnv

import magent2
from magent2.c_lib import _LIB


ENVIRONMENT_IDS = (
    "adversarial_pursuit-v4",
    "battle-v4",
    "battlefield-v5",
    "combined_arms-v6",
    "gather-v5",
    "tiger_deer-v4",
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


def test_import_environments():
    envs = [
        "adversarial_pursuit_v4",
        "battle_v4",
        "battlefield_v5",
        "combined_arms_v6",
        "gather_v5",
        "magent_env",
        "tiger_deer_v4",
    ]

    for env in envs:
        try:
            # Dynamically import the environment module
            importlib.import_module(f"magent2.environments.{env}")
        except ImportError:
            assert False, f"{env} should be importable"


@pytest.mark.parametrize("environment_id", ENVIRONMENT_IDS)
@pytest.mark.parametrize("api, env_type", [("aec", AECEnv), ("parallel", ParallelEnv)])
def test_make_environments(environment_id, api, env_type):
    env = make(api, f"magent2/{environment_id}", max_cycles=1)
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
