"""Tests for the global state of the MAgent2 environments."""

import pettingzoo

import magent2  # noqa: F401 - registers the environments with PettingZoo


def test_state_after_a_group_is_wiped_out():
    """state() works once a whole group has died.

    Tigers lose 0.1 HP per step and only regain it by eating deer, so if no agent ever
    acts, every tiger starves after 100 steps and the episode ends. state() used to
    raise a ValueError on the empty tiger group at that point.
    """
    env = pettingzoo.make(
        "parallel", "magent2/tiger_deer-v4", map_size=12, max_cycles=500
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
