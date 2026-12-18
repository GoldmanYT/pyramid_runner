import pytest
from player import Player
from field import Field
from enemy import Enemy1


@pytest.fixture
def big_field():
    field = Field(100, 100)
    for _ in range(10):
        enemy = Enemy1(50, 50)
        enemy.set_field(field)
        field.enemies.append(enemy)
    return field


@pytest.fixture
def player(big_field):
    return Player(1, 1, field=big_field)


@pytest.fixture
def enemies(big_field):
    return big_field.enemies


def test_player_update(benchmark, player, big_field):
    benchmark(player.update, (1, 0))


@pytest.mark.parametrize("n_enemies", [1, 5, 10, 50])
def test_enemy_ai_scaling(benchmark, n_enemies):
    field = Field(100, 100)
    for _ in range(n_enemies):
        enemy = Enemy1(50, 50)
        enemy.set_field(field)
        field.enemies.append(enemy)
    player = Player(1, 1, field=field)
    benchmark(lambda: [e.update(player=player) for e in field.enemies])
