/**
 * \file test.cc
 * \brief unit test for some function
 */

#if 0
#include "../Environment.h"
#include "GridWorld.h"
#include "../runtime_api.h"

using ::magent::gridworld::SectorRange;
using ::magent::gridworld::CircleRange;

void test_sector_range() {
    printf(" ==== test sector range ==== \n");

    /*SectorRange s1(120, 3, 0);
    SectorRange s2(120, 5, 0);

    s1.print_self();
    s2.print_self();*/

    CircleRange r1(4, 1, 0);
    CircleRange r2(4, 0, 1);

    r1.print_self();
    r2.print_self();
}

void get_observation(EnvHandle game, GroupHandle group, float **pview_buf, float **php_buf) {
    int buf[3];
    int height, width, n_channel;
    env_get_int_info(game, group, "view_size", buf);
    height = buf[0], width = buf[1], n_channel = buf[2];
    int n;
    env_get_num(game, group, &n);

    float *view_buf = new float[n * height * width * n_channel];
    float *hp_buf   = new float[n];

    float *bufs[] = {view_buf, hp_buf};
    env_get_observation(game, group, bufs);

    *pview_buf = view_buf;
    *php_buf   = hp_buf;
}

void get_position(EnvHandle game, GroupHandle group, int **ppos_x, int **ppos_y) {
    int n;
    env_get_num(game, group, &n);
    int *pos = new int [n * 2];
    int *pos_x = new int [n];
    int *pos_y = new int [n];
    env_get_int_info(game, group, "pos", pos);
    for (int i = 0; i < n; i++) {
        pos_x[i] = pos[i * 2];
        pos_y[i] = pos[i * 2 + 1];
    }
    *ppos_x = pos_x;
    *ppos_y = pos_y;
    delete [] pos;
}

void test_extract_view() {
    EnvHandle game;
    env_new_game(&game, "GridWorld");

    // config
    env_set_config(game, "map_width", 20);
    env_set_config(game, "map_height", 20);

    // register type
    const char *type_keys[] =  {
            "width", "length", "speed", "hp",
            "view_radius", "view_angle", "attack_radius", "attack_angle",
            "hear_radius", "speak_radius",
            "speak_ability", "damage", "trace", "step_recover", "kill_supply",
            "attack_in_group",
            "step_reward", "kill_reward", "dead_penalty",
    };

    float type_deer[] = {
            2, 2, 2, 10,
            3, 360, 0, 0,
            0, 0,
            0, 3, 0, -0.5f, 10,
            0,
            0, 0, -1,
    };

    float type_tiger[] = {
            1, 1, 2, 10,
            3, 120, 2, 120,
            0, 0,
            0, 3, 0, -0.5f, 10,
            0,
            0, 0, -1,
    };

    int n = sizeof(type_keys) / sizeof(type_keys[1]);
    gridworld_register_agent_type(game, "deer", n, type_keys, type_deer);
    gridworld_register_agent_type(game, "tiger", n, type_keys, type_tiger);

    // new group
    GroupHandle deer_handle, tiger_handle;
    gridworld_new_group(game, "deer", &deer_handle);
    gridworld_new_group(game, "tiger", &tiger_handle);

    env_reset(game);

    gridworld_add_agents(game, -1, 25, "random", nullptr, nullptr, nullptr);
    gridworld_add_agents(game, deer_handle, 20, "random", nullptr, nullptr, nullptr);
    gridworld_add_agents(game, tiger_handle, 10, "random", nullptr, nullptr, nullptr);
    env_set_render(game, "save_dir", "___debug___");
    env_render(game);

    int observation_handle = deer_handle;

    int buf[3];
    int t_height, t_width, t_n_channel;
    env_get_int_info(game, observation_handle, "view_size", buf);
    t_height = buf[0], t_width = buf[1], t_n_channel = buf[2];

    float (*view_buf)[t_height][t_width][t_n_channel];
    float *hp_buf;
    int *pos_x, *pos_y;

    env_get_num(game, observation_handle, &n);
    get_position(game, observation_handle, &pos_x, &pos_y);
    get_observation(game, observation_handle, (float **)&view_buf, &hp_buf);

    printf("observation\n");
    for (int i = 0; i < n; i++) {
        printf("======\n");
        printf("%d %d\n", pos_x[i], pos_y[i]);
        for (int j = 0; j < t_height; j++) {
            for (int k = 0; k < t_n_channel; k++) {
                for (int l = 0; l < t_width; l++) {
                    printf("%1.1f ", (view_buf[i][j][l][k]));
                }
                printf("  ");
            }
            printf("\n");
        }
    }

    printf("hp");
    for (int i = 0; i < n; i++) {
        printf("%.2f ", hp_buf[i]);
    }
}
#endif

