---
hide-toc: true
firstpage:
lastpage:
---

```{project-logo} _static/img/magent2-text-transparent.png
:alt: MAgent2 Logo
:class: farama-black-logo-invert
```

```{project-heading}
Large-scale multi-agent reinforcement learning in grid worlds.
```

```{figure} environments/adversarial_pursuit.gif
:width: 200px
:name: adversarial_pursuit
:alt: Agents in the Adversarial Pursuit environment
```

MAgent2 is a maintained fork of [MAgent](https://github.com/geek-ai/MAgent). Its [reference environments](https://github.com/Farama-Foundation/MAgent2/tree/main/magent2/environments) were previously distributed with [PettingZoo](https://pettingzoo.farama.org/).

## Installation
Install using pip: `pip install magent2`

## Requirements
MAgent2 supports Linux and macOS.

## References
If you use this in your research, please cite the original paper:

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

```{toctree}
:hidden:
:caption: Introduction
introduction/basic_usage
introduction/key_concepts
```

```{toctree}
:hidden:
:caption: API
API/config
API/gridworld
```

```{toctree}
:hidden:
:caption: Environments
environments/index
```

```{toctree}
:hidden:
:caption: Development

GitHub <https://github.com/Farama-Foundation/MAgent2>
Farama Discord <https://discord.gg/PfR7a79FpQ>
```
