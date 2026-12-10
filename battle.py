import ex3


def testing_factory() -> None:
    print("Testing factory")
    frame_factory = ex3.FlameFactory()
    f = frame_factory.create_base()
    print(f.describe())
    print(f.attack())
    p = frame_factory.create_evloved()
    print(p.describe())
    print(p.attack)
    print("")
    
    

if __name__ == "__main__":
    print("Testing factory")
    frame_factory = ex3.FlameFactory()
    f = frame_factory.create_base()
    print(f.describe())
    print(f.attack())
    p = frame_factory.create_evloved()
    print(p.describe())
    print(p.attack())
    print("")
    print("Testing factory")
    transform_factory = ex3.TransformCreatureFactory()
    s = transform_factory.create_base()
    print(s.describe())
    print(s.attack())
    m = transform_factory.create_evloved()
    print(m.describe())
    print(m.attack())
    print("")
    print(f.describe())
    print(" vs.")
    print(s.describe())
    print(" fight!")
    print(f.attack())
    print(s.attack())