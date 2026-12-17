from ex3 import CreatureFactory, TransformCreatureFactory, TransformCapability


def transform_factory(factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    s = factory.create_base()
    print(" base:")
    print(s.describe())
    print(s.attack())
    if isinstance(s, TransformCapability):
        print(s.transform())
        print(s.attack())
        print(s.revert())
    print(" evolved:")
    m = factory.create_evolved()
    print(m.describe())
    print(m.attack())
    if isinstance(m, TransformCapability):
        print(m.transform())
        print(m.attack())
        print(m.revert())


if __name__ == "__main__":
    factory = TransformCreatureFactory()
    transform_factory(factory)
