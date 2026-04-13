from human import Arm, Feet, Hand, Head, Human, Leg, Torso


left_hand = Hand()
right_hand = Hand()
left_arm = Arm(left_hand)
right_arm = Arm(right_hand)

left_feet = Feet()
right_feet = Feet()
left_leg = Leg(left_feet)
right_leg = Leg(right_feet)

head = Head()
torso = Torso(head, left_arm, right_arm, left_leg, right_leg)
human = Human(torso)

print(type(human.torso.head).__name__)
print(type(human.torso.left_arm.hand).__name__)
print(type(human.torso.right_leg.feet).__name__)
