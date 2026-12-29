---
myst:
  heading_anchors: 2
---

# Basic Usage

## Initializing Environments

Import `magent2` once to register all six environments with
[PettingZoo](https://github.com/Farama-Foundation/PettingZoo). Call
`pettingzoo.make()` with the API, environment ID and any environment options.

```python
import magent2
import pettingzoo

env = pettingzoo.make("aec", "magent2/battle-v5", map_size=16, render_mode="human")
```

If you're upgrading from versioned module imports, remove those imports and
pass the corresponding ID below to `pettingzoo.make()`. Use `"aec"` for one
agent at a time or `"parallel"` for all active agents at once. Both APIs
accept the same environment options.

| Environment | ID |
| --- | --- |
| [Adversarial Pursuit](../environments/adversarial_pursuit.md) | `magent2/adversarial_pursuit-v6` |
| [Battle](../environments/battle.md) | `magent2/battle-v5` |
| [Battlefield](../environments/battlefield.md) | `magent2/battlefield-v6` |
| [Combined Arms](../environments/combined_arms.md) | `magent2/combined_arms-v7` |
| [Gather](../environments/gather.md) | `magent2/gather-v7` |
| [Tiger Deer](../environments/tiger_deer.md) | `magent2/tiger_deer-v6` |

## Interaction Workflow

In the AEC API, use `last()` to read the current agent's observation and
`step()` to submit its action.

```python
env.reset()
for agent in env.agent_iter():
    observation, reward, termination, truncation, info = env.last()
    action = None if termination or truncation else env.action_space(agent).sample()
    env.step(action)
env.close()
```

## Parallel API

If your policy or training setup chooses actions for every agent at once, pass
`"parallel"` to `pettingzoo.make()`. Each call to `step()` accepts a
dictionary with one action per active agent and returns dictionaries of
observations, rewards, terminations, truncations, and infos.

```python
import magent2
import pettingzoo

env = pettingzoo.make("parallel", "magent2/battle-v5", max_cycles=200)
observations, infos = env.reset(seed=42)

while env.agents:
    # Replace the sampled actions with actions from your policy.
    actions = {
        agent: env.action_space(agent).sample()
        for agent in env.agents
    }
    observations, rewards, terminations, truncations, infos = env.step(actions)

env.close()
```

The observation dictionary contains the latest observation for each active
agent. Pass it to your policy and use the returned `actions` dictionary in the
same way.

## Demo

PettingZoo's [`random_demo`](https://github.com/Farama-Foundation/PettingZoo/blob/main/pettingzoo/utils/random_demo.py) runs an AEC episode with random actions.

```python
import magent2
import pettingzoo
from pettingzoo.utils import random_demo

env = pettingzoo.make(
    "aec", "magent2/battle-v5", map_size=16, max_cycles=50, render_mode="human"
)
random_demo(env, render=True, episodes=1)
```

For more details on the API components, see the [PettingZoo Basic Usage page](https://pettingzoo.farama.org/content/basic_usage/).

## Reproducibility

To reproduce global states from [MAgent2 0.4.0](https://github.com/Farama-Foundation/MAgent2/releases/tag/0.4.0),
pin `magent2==0.4.0` and use the previous IDs below. Even with the same seed
and actions, a centralized critic that reads `state()` can now see different inputs.

* In `magent2/gather-v6`, action features could overwrite omnivore presence
  and HP when `extra_features=True`. Gather v7 keeps those channels separate
  ([#154](https://github.com/Farama-Foundation/MAgent2/pull/154)).
* In `magent2/adversarial_pursuit-v5` and `magent2/tiger_deer-v5`, the obstacle
  channel could show the map from environment creation. Both v6 environments
  refresh that channel on every `reset()`
  ([#157](https://github.com/Farama-Foundation/MAgent2/pull/157)).

To replay an experiment from [MAgent2 0.3.5](https://github.com/Farama-Foundation/MAgent2/releases/tag/0.3.5),
pin `magent2==0.3.5` and use the original versioned imports. With the IDs above,
the same seed and actions can produce a different trajectory from the first step.

* After `reset()`, each team now receives its own actions. Previously, later
  teams could receive earlier teams' actions because the environment counted
  agents before populating the map. Gather has only one controlled team, so
  this fix does not change its actions ([#125](https://github.com/Farama-Foundation/MAgent2/pull/125)).
* When a group dies out, `state()` now leaves its channels empty instead of
  raising `ValueError`. This lets you record the final state of the episode
  ([#126](https://github.com/Farama-Foundation/MAgent2/pull/126)).

Several engine fixes also matter when comparing runs that hit edge cases.
Copied ranges now retain their bounds and all coordinate offsets
([#104](https://github.com/Farama-Foundation/MAgent2/pull/104)).
The engine initializes every cell in circular range masks, rejects walls
outside the map and excludes agents that have yet to act from action counts
([#148](https://github.com/Farama-Foundation/MAgent2/pull/148)).
Map queries no longer access an invalid group, and resetting the world
clears pending moves, turns and attacks
([#149](https://github.com/Farama-Foundation/MAgent2/pull/149)).

## Creating New Environments
It is recommended to create MAgent2-based environments using the PettingZoo API in order to take advantage of the general multi-agent processing infrastructure and standardization available there. `magent2/environments/magent_env.py` contains classes to facilitate this integration. See the [reference environments](https://github.com/Farama-Foundation/MAgent2/tree/main/magent2/environments) included in MAgent2 for some examples. See the MAgent2 API documentation for further details about what functionalities MAgent2 exposes for environment creation.
