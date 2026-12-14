import sand3d as s3d

ROD_LENGTH = 80.0
ROD_DIAMETER = 16.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 15.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 20.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4

part = s3d.cylinder("rod", ROD_DIAMETER, ROD_LENGTH)
slot_positive = s3d.at(s3d.box("positive slot cutter", SLOT_WIDTH, ROD_DIAMETER + 2, SLOT_LENGTH), x=ROD_DIAMETER / 2 - SLOT_WIDTH / 2, z=SLOT_OFFSET)
slot_negative = s3d.at(s3d.box("negative slot cutter", SLOT_WIDTH, ROD_DIAMETER + 2, SLOT_LENGTH), x=-ROD_DIAMETER / 2 + SLOT_WIDTH / 2, z=SLOT_OFFSET)
s3d.cut(part, slot_positive, slot_negative)
pocket = s3d.at(s3d.box("adjustment pocket cutter", POCKET_DEPTH, ROD_DIAMETER + 2, POCKET_HEIGHT), x=ROD_DIAMETER / 2 - POCKET_DEPTH / 2, z=ROD_LENGTH / 4)
s3d.cut(part, pocket)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ROD_LENGTH / 2)
s3d.join(part, boss)
s3d.hole(part, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=part.face("top"))
s3d.chamfer(part, CHAMFER_SIZE, angle=45)