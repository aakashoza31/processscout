import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 4.0
COUNTERBORE_DIA = 8.0
COUNTERBORE_DEPTH = 2.0
RIB_LENGTH = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
# The side cutter opens through the entire thickness at the +X edge.
slot = s3d.at(s3d.box("side_slot", PLATE_THICKNESS * 2, SLOT_WIDTH, PLATE_THICKNESS), x=PLATE_LENGTH / 2 - PLATE_THICKNESS / 2, y=0, z=0)
s3d.cut(plate, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-PLATE_LENGTH / 4, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH, on=s3d.Frame((-PLATE_LENGTH / 4, 0, PLATE_THICKNESS + BOSS_HEIGHT)))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 2, HOLE_SPACING_X, HOLE_SPACING_Y))