#include "GridWorld.h"
#include "Range.h"

#include <cassert>
#include <exception>
#include <iostream>
#include <vector>

using ::magent::gridworld::CircleRange;
using ::magent::gridworld::Range;

void test_range_copy() {
    CircleRange original(4, 0, 1);
    assert(original.get_width() == 9 && original.get_height() == 9);
    original.add_rela_offset(7, -3);
    Range copy(original);

    assert(copy.get_width() == original.get_width());
    assert(copy.get_height() == original.get_height());
    assert(copy.get_count() == original.get_count());

    int original_x1, original_y1, original_x2, original_y2;
    int copy_x1, copy_y1, copy_x2, copy_y2;
    original.get_range_rela_offset(original_x1, original_y1, original_x2, original_y2);
    copy.get_range_rela_offset(copy_x1, copy_y1, copy_x2, copy_y2);
    assert(copy_x1 == original_x1);
    assert(copy_y1 == original_y1);
    assert(copy_x2 == original_x2);
    assert(copy_y2 == original_y2);

    for (int row = 0; row < original.get_height(); row++) {
        for (int col = 0; col < original.get_width(); col++) {
            assert(copy.is_in(row, col) == original.is_in(row, col));
        }
    }

    for (int index = 0; index < original.get_count(); index++) {
        int original_dx, original_dy, copy_dx, copy_dy;
        original.num2delta(index, original_dx, original_dy);
        copy.num2delta(index, copy_dx, copy_dy);
        assert(copy_dx == original_dx);
        assert(copy_dy == original_dy);
    }
}

void test_circle_inner_radius() {
    CircleRange ring(2, 1, 1);
    assert(ring.get_width() == 5 && ring.get_height() == 5);
    assert(!ring.is_in(2, 2));
    assert(ring.is_in(2, 3));
    assert(ring.is_in(2, 4));
    assert(!ring.is_in(0, 0));
    assert(ring.get_count() == 12);
}

void test_wall_bounds() {
    magent::gridworld::Map map;
    map.reset(5, 4, false);
    assert(map.add_wall({-1, 1}) != 0);
    assert(map.add_wall({5, 1}) != 0);
    assert(map.add_wall({1, -1}) != 0);
    assert(map.add_wall({1, 4}) != 0);
    assert(map.add_wall({2, 2}) == 0);
}

void test_walls_without_groups() {
    magent::gridworld::GridWorld world;
    int size = 5;
    world.set_config("map_width", &size);
    world.set_config("map_height", &size);
    world.reset();

    // The Python wrapper passes -1 for queries that apply to the whole map.
    const size_t cells = static_cast<size_t>(size) * size;
    std::vector<int> walls(2 * (1 + cells));
    world.get_info(-1, "walls_info", walls.data());
    assert(walls[0] == 4 * (size - 1));
}

void test_agent_placement_after_reset() {
    magent::gridworld::GridWorld world;
    int size = 100;
    world.set_config("map_width", &size);
    world.set_config("map_height", &size);
    world.register_agent_type("agent", 0, nullptr, nullptr);
    int group;
    world.new_group("agent", &group);

    // Repeat on a large map so LeakSanitizer checks both buffer and agent lifetimes.
    for (int episode = 0; episode < 2; ++episode) {
        world.reset();
        int x = 5, y = 5, dir = 0;
        world.add_agents(group, 1, "custom", &x, &y, &dir);
        world.add_agents(group, 1, "custom", &x, &y, &dir);
        int count = 0;
        world.get_info(group, "num", &count);
        assert(count == 1);
    }
}

void test_mean_info() {
    magent::gridworld::GridWorld world;
    int size = 8;
    world.set_config("map_width", &size);
    world.set_config("map_height", &size);
    world.register_agent_type("agent", 0, nullptr, nullptr);
    int group;
    world.new_group("agent", &group);
    world.reset();

    int x = 2, y = 3, dir = 0;
    world.add_agents(group, 1, "custom", &x, &y, &dir);
    int n_action;
    world.get_info(group, "action_space", &n_action);
    std::vector<float> info(2 + n_action);
    world.get_info(group, "mean_info", info.data());
    assert(info[0] == x && info[1] == y);
    for (int i = 0; i < n_action; i++)
        assert(info[2 + i] == 0);

    int action = n_action - 1;
    world.set_action(group, &action);
    world.get_info(group, "mean_info", info.data());
    assert(info[2 + action] == 1);
}

int main() try {
    test_range_copy();
    test_circle_inner_radius();
    test_wall_bounds();
    test_walls_without_groups();
    test_agent_placement_after_reset();
    test_mean_info();

    return 0;
} catch (const std::exception &error) {
    std::cerr << error.what() << '\n';
    return 1;
}
