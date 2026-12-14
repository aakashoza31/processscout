import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_HEIGHT = 10.0
FLANGE_RADIUS = 12.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
HOLE_OFFSET_X = ARM_WIDTH / 4.0
POCKET_WIDTH = ARM_WIDTH * 0.5
POCKET_LENGTH = ARM_LENGTH * 0.6
POCKET_DEPTH = ARM_HEIGHT * 0.4
SLOT_WIDTH = FLANGE_RADIUS * 0.6
SLOT_LENGTH = ARM_LENGTH * 0.8
SLOT_DEPTH = 2.0

arm = s3d.extrude("Arm", s3d.poly([(-21, -5), (9, -5), s3d.arc(center=(15, 0), r=6, start=-140.19, end=140.19), (-21, 5)]), ARM_LENGTH)
s3d.hole(arm, HOLE_DIAMETER, on=[s3d.Frame((-13.5, 5, 20), normal=(0, 1, 0)), s3d.Frame((-13.5, 5, 60), normal=(0, 1, 0))])
pocket = s3d.at(s3d.box("Pocket", POCKET_WIDTH, POCKET_DEPTH + ARM_HEIGHT, POCKET_LENGTH), x=-13.5, y=-3, z=16)
s3d.cut(arm, pocket)
slot = s3d.at(s3d.box("FlangeSlot", SLOT_DEPTH + ARM_HEIGHT, SLOT_WIDTH, SLOT_LENGTH), x=20, y=0, z=8)
s3d.cut(arm, slot)