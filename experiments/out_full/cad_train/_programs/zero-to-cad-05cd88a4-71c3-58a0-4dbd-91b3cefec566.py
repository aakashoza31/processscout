import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
THICKNESS = 5.0
CHAMFER_DIST = 2.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = THICKNESS + 2.0
RIB_WIDTH = 4.0
RIB_EXTRA = 2.0
RIB_COUNT = 4
RIB_SPACING = (LEAF_LENGTH - RIB_WIDTH) / (RIB_COUNT - 1)
HOLE_DIAMETER = 6
HOLE_OFFSET = LEAF_LENGTH / 2 - 10

plate = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, chamfer=CHAMFER_DIST), THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, LEAF_WIDTH), THICKNESS + RIB_EXTRA)
ribs = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING))
s3d.join(plate, ribs)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])