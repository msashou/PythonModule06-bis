from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def testing_factory(factory: FlameFactory) -> None:
    print("Testing factory")
    b = factory.create_base()
    print(b.describe())
    print(b.attack())
    e = factory.create_evolved()
    print(e.describe())
    print(e.attack())
    print("")


def testing_battle(f1: CreatureFactory, f2: TransformCreatureFactory) -> None:
    print("Testing battle")
    f = f1.create_base()
    t = f2.create_base()
    print(f.describe())
    print(" vs.")
    print(t.describe())
    print(" fight!")
    print(f.attack())
    print(t.attack())


if __name__ == "__main__":
    flame = FlameFactory()
    testing_factory(flame)
    factory = TransformCreatureFactory()
    testing_factory(factory)
    f_factory = FlameFactory()
    t_factory = TransformCreatureFactory()
    testing_battle(f_factory, t_factory)