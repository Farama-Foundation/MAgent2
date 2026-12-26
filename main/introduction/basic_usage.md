# Basic Usage

## Initializing Environments

Import `magent2` once to register all six environments with
[PettingZoo](https://github.com/Farama-Foundation/PettingZoo). Call
`pettingzoo.make()` with the API, environment ID and any environment options.

```python
import magent2
import pettingzoo

env = pettingzoo.make("aec", "magent2/battle-v4", map_size=16, render_mode="human")
```

If you’re upgrading from versioned module imports, remove those imports and
pass the corresponding ID below to `pettingzoo.make()`. Use `"aec"` for one
agent at a time or `"parallel"` for all active agents at once. Both APIs
accept the same environment options.

| Environment                                                   | ID                               |
|---------------------------------------------------------------|----------------------------------|
| [Adversarial Pursuit](../environments/adversarial_pursuit.md) | `magent2/adversarial_pursuit-v4` |
| [Battle](../environments/battle.md)                           | `magent2/battle-v4`              |
| [Battlefield](../environments/battlefield.md)                 | `magent2/battlefield-v5`         |
| [Combined Arms](../environments/combined_arms.md)             | `magent2/combined_arms-v6`       |
| [Gather](../environments/gather.md)                           | `magent2/gather-v5`              |
| [Tiger Deer](../environments/tiger_deer.md)                   | `magent2/tiger_deer-v4`          |

## Interaction Workflow

In the AEC API, use `last()` to read the current agent’s observation and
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

env = pettingzoo.make("parallel", "magent2/battle-v4", max_cycles=200)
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

PettingZoo’s [`random_demo`](https://github.com/Farama-Foundation/PettingZoo/blob/main/pettingzoo/utils/random_demo.py) runs an AEC episode with random actions.

```python
import magent2
import pettingzoo
from pettingzoo.utils import random_demo

env = pettingzoo.make(
    "aec", "magent2/battle-v4", map_size=16, max_cycles=50, render_mode="human"
)
random_demo(env, render=True, episodes=1)
```

For more details on the API components, see the [PettingZoo Basic Usage page](https://pettingzoo.farama.org/content/basic_usage/).

## Creating New Environments

It is recommended to create MAgent2-based environments using the PettingZoo API in order to take advantage of the general multi-agent processing infrastructure and standardization available there. `magent2/environments/magent_env.py` contains classes to facilitate this integration. See the [reference environments](https://github.com/Farama-Foundation/MAgent2/tree/main/magent2/environments) included in MAgent2 for some examples. See the MAgent2 API documentation for further details about what functionalities MAgent2 exposes for environment creation.
