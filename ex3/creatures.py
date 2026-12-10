from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, ctype: str) -> None:
        self._name = name
        self._type = ctype

    @abstractmethod
    def attack(self) -> str:
        ...

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self):
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"


class TransformCapability(ABC):
    def __init__(self) -> None:
        self._transformed = False

    @abstractmethod
    def transform(self) -> str:
        ...

    @abstractmethod
    def revert(self) -> str:
        ...


class CreatureFactory(ABC):
    def __init__(self) -> None:
        ...

    @abstractmethod
    def creater_base(self) -> None:
        ...

    @abstractmethod
    def create_evloved(self) -> None:
        ...


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self):
        return super().attack()

    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...


class Morphagon(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")

    def attack(self):
        ...

    def transform(self) -> str:
        ...

    def revert(self) -> str:
        ...




s = Shiftling()
print(s.describe())
print(s.attack())
print(s.transform())
print(s.attack())
print(s.revert())
