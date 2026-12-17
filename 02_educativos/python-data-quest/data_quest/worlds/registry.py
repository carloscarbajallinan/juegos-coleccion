from data_quest.engine.models import World
from data_quest.worlds.world_01 import WORLD_01
from data_quest.worlds.world_02 import WORLD_02
from data_quest.worlds.world_stubs import STUB_WORLDS

class WorldRegistry:
    """Catálogo central de los 10 mundos del curso."""

    @classmethod
    def get_all_worlds(cls) -> list[World]:
        return [WORLD_01, WORLD_02] + STUB_WORLDS

    @classmethod
    def get_world(cls, number: int) -> World | None:
        for w in cls.get_all_worlds():
            if w.number == number:
                return w
        return None
