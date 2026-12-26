# Tiger Deer

![image](environments/tiger_deer.gif)

| Environment ID     | `magent2/tiger_deer-v5`                |
|--------------------|----------------------------------------|
| Actions            | Discrete                               |
| Parallel API       | Yes                                    |
| Manual Control     | No                                     |
| Agents             | `agents= [deer_[0-100], tiger_[0-19]]` |
| Agents             | 121                                    |
| Action Shape       | (5),(9)                                |
| Action Values      | Discrete(5),(9)                        |
| Observation Shape  | (3,3,5), (9,9,5)                       |
| Observation Values | [0,2]                                  |
| State Shape        | (45, 45, 5)                            |
| State Values       | (0, 2)                                 |

In tiger-deer, there are a number of tigers who are only rewarded for teaming up to take down the deer (two tigers must attack a deer in the same step to receive reward). If they do not eat the deer, they will slowly lose 0.1 HP each turn until they die. If they do eat the deer they regain 8
health (they have 10 health to start). At the same time, the deer are trying to avoid getting attacked. Deer start with 5 HP, lose 1 HP when attacked, and regain 0.1 HP each turn. Deer should run from tigers and tigers should form small teams to take down deer.

## Usage

```python
import magent2
import pettingzoo

env = pettingzoo.make("aec", "magent2/tiger_deer-v5")
parallel_env = pettingzoo.make("parallel", "magent2/tiger_deer-v5")
```

## Arguments

```python
env = pettingzoo.make(
    "aec",
    "magent2/tiger_deer-v5",
    map_size=45,
    minimap_mode=False,
    tiger_step_recover=-0.1,
    deer_attacked=-0.1,
    max_cycles=500,
    extra_features=False,
)
```

`map_size`: Sets dimensions of the (square) map. Increasing the size increases the number of agents.  Minimum size is 10.

`minimap_mode`: Turns on global minimap observations. These observations include your and your opponents piece densities binned over the 2d grid of the observation space. Also includes your `agent_position`, the absolute position on the map (rescaled from 0 to 1).

`tiger_step_recover`: Amount of health a tiger gains/loses per turn (tigers have health 10 and get health 8 from killing a deer)

`deer_attacked`: Reward a deer gets for being attacked

`max_cycles`:  number of frames (a step for each agent) until game terminates

`extra_features`: Adds additional features to observation (see table). Default False

### Action Space

Key: `move_N` means N separate actions, one to move to each of the N nearest squares on the grid.

Tiger action space: `[do_nothing, move_4, attack_4]`

Deer action space: `[do_nothing, move_4]`

### Reward

Tiger’s reward scheme is:

* 1 reward for attacking a deer alongside another tiger

Deer’s reward scheme is:

* -1 reward for dying
* -0.1 for being attacked

### Observation space

The observation space is a 3x3 map with 5 channels for deer and 9x9 map with 5 channels for tigers, which are (in order):

| feature                              | number of channels   |
|--------------------------------------|----------------------|
| obstacle/off the map                 | 1                    |
| my_team_presence                     | 1                    |
| my_team_hp                           | 1                    |
| other_team_presence                  | 1                    |
| other_team_hp                        | 1                    |
| binary_agent_id(extra_features=True) | 10                   |
| one_hot_action(extra_features=True)  | 5 Deer/9 Tiger       |
| last_reward(extra_features=True)     | 1                    |

## Version History

* v5 – Each team receives its own actions on the first step after `reset()`.
  See the [reproducibility notes](../introduction/basic_usage.md#reproducibility).
* v0: Initial MAgent2 release (0.3.0)
