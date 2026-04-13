class Head:
    pass


class Hand:
    pass


class Arm:
    def __init__(self, hand):
        self.hand = hand


class Feet:
    pass


class Leg:
    def __init__(self, feet):
        self.feet = feet


class Torso:
    def __init__(self, head, left_arm, right_arm, left_leg, right_leg):
        self.head = head
        self.left_arm = left_arm
        self.right_arm = right_arm
        self.left_leg = left_leg
        self.right_leg = right_leg


class Human:
    def __init__(self, torso):
        self.torso = torso
