class Robot:
    """
    Represents a robot. Every robot shares one CLASS attribute called
    'population' that counts how many robots have been created in total
    across ALL instances - not a separate counter per robot.

    Example:
    r1 = Robot("R2D2")
    r2 = Robot("C3PO")
    r3 = Robot("Bender")
    Robot.population  -> 3

    Hint: increment Robot.population (the class attribute) inside
    __init__, once per new robot created.
    """



    population = 0

    def __init__(self, name):
        self.name = name
        Robot.population += 1




