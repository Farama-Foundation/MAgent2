[![Python](https://img.shields.io/pypi/pyversions/magent2.svg)](https://pypi.org/project/magent2/)
[![PyPI version](https://img.shields.io/pypi/v/magent2.svg)](https://pypi.org/project/magent2/)
[![Tests](https://img.shields.io/github/actions/workflow/status/Farama-Foundation/MAgent2/build-test-publish.yml?branch=main&label=tests)](https://github.com/Farama-Foundation/MAgent2/actions/workflows/build-test-publish.yml)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://pre-commit.com/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

<p align="center">
  <a href="https://magent2.farama.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="docs/_static/img/magent2-text-transparent-white.png">
      <source media="(prefers-color-scheme: light)" srcset="docs/_static/img/magent2-text-transparent.png">
      <img alt="MAgent2" src="https://raw.githubusercontent.com/Farama-Foundation/MAgent2/main/docs/_static/img/magent2-text-transparent.png" width="500px">
    </picture>
  </a>
</p>

MAgent2 simulates large groups of agents in grid worlds. Its [PettingZoo](https://pettingzoo.farama.org/) environments include battles and cooperative pursuit tasks.

[Documentation](https://magent2.farama.org/) · [PyPI](https://pypi.org/project/magent2/) · [Issues](https://github.com/Farama-Foundation/MAgent2/issues) · [Farama Discord](https://discord.gg/PfR7a79FpQ)

<p align="center">
  <img src="https://raw.githubusercontent.com/Farama-Foundation/MAgent2/main/docs/environments/adversarial_pursuit.gif" width="200" alt="Agents in the Adversarial Pursuit environment">
</p>

MAgent2 is a maintained fork of [MAgent](https://github.com/geek-ai/MAgent). Its [reference environments](https://github.com/Farama-Foundation/MAgent2/tree/main/magent2/environments) were previously distributed with [PettingZoo](https://pettingzoo.farama.org/).

## Installation
```bash
pip install magent2
```

## Creating an environment

The example below uses PettingZoo 1.27 or later and MAgent2's new registry
support. If you're using MAgent2 0.3.5 or earlier, run `pip install .` from
this checkout first.

Import `magent2` once to register all six environments with PettingZoo.
This example runs a short Battle episode using the Parallel API.

```python
import magent2
import pettingzoo

env = pettingzoo.make("parallel", "magent2/battle-v4", map_size=16, max_cycles=20)
observations, infos = env.reset(seed=42)
while env.agents:
    actions = {agent: env.action_space(agent).sample() for agent in env.agents}
    observations, rewards, terminations, truncations, infos = env.step(actions)
env.close()
```

For turn-by-turn actions, use `pettingzoo.make("aec", "magent2/battle-v4")`.
See [Basic Usage](docs/introduction/basic_usage.md) for both interaction loops
and the full list of environment IDs.

## Development

See the [developer guide](DEV_GUIDE.md) to check C++ changes and run the native tests.

## Citation
```
@inproceedings{zheng2018magent,
  title={MAgent: A many-agent reinforcement learning platform for artificial collective intelligence},
  author={Zheng, Lianmin and Yang, Jiacheng and Cai, Han and Zhou, Ming and Zhang, Weinan and Wang, Jun and Yu, Yong},
  booktitle={Thirty-Second AAAI Conference on Artificial Intelligence},
  year={2018}
}
```

To cite this repository and its modifications, use:

```
@misc{magent2020,
  author = {Terry, Jordan K and Black, Benjamin and Jayakumar, Mario},
  title = {MAgent},
  year = {2020},
  publisher = {GitHub},
  note = {GitHub repository},
  howpublished = {\url{https://github.com/Farama-Foundation/MAgent2}}
}
```

## Project Maintainers
- Project Manager: [Travis Virgil](https://github.com/virgilt) - `travis@farama.org`
- Maintenance for this project is also contributed by the broader Farama team: [farama.org/team](https://farama.org/team).
