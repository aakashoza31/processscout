import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
KEYSLOT_WIDTH = 6.0
KEYSLOT_LENGTH = 30.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 2.5
SLOT_WIDTH = 4.0
SLOT_COUNT = 12
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2
SLOT_DEPTH = WALL_THICKNESS - 1.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0

base = s3d.extrude("Spacer", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(base, INNER_DIAMETER)
keyslot = s3d.at(s3d.extrude("Keyslot cutter", s3d.rect(KEYSLOT_WIDTH, KEYSLOT_LENGTH), THICKNESS + BOSS_HEIGHT + 2.0), x=OUTER_DIAMETER / 2 - KEYSLOT_WIDTH / 2, z=-1.0)
s3d.cut(base, keyslot)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=45)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, OUTER_DIAMETER / 2 - 5.0), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
slots = s3d.at(s3d.extrude("Radial slot cutter", s3d.rect(SLOT_DEPTH, SLOT_WIDTH), THICKNESS + BOSS_HEIGHT + 2.0), on=s3d.ring(SLOT_COUNT, INNER_DIAMETER / 2 + SLOT_DEPTH / 2))
s3d.cut(base, slots)
web = s3d.cylinder("Central web", BOSS_RADIUS * 2, THICKNESS)
s3d.join(base, web)
boss = s3d.at(s3d.cylinder("Alignment boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
