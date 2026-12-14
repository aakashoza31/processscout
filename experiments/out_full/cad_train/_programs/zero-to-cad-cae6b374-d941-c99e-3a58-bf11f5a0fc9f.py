import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
EDGE_CHAMFER = 2.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
RIB_WIDTH = 10.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 70.0
HOLE_SPACING_Y = 40.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
notch_x = PLATE_LENGTH / 2 - NOTCH_WIDTH / 2
notches = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_HEIGHT, PLATE_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS + 2 * (PLATE_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS)), x=notch_x)
notches = [notches, s3d.transform(s3d.copy(notches), mirror="x")]
s3d.cut(plate, notches)
s3d.chamfer(plate, EDGE_CHAMFER)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
rib_x = PLATE_LENGTH / 2 - RIB_WIDTH / 2 - EDGE_CHAMFER
rib_length = PLATE_WIDTH - 2 * EDGE_CHAMFER
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_THICKNESS), x=rib_x, z=PLATE_THICKNESS)
ribs = [ribs, s3d.transform(s3d.copy(ribs), mirror="x")]
s3d.join(plate, boss, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))