# Basic Usage

## Initializing Environments

The environments in MAgent2 are implemented using [PettingZoo](https://github.com/Farama-Foundation/PettingZoo). Import MAgent2 to register its environments, then initialize one with PettingZoo’s `make()` function:

```python
import magent2
from pettingzoo import make

env = make("aec", "magent2/battle-v4", map_size=16, render_mode="human")
```

Pass `"parallel"` instead of `"aec"` to create the parallel version of an environment. The previous module-based API remains available for compatibility.

## Interaction Workflow

Interacting with the environment involves iterating through the agents, pulling environment information with the `last()` method, and sending actions through the `step()` method:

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
`"parallel"` to `make()`. Each call to `step()` accepts a
dictionary with one action per active agent and returns dictionaries of
observations, rewards, terminations, truncations, and infos:

```python
import magent2
from pettingzoo import make

env = make("parallel", "magent2/battle-v4", max_cycles=200)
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

Run a demo using PettingZoo’s [`random_demo`](https://github.com/Farama-Foundation/PettingZoo/blob/master/pettingzoo/utils/random_demo.py) function which implements this workflow with random policies:

```python
import magent2
from pettingzoo import make
from pettingzoo.utils import random_demo

env = make("aec", "magent2/battle-v4", render_mode="human")
random_demo(env, render=True, episodes=1)
```

For more details on the API components, see the [PettingZoo Basic Usage page](https://pettingzoo.farama.org/content/basic_usage/).

## Creating New Environments

It is recommended to create MAgent2-based environments using the PettingZoo API in order to take advantage of the general multi-agent processing infrastructure and standardization available there. `magent2/environments/magent_env.py` contains classes to facilitate this integration. See the [reference environments](https://github.com/Farama-Foundation/MAgent2/tree/main/magent2/environments) included in MAgent2 for some examples. See the MAgent2 API documentation for further details about what functionalities MAgent2 exposes for environment creation.
