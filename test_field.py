import pytest
import pygame as pg
from field import Field


@pytest.fixture(scope='session', autouse=True)
def init_pygame():
    pg.init()
    pg.display.set_mode((1, 1))


@pytest.fixture
def field():
    field_with_images = Field(31, 16)
    field_with_images.load_images()
    return field_with_images


def test_decode_level(benchmark, field):
    benchmark(field.decode, 'levels/level0_1')
