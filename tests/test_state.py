"""Tests for the global state of the MAgent2 environments."""

import numpy as np
import pettingzoo
import pytest

import magent2  # noqa: F401 - registers the environments with PettingZoo


@pytest.mark.parametrize(
    "env_id", ["magent2/adversarial_pursuit-v6", "magent2/tiger_deer-v6"]
)
def test_state_obstacles_follow_reset(env_id):
    """The global obstacle channel should match the map generated for each episode."""
    env = pettingzoo.make("parallel", env_id, map_size=20)
    try:
        for seed in (2, 3, 2):
            env.reset(seed=seed)
            walls = set(map(tuple, env.env._get_walls_info()))
            obstacles = env.state()[:, :, 0]
            assert set(zip(*obstacles.nonzero())) == walls
            assert (obstacles == 1).sum() == len(walls)
    finally:
        env.close()


def test_state_after_a_group_is_wiped_out():
    """state() works once a whole group has died.

    Tigers lose 0.1 HP per step and only regain it by eating deer, so if no agent ever
    acts, every tiger starves after 100 steps and the episode ends. state() used to
    raise a ValueError on the empty tiger group at that point.
    """
    env = pettingzoo.make(
        "parallel", "magent2/tiger_deer-v6", map_size=12, max_cycles=500
    )
    env.reset(seed=0)
    steps = 0
    while env.agents:
        env.step({agent: 0 for agent in env.agents})  # action 0 does nothing
        steps += 1
    deer, tiger = env.env.get_handles()
    assert steps < 500, "the episode should end when the tigers starve"
    assert env.env.get_num(tiger) == 0
    assert env.env.get_num(deer) > 0

    state = env.state()
    assert state.shape == env.state_space.shape
    # presence channels: 1 + 2 * group index (deer 1, tigers 3)
    assert state[:, :, 1 + 2 * tiger.value].sum() == 0
    assert state[:, :, 1 + 2 * deer.value].sum() == env.env.get_num(deer)
    env.close()


@pytest.mark.parametrize("minimap_mode", [False, True])
def test_state_extra_features_with_an_uncontrolled_group(minimap_mode):
    """In gather the food is a group in state() but has no agents in the env."""
    env = pettingzoo.make(
        "parallel",
        "magent2/gather-v7",
        extra_features=True,
        minimap_mode=minimap_mode,
    )
    env.reset(seed=0)
    env.step({agent: 1 for agent in env.agents})
    state = env.state()
    handles = env.env.get_handles()
    features_start = 1 + 2 * len(handles)

    for handle in handles:
        pos_x, pos_y = zip(*env.env.get_pos(handle))
        features = env.env.get_observation(handle)[1]
        # features are [one hot action, last reward, (x, y in minimap mode)]
        if minimap_mode:
            features = features[:, :-2]
        n_action = features.shape[1] - 1
        assert np.all(state[pos_x, pos_y, 1 + 2 * handle.value] == 1)
        np.testing.assert_array_equal(
            state[pos_x, pos_y, features_start : features_start + n_action],
            features[:, :-1],
        )
        np.testing.assert_array_equal(state[pos_x, pos_y, -1], features[:, -1])
    env.close()